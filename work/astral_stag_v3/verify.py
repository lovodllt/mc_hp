import json,struct,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
folder=Path('outputs/spells/patronus/astral_stag')
raw=(folder/'astral_stag.glb').read_bytes()
magic,v,size=struct.unpack_from('<4sII',raw);assert v==2 and magic==b'glTF' and len(raw)==size
jlen,=struct.unpack_from('<I',raw,12)
m=json.loads(raw[20:20+jlen]); data=raw[28+jlen:];assert len(data)==m['buffers'][0]['byteLength']
bb=json.loads((folder/'astral_stag.bbmodel').read_text())
bids=set();parts=[]
def check(items):
 for g in items:
  if isinstance(g,str):parts.append(g)
  else:
   assert g['uuid'] not in bids
   bids.add(g['uuid']);check(g['children'])
check(bb['outliner'])
assert sorted(parts)==sorted(o['uuid'] for o in bb['elements'])
assert len(bids)==len(m['nodes'])
for a in bb['animations']:
 assert set(a['animators'])<=bids
for i,x in enumerate(['astral_stag.png','astral_stag_emissive.png']):
 b=m['bufferViews'][m['images'][i]['bufferView']];assert (folder/x).read_bytes()==data[b['byteOffset']:b['byteOffset']+b['byteLength']]
 assert Image.open(folder/x).size==(256,256)
def read(idx):
 b=m['accessors'][idx];view=m['bufferViews'][b['bufferView']]
 a=np.frombuffer(data,'<f4',view['byteLength']//4,view['byteOffset']).reshape(b['count'],-1)
 assert np.isfinite(a).all()
 return a
def matrix(q):
 x,y,z,w=q
 return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
meshes=[]
for mesh in m['meshes']:
 attr=mesh['primitives'][0]['attributes'];points=read(attr['POSITION'])
 uv=read(attr['TEXCOORD_0']);assert np.min(uv)>=0 and np.max(uv)<=1
 meshes.append(points)
def bounds(pose):
 points=[]
 def visit(idx,p,r):
  node=m['nodes'][idx];x=p+r@pose.get((idx,'translation'),node['translation']);rot=r@matrix(pose.get((idx,'rotation'),[0,0,0,1]))
  if 'mesh' in node:points.append(meshes[node['mesh']]@rot.T+x)
  for child in node.get('children',[]):visit(child,x,rot)
 visit(0,np.zeros(3),np.eye(3))
 return np.vstack(points)
base=bounds({}); dims=base.max(0)-base.min(0)
assert abs(base[:,1].min())<.0001
clips={}
for a in m['animations']:
 samples={}
 for c in a['channels']:
  s=a['samplers'][c['sampler']];ts=read(s['input']).flatten();q=read(s['output']);assert np.allclose(q[0],q[-1]) and np.all(np.diff(ts)>0)
  if c['target']['path']=='rotation':assert np.allclose(np.linalg.norm(q,axis=1),1)
  samples[c['target']['node'],c['target']['path']]=q
 ys=[bounds({k:z[i] for k,z in samples.items()})[:,1].min() for i in range(len(ts))]
 print(a['name'],round(min(ys),5),round(max(ys),5))
 assert min(ys)>-.0001
 clips[a['name']]={'seconds':float(ts[-1]),'loop':True,'in_place':True}
manifest=dict(id='astral_stag',revision=3,category='spirit_creature',source='astral_stag.bbmodel',exchange='astral_stag.glb',base_color='astral_stag.png',emissive='astral_stag_emissive.png',axes={'up':'+Y','front':'+Z','left':'+X'},units={'blockbench_per_block':16,'glb_per_block':1},root='root',bind_pose_dimensions_xyz_blocks=dims.round(4).tolist(),bones=len(bids),cubes=len(parts),triangles=len(base)//3,animation_fps=24,animations=clips,effect_model='astral_stag_moon.glb',effect_config='moonstep.json',rendering='rigid hierarchy, translucent RGBA and emissive RGB. Rim light, halo and layered veils are preview-only.',sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir() if p.suffix in ['.png','.glb','.bbmodel'] or p.name=='moonstep.json'})
(folder/'asset.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
print('verified',dims)


