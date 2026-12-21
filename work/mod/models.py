"""Export portable models and the exact generated Forge block/item model sources after assets.py."""
from paths import *
import base64,io,math,struct,uuid
import numpy as np
from PIL import Image

src=root/'outputs'
assets=cache/'mc_hp/assets/mc_hp'

def save(path,obj):
 path.parent.mkdir(exist_ok=True,parents=True)
 path.write_text(json.dumps(obj,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n','utf8')

def export_json():
 # Keep the blockstate and all referenced variants beside the editable texture set.
 for key in ('cauldron','dittany','fluxweed','wild_fluxweed','wild_gillyweed','tentacula','devils_snare','snare_runner'):
  folder=src/'blocks'/('brewing' if key in ('cauldron','dittany') else 'herbology')/('devils_snare' if key=='snare_runner' else key)/'forge'
  state=json.loads((assets/'blockstates'/f'{key}.json').read_text('utf8'))
  save(folder/'blockstates'/f'{key}.json',state)
  choices=[rule['apply'] for rule in state['multipart']] if 'multipart' in state else state['variants'].values()
  for choice in choices:
   model=choice['model'].split(':')[1]+'.json'
   save(folder/'models'/model,json.loads((assets/'models'/model).read_text('utf8')))
 for category in ('tools','potions','ingredients'):
  for icon in (src/'items'/category).glob('*/icon.png'):
   model=assets/'models/item'/(icon.parent.name+'.json')
   save(icon.parent/'model.json',json.loads(model.read_text('utf8')))

def export_entity(k,category):
 # Use the binary fed to Rig.draw, so transforms and sample times match the mod.
 out=src/'entities'/category/k
 source=json.loads((out/(k+'.bbmodel')).read_text('utf8'))
 rig=io.BytesIO((assets/'rig'/(k+'.bin')).read_bytes())
 def take(fmt):return struct.unpack('>'+fmt,rig.read(struct.calcsize('>'+fmt)))
 blob=bytearray()
 def view(raw):
  blob.extend(b'\x00'*(-len(blob)%4));idx=len(g['bufferViews'])
  g['bufferViews'].append(dict(buffer=0,byteOffset=len(blob),byteLength=len(raw)))
  blob.extend(raw);return idx
 def array(x,kind):
  x=np.asarray(x,dtype='<f4');assert np.isfinite(x).all()
  ref=dict(bufferView=view(x.tobytes()),componentType=5126,type=kind,count=len(x))
  if kind in ('SCALAR','VEC3'):
   ref.update(min=x.reshape(len(x),-1).min(0).tolist(),max=x.reshape(len(x),-1).max(0).tolist())
  g['accessors'].append(ref);return len(g['accessors'])-1
 mat=dict(name=k,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.85))
 g=dict(asset=dict(version='2.0',generator='mc_hp Forge model exporter'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],images=[],textures=[],samplers=[dict(magFilter=9728,minFilter=9728,wrapS=33071,wrapT=33071)],materials=[mat],animations=[],bufferViews=[],accessors=[])
 def texture(raw):
  g['textures'].append(dict(sampler=0,source=len(g['images'])))
  g['images'].append(dict(mimeType='image/png',bufferView=view(raw)))
 texture((out/(k+'.png')).read_bytes())
 if k=='ashwinder':
  image=Image.open(out/(k+'.png'));hot=Image.new('RGB',image.size)
  for tile in [5,7,8,9]:
   x,y=tile%4*16,tile//4*16;hot.paste(image.crop((x,y,x+16,y+16)),(x,y))
  hot.save(out/(k+'_emissive.png'));texture((out/(k+'_emissive.png')).read_bytes())
  mat.update(emissiveFactor=[1,1,1],emissiveTexture=dict(index=1))
 count,=take('i')
 assert count==len(source['outliner'])
 offsets=[]
 for n in range(count):
  parent,x,y,z,size=take('i3fi')
  assert parent==-1 and size%4==0
  offsets.append([x,y,z])
  buf=np.frombuffer(rig.read(size*32),dtype='>f4').reshape(-1,4,8)[:,[0,1,2,0,2,3],:].reshape(-1,8)
  key=source['outliner'][n]['name']
  attrs=dict(POSITION=array(buf[:,:3],'VEC3'),NORMAL=array(buf[:,5:],'VEC3'),TEXCOORD_0=array(buf[:,3:5],'VEC2'))
  g['meshes'].append(dict(name=key,primitives=[dict(material=0,attributes=attrs)]))
  g['nodes'].append(dict(mesh=n,name=key));g['scenes'][0]['nodes'].append(n)
 for clip in range(take('i')[0]):
  name=rig.read(take('H')[0]).decode()
  frames=take('i')[0]+1;tm=array(np.arange(frames)/24,'SCALAR')
  poses=np.frombuffer(rig.read(frames*count*36),dtype='>f4').reshape(frames,count,9)
  anim=dict(name=name,channels=[],samplers=[])
  for n in range(count):
   pose=poses[:,n];x,y,z=pose[:,3:6].T/2
   a,b,c=np.cos([x,y,z]);u,v,w=np.sin([x,y,z])
   q=np.stack([u*b*c-a*v*w,a*v*c+u*b*w,a*b*w-u*v*c,a*b*c+u*v*w],axis=-1)
   for path,values in [('translation',pose[:,:3]+offsets[n]),('rotation',q),('scale',pose[:,6:])]:
    if not clip:g['nodes'][n][path]=values[0].tolist()
    if np.allclose(values,g['nodes'][n][path]):continue
    anim['channels'].append(dict(sampler=len(anim['samplers']),target=dict(node=n,path=path)))
    anim['samplers'].append(dict(input=tm,output=array(values,'VEC4' if path=='rotation' else 'VEC3'),interpolation='LINEAR'))
  assert anim['channels'];g['animations'].append(anim)
 assert len(rig.read())==count
 g['buffers']=[dict(byteLength=len(blob))]
 meta=json.dumps(g,separators=(',',':'),allow_nan=False).encode();meta+=b' '*(-len(meta)%4)
 blob.extend(b'\x00'*(-len(blob)%4))
 payload=struct.pack('<I4s',len(meta),b'JSON')+meta+struct.pack('<I4s',len(blob),b'BIN\0')+blob
 (out/(k+'.glb')).write_bytes(struct.pack('<4sII',b'glTF',2,12+len(payload))+payload)
 print(k,count,'bones',list(a['name'] for a in g['animations']))

def export_snare():
 # Editable resting arrangement. The runtime spirals and target tracking use paths.json.
 out=src/'blocks/herbology/devils_snare'
 curves=json.loads((out/'paths.json').read_text('utf8'))
 def uid(name):return str(uuid.uuid5(uuid.NAMESPACE_URL,'mc_hp:devils_snare/'+name))
 groups=[];elements=[]
 def piece(p,q,r,tile,name):
  dx,dy,dz=q-p
  c=(p+q)/2
  half=np.array([r,r,np.linalg.norm(q-p)/2+r*.36])
  rot=[-math.degrees(math.atan2(dy,math.hypot(dx,dz))),math.degrees(math.atan2(dx,dz)),0]
  ref=uid(name);group['children'].append(ref)
  faces={side:dict(texture=0,uv=[8*tile+.72,.64,8*tile+7.28,7.36]) for side in ('north','south','up','down','west','east')}
  elements.append({'name':name,'uuid':ref,'from':(c-half).round(5).tolist(),'to':(c+half).round(5).tolist(),'origin':c.round(5).tolist(),'rotation':rot,'faces':faces})
 for i,curve in enumerate(curves):
  key=('tendril_' if i<8 else 'runner_')+str(i%8+1)
  group=dict(name=key,uuid=uid(key),children=[]);groups.append(group)
  for j,v in enumerate(curve):
   r,a,y=v[:3];p=np.array([r*math.cos(a),y,r*math.sin(a)])
   if not j:group['origin']=p.tolist()
   else:
    piece(prev,p,v[9],i%2*3+(2 if j%6==1 else 1),key+'_'+str(j))
    if i<8 and j%5==3:piece(p,p+np.array([math.cos(a),1,math.sin(a)])*1.55,v[9]*.37,7 if i%2==0 else 5,key+'_thorn_'+str(j))
   prev=p
 tex=dict(name='vine.png',uuid=uid('vine'),id='0',width=64,height=8,uv_width=64,uv_height=8,source='data:image/png;base64,'+base64.b64encode((out/'vine.png').read_bytes()).decode())
 save(out/'devils_snare.bbmodel',dict(name='devils_snare',meta=dict(format_version='4.10',model_format='free',box_uv=False),resolution=dict(width=64,height=8),elements=elements,outliner=groups,textures=[tex]))
 print('devils_snare',len(groups),'branches',len(elements),'cubes')

if __name__=='__main__':
 export_json()
 export_snare()
 export_entity('ashwinder','hostile')
 export_entity('horklump','creatures')
