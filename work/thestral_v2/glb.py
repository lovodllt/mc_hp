# glTF meters. Each bone carries one rigid mesh with baked local cube rotations.
import numpy as np
gl=dict(asset=dict(version='2.0',generator='mc_hp thestral'),scene=0,scenes=[dict(nodes=[0])],nodes=[],meshes=[],accessors=[],bufferViews=[],images=[],animations=[],samplers=[dict(magFilter=9728,minFilter=9728,wrapS=33071,wrapT=33071)],textures=[dict(source=0,sampler=0),dict(source=1,sampler=0)],materials=[dict(name='thestral_hide',alphaMode='MASK',alphaCutoff=.48,doubleSided=True,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.77),emissiveTexture=dict(index=1),emissiveFactor=[.87,.96,1.])])
binary=bytearray()
def view(blob):
 while len(binary)%4:binary.append(0)
 gl['bufferViews'].append(dict(buffer=0,byteOffset=len(binary),byteLength=len(blob)));binary.extend(blob)
 return len(gl['bufferViews'])-1
def accessor(v,kind):
 a=np.array(v,dtype='<f4')
 ref=dict(bufferView=view(a.tobytes()),componentType=5126,count=len(a),type=kind)
 if kind in ['VEC3','SCALAR']:
  ref.update(min=a.reshape(len(a),-1).min(0).tolist(),max=a.reshape(len(a),-1).max(0).tolist())
 gl['accessors'].append(ref);return len(gl['accessors'])-1
def quat(r):
 x,y,z=np.radians(r)/2;a,b,c=np.cos([x,y,z]);u,v,f=np.sin([x,y,z])
 return [u*b*c-a*v*f,a*v*c+u*b*f,a*b*f-u*v*c,a*b*c+u*v*f]
def mat(r):
 x,y,z,w0=quat(r)
 return np.array([[1-2*(y*y+z*z),2*(x*y-w0*z),2*(x*z+w0*y)],[2*(x*y+w0*z),1-2*(x*x+z*z),2*(y*z-w0*x)],[2*(x*z-w0*y),2*(y*z+w0*x),1-2*(x*x+y*y)]])
for image in [atlas,emission]:gl['images'].append(dict(mimeType='image/png',bufferView=view(png(image))))
nodes={k:j for j,k in enumerate(bones)}
for key,(b,parent) in bones.items():
 pivot=np.array(b['origin']);rel=pivot-(np.array(bones[parent][0]['origin']) if parent else 0)
 node=dict(name=key,translation=(rel/16).tolist())
 children=[nodes[k] for k,(v,p) in bones.items() if p==key]
 if children:node['children']=children
 gl['nodes'].append(node)
 xyz=[];ns=[];uvs=[]
 for partkey,cube,size,*_ in boxes:
  if partkey!=key:continue
  R=mat(cube['rotation']);mid0=np.array(cube['origin'])-pivot
  for j,face in enumerate(sides):
   if cube["name"]=="wing membrane" and face not in ("up","down"):continue
   normal=np.eye(3)[j//2]*(1-2*(j%2))
   up=np.array([0,0,-normal[1]]) if j//2==1 else np.array([0,1,0])
   right=np.cross(up,normal)
   a,b1,c,d=cube['faces'][face]['uv']
   for l,m0 in [(0,0),(0,1),(1,0),(1,0),(0,1),(1,1)]:
    pt=(normal+right*(2*l-1)+up*(1-2*m0))*np.array(size)*.5
    xyz.append((mid0+R@pt)/16);ns.append(R@normal);uvs.append([(a if not l else c)/S,(b1 if not m0 else d)/S])
 if xyz:
  node['mesh']=len(gl['meshes'])
  gl['meshes'].append(dict(name=key+'_mesh',primitives=[dict(material=0,attributes=dict(POSITION=accessor(xyz,'VEC3'),NORMAL=accessor(ns,'VEC3'),TEXCOORD_0=accessor(uvs,'VEC2')))]))
for kind,(duration,samples) in clips.items():
 anim=dict(name=kind,samplers=[],channels=[]);tm=accessor([j/24 for j in range(len(samples))],'SCALAR')
 for key,ch in samples[0]:
  dat=[v[key,ch] for v in samples]
  if not any(any(row) for row in dat):continue
  if ch=='position':
   vals=np.array(dat)/16+np.array(gl['nodes'][nodes[key]]['translation']);typ='VEC3';path='translation'
  elif ch=="scale":vals=dat;typ="VEC3";path="scale"
  else:vals=[quat(v) for v in dat];typ='VEC4';path='rotation'
  anim['channels'].append(dict(sampler=len(anim['samplers']),target=dict(node=nodes[key],path=path)))
  anim['samplers'].append(dict(input=tm,output=accessor(vals,typ),interpolation='LINEAR'))
 gl['animations'].append(anim)
gl['buffers']=[dict(byteLength=len(binary))]
desc=json.dumps(gl,separators=(',',':')).encode();desc+=b' '*(-len(desc)%4)
payload=struct.pack('<I4s',len(desc),b'JSON')+desc+struct.pack('<I4s',len(binary),b'BIN\0')+binary
blob=struct.pack('<4sII',b'glTF',2,12+len(payload))+payload
(out/'thestral.glb').write_bytes(blob)
print('GLB',len(blob),'bytes')





