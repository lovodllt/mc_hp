from pathlib import Path
import json,struct,numpy as np
folder=Path('outputs/spells/patronus/astral_stag')
cfg=json.loads((folder/'moonstep.json').read_bytes())
raw=(folder/'astral_stag_moon.glb').read_bytes()
assert struct.unpack_from('<I',raw,8)[0]==len(raw)
n=struct.unpack_from('<I',raw,12)[0]
m=json.loads(raw[20:20+n]);bin=raw[28+n:]
def read(id):
 a=m['accessors'][id];b=m['bufferViews'][a['bufferView']]
 return np.frombuffer(bin,dtype='<f4',count=b['byteLength']//4,offset=b['byteOffset']).reshape(a['count'],-1)
def matrix(q):
 x,y,z,w=q
 return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
anim=next(a for a in m['animations'] if a['name']=='bound')
tracks={}
for channel in anim['channels']:
 k=channel['target']
 tracks[k['node'],k['path']]=read(anim['samplers'][channel['sampler']]['output'])
names={node['name']:i for i,node in enumerate(m['nodes'])}
parents={c:i for i,node in enumerate(m['nodes']) for c in node.get('children',[])}
def transform(i,j,point):
 if i not in parents:return point
 position=tracks[i,'translation'][j] if (i,'translation') in tracks else np.array(m['nodes'][i]['translation'])
 rot=matrix(tracks[i,'rotation'][j]) if (i,'rotation') in tracks else np.eye(3)
 return transform(parents[i],j,rot@point+position)
gait=[]
for k,anchor in cfg['anchors_at_contact'].items():
 foot=np.array([transform(names[k],j,np.array(cfg['sole_local'])) for j in range(25)])
 gait.append(foot[:,2]-foot[12,2])
 ref=np.array(anchor)+np.arange(6)[:,None]/24*np.array(cfg['local_motion_per_second'])
 assert np.max(abs(foot[12:18]-ref))<.00001
 print(k, 'forward/back extrema',np.argmax(foot[:,2]),np.argmin(foot[:,2]))
assert np.max(np.ptp(np.array(gait),axis=0))<.00001
for j in range(25):
 active=[m['nodes'][i]['name'] for (i,ch),v in tracks.items() if ch=='scale' and v[j,0]>.5]
 idx=(j-12)%24
 assert active==([f'moonstep_{idx:02}'] if idx<16 else [])
assert all(all(c['target']['path']!='scale' for c in clip['channels']) for clip in m['animations'] if clip!=anim)
print('Foot motion and effect validated')

from PIL import Image
assert m['materials'][0]['alphaMode']=='BLEND'
base=Image.open(folder/'astral_stag.png')
assert base.mode=='RGBA' and len(set(base.getchannel('A').getdata()))>4
tiles=np.asarray(Image.open(folder/'moonstep.png'))
assert cfg['disc_count']==1
for j in range(12,18):
 node=names['moonstep_%02d'%(j-12)]
 geom=read(m['meshes'][m['nodes'][node]['mesh']]['primitives'][0]['attributes']['POSITION'])
 assert len(geom)==6
 mid=geom.mean(0)+tracks[node,'translation'][j]
 frame=tiles[(j-12)//4*384:((j-12)//4+1)*384,(j-12)%4*384:((j-12)%4+1)*384,3]
 for k in cfg['anchors_at_contact']:
  pt=transform(names[k],j,np.array(cfg['sole_local']))
  assert abs(pt[1]-mid[1]-.003)<1e-5
  uv=(pt-mid)[[0,2]]/cfg['size_in_blocks']+.5
  for x,y in np.linspace([.5,.5],uv,20):
   assert frame[int(y*384),int(x*384)]>40
print('Single luminous disc covers center and four soles; transparent GLB materials verified')
