from paths import *
from build import dump
from math import *
import struct,base64,io,numpy as np
out=cache/'mc_hp';src=root/'outputs';assets=out/'assets/mc_hp'
def save(n,b):
 p=assets/n;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(b)
def text(n,s):save(n,s.encode('utf8'))
def j(n,d):dump(assets/(n+'.json'),d)
def rot(v):
 x,y,z=np.radians(v);a,b,c=np.cos([x,y,z]);d,e,f=np.sin([x,y,z])
 return np.array([[c*b,c*e*d-f*a,c*e*a+f*d],[f*b,f*e*d+c*a,f*e*a-c*d],[-e,b*d,b*a]])
def model(id,m):
 tex=m['textures'][0]
 raw=base64.b64decode(tex['source'].split(',')[1])
 save('textures/model/'+id+'.png',raw)
 S=np.array([tex['width'],tex['height']])
 cubes={v['uuid']:v for v in m['elements']}
 order=[]
 def visit(g,parent):
  index=len(order);order.append((g,parent))
  for child in g['children']:
   if not isinstance(child,str):visit(child,index)
 for g in m['outliner']:visit(g,-1)
 idx={g['uuid']:i for i,(g,_) in enumerate(order)}
 buf=io.BytesIO()
 def put(fmt,*v):buf.write(struct.pack('>'+fmt,*v))
 put('i',len(order))
 # Keep the animated hand pivots, but never bake equipment into wearable NPC meshes.
 def role(key):
  if id in ('dark_wizard','watch','librarian','apothecary'):
   return {'hold_r':1,'hold_l':3,'tip':4}.get(key,0)
  return 2 if key=='neck' else 0
 for group,parent in order:
  o=np.array(group['origin'])
  off=(o-(np.array(order[parent][0]['origin']) if parent>=0 else 0))/16
  vertices=[]
  for ref in ([] if role(group['name']) in (1,3,4) else group['children']):
   if not isinstance(ref,str):continue
   q=cubes[ref];R=rot(q.get('rotation',[0]*3));center=np.array(q['origin'])-o
   size=(np.array(q['to'])-q['from'])*.5
   for i,side in enumerate(['east','west','up','down','south','north']):
    face=q['faces'].get(side)
    if not face or face.get('texture')==None:continue
    normal=np.eye(3)[i//2]*(1-2*(i%2))
    up=np.array([0,0,-normal[1]]) if i//2==1 else np.array([0,1,0])
    right=np.cross(up,normal)
    a,b,c,d=face['uv']
    for u,v in [(0,0),(0,1),(1,1),(1,0)]:
     pos=(center+R@((normal+right*(2*u-1)+up*(1-2*v))*size))/16
     uv=np.array([c if u else a,b if v else d])/S
     vertices.append([*pos,*uv,*(R@normal)])
  put('i3fi',parent,*off,len(vertices));buf.write(np.array(vertices,dtype='>f4').tobytes())
 anims=m.get('animations',[])
 put('i',len(anims))
 for anim in anims:
  name=anim['name'].split('.')[-1].encode('ascii')
  put('H',len(name));buf.write(name)
  n=round(anim['length']*24)
  frames=np.zeros((n+1,len(order),9),dtype='>f4');frames[:,:,6:]=1
  for gid,chan in anim['animators'].items():
   for channel in ('position','rotation','scale'):
    vals=[(f['time'],[float(f['data_points'][0][k]) for k in 'xyz']) for f in chan['keyframes'] if f['channel']==channel]
    if not vals:continue
    start,mult={'position':(0,[1/16]*3),'rotation':(3,[-pi/180,-pi/180,pi/180]),'scale':(6,[1]*3)}[channel]
    times,vec=zip(*sorted(vals))
    for axis in range(3):frames[:,idx[gid],start+axis]=np.interp(np.arange(n+1)/24,times,np.array(vec)[:,axis])*mult[axis]
  # The standalone flying clips simulate altitude. The mounted entity already owns that translation.
  if id in ('thestral','hippogriff') and name in (b'flight',b'glide'):
   frames[:,1,1]=(frames[:,1,1]-frames[:,1,1].mean())*.38
  put('i',n);buf.write(frames.tobytes())
 for group,_ in order:
  key=group['name']
  put('B',role(key))
 save('rig/'+id+'.bin',buf.getvalue())
lang={'itemGroup.mc_hp.main':'魔法世界 · 生物与器具','itemGroup.mc_hp.wands':'魔法世界 · 魔杖'}
records=[]
def register(typ,id,title,*extra):
 records.append('\t'.join(map(str,(typ,id,*extra))))
 lang[('block' if typ=='block' else 'item')+'.mc_hp.'+id]=title
def item(id):
 j('models/item/'+id,{'parent':'builtin/entity','textures':{'particle':'minecraft:item/stick'}})
catalog=json.loads((src/'items/wands/modular/catalog.json').read_text('utf8'))
woods=catalog['woods']
for p in sorted((cache/'wands').glob('*.json')):
 v=json.loads(p.read_text('utf8'));a=v['meta'];id='wand_'+p.stem
 title=' · '.join(catalog[k+'s'][a[k]]['label'] for k in ['wood','core','ring'])
 register('wand',id,title,a['core'],a['wood'],a['ring'])
 # Bake the individual light slits as separate rigid groups.
 groups={}
 for q in v['elements']:
  group='inlay'+str(len(groups)) if q['name']=='core' else 'body'
  if q['name'] in ('collar','pommel') and any(z['name']=='shaft_2' for z in v['elements'][:v['elements'].index(q)]):group='ring'
  groups.setdefault(group,dict(uuid=group,name=group,origin=q['origin'] if group!='body' else [0,0,0],children=[]))['children'].append(q['uuid'])
 m=dict(elements=v['elements'],outliner=list(groups.values()),textures=[dict(source=','+v['texture'],width=256,height=256)])
 model(id,m);item(id)
assert len(records)==135
exec((base/'fauna.py').read_text('utf8'),globals())
mobs={
 'ashwinder':('火灰蛇',.91,.88),'horklump':('霍克拉普',.78,.76),
 'niffler':('嗅嗅',.64,.95),'mooncalf':('月痴兽',.65,1.44),'puffskein':('蒲绒绒',.68,.69),
 'pygmy_puff_pink':('粉色侏儒蒲',.4,.4),'pygmy_puff_purple':('紫色侏儒蒲',.4,.4),'yueyue':('yueyue怪',1.45,.64),
 'werewolf':('狼人',.88,1.32),'dark_wizard':('黑巫师',.63,2.03),'mimic':('妖怪书',1,.65),'wraith':('摄魂怪',1,3.2),
 'hippogriff':('鹰头马身有翼兽',1.56,2.5),'thestral':('夜骐',1.55,2.45),'astral_stag':('守护神 · 星鹿',1.2,2.6),
 'apothecary':('药剂师',.62,2.1),'librarian':('图书管理员',.62,1.98),'watch':('巡夜巫师',.62,2.1)}
for p in sorted(src.rglob('*.bbmodel')):
 id=p.stem.lower()
 if id not in mobs and id not in ['butterbeer','fireworks','cauldron'] and not id.startswith('broom_'):continue
 m=json.loads(p.read_text('utf-8-sig'));model(id,m)
 if id in mobs:
  title,width,height=mobs[id]
  register('mob',id,title,width,height)
  lang['entity.mc_hp.'+id]=title;lang['item.mc_hp.'+id+'_spawn_egg']=title+'刷怪蛋'
  j('models/item/'+id+'_spawn_egg',dict(parent='minecraft:item/template_spawn_egg'))
 elif id=='cauldron':
  register('block',id,'铁制魔药坩埚')
  save('textures/block/cauldron.png',(assets/'textures/model/cauldron.png').read_bytes())
  elements=[]
  iron=set(m['outliner'][0]['children'][0]['children'])
  for q in m['elements']:
   if q['uuid'] not in iron:continue
   def shift(v):return [v[0]+8,v[1]+2,v[2]+8]
   v={'from':shift(q['from']),'to':shift(q['to']),'faces':{k:dict(uv=[u/16 for u in f['uv']],texture='#base') for k,f in q['faces'].items()}}
   elements.append(v)
  # Recipe liquid overlays use the actual rim opening. Empty pots have no baked foam.
  parts=[dict(apply=dict(model='mc_hp:block/cauldron'))]
  for phases,tone in [('1','water'),('2','hot'),('3','leaf'),('4|6','herbal'),('5|7','root'),('8','green'),('9','amber'),('10','herbal'),('11|12|13|14','dusk'),('15','night'),('16|17|18|19','root'),('20','ember'),('21','spoiled')]:
   parts.append(dict(when=dict(phase=phases),apply=dict(model='mc_hp:block/brew_'+tone)))
  def stand(lo,hi,tex):
   return {'from':lo,'to':hi,'faces':{f:dict(texture=tex) for f in 'north south east west up down'.split()}}
  for x in (3,11):
   for z in (3,11):elements.append(stand([x,0,z],[x+2,3.3,z+2],'#iron'))
  elements.extend([stand([2.8,0,2.8],[13.2,.65,13.2],'#iron'),stand([3.4,.65,3.4],[12.6,1.1,12.6],'#coal')])
  for i,flame in enumerate(['fire_0','soul_fire_0'],1):
   k='burner_'+str(i)
   parts.append(dict(when=dict(burner=str(i)),apply=dict(model='mc_hp:block/'+k)))
   fire=stand([3.2,.7,3.2],[12.8,3.45,12.8],'#flame')
   for face in fire['faces'].values():face.update(uv=[1,4,15,16],forge_data=dict(block_light=15,sky_light=15))
   j('models/block/'+k,dict(textures=dict(flame='minecraft:block/'+flame,particle='#flame'),elements=[fire],render_type='minecraft:cutout'))
  j('blockstates/'+id,dict(multipart=parts))
  j('models/block/'+id,dict(textures=dict(base='mc_hp:block/'+id,particle='#base',iron='minecraft:block/polished_blackstone',coal='minecraft:block/coal_block'),elements=elements))
  j('models/item/'+id,dict(parent='mc_hp:block/'+id,display={'gui':dict(rotation=[30,225,0],scale=[.65]*3)}))
 else:
  if id.startswith('broom_'):
   title=woods[id[6:]]['label']+'飞天扫帚';lang['entity.mc_hp.'+id]=title
   register('broom',id,title)
  else:register('tool',id,'黄油啤酒' if id=='butterbeer' else '烟花盒')
  item(id)
for wood in ('willow','holly','hawthorn'):
 d=src/'blocks/wood'/wood;prefix=woods[wood]['label']
 for p in d.glob('*.png'):save('textures/block/'+p.name,p.read_bytes())
 for tag,cn in dict(log='原木',wood='树皮木',planks='木板',leaves='树叶',fronds='垂枝',berry_leaves='红果树叶',blossom_leaves='花簇树叶',sapling='树苗').items():
  id=wood+'_'+tag
  if tag!='wood' and not (d/(id+'.png')).exists():continue
  t='mc_hp:block/'+id
  if tag=='sapling':
   register('seed',id,prefix+cn);j('models/item/'+id,dict(parent='minecraft:item/generated',textures=dict(layer0=t)));continue
  register('block',id,prefix+cn)
  if tag=='log':q=dict(parent='minecraft:block/cube_column',textures=dict(end=t+'_top',side=t))
  else:q=dict(parent='minecraft:block/cube_all',textures={'all':t if tag!='wood' else 'mc_hp:block/'+wood+'_log'})
  j('blockstates/'+id,dict(variants={'':dict(model=t)}));j('models/block/'+id,q);j('models/item/'+id,dict(parent=t))
 for p in (src/'biomes/vegetation/trees'/wood).glob('*.json'):
  data=json.loads(p.read_text('utf8'));text('trees/'+p.stem+'.txt','\n'.join(f"{x} {y} {z} {data['palette'][i].split(':')[-1]}" for x,y,z,i in data['blocks']))
for row in records:
 kind,key,*_=row.split('\t')
 if kind=='block':
  dump(out/'data/mc_hp/loot_tables/blocks'/(key+'.json'),dict(type='minecraft:block',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name='mc_hp:'+key)])]))
save('textures/model/slime_footprint.png',(src/'entities/creatures/yueyue/slime_footprint.png').read_bytes())
save('textures/model/moonstep.png',(src/'spells/patronus/astral_stag/moonstep.png').read_bytes())
sounds={}
for k in ['disarm','stun']:
 ff=next((root/'work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe'))
 ogg=assets/'sounds'/(k+'.ogg');ogg.parent.mkdir(parents=True,exist_ok=True)
 execp(ff,'-y','-loglevel','error','-i',src/'spells/combat'/k/'cast.wav','-ac','1','-c:a','libvorbis',ogg)
 sounds[k]=dict(sounds=['mc_hp:'+k])
from soundbank import soundbank
soundbank(src,root,cache,assets,ff,sounds)
j('sounds',sounds)
# Pack the 50 original vapor frames into one additive texture.
save('textures/model/astral_stag_emissive.png',(src/'spells/patronus/astral_stag/astral_stag_emissive.png').read_bytes())
fog=assets/'textures/effect';fog.mkdir(exist_ok=True,parents=True)
execp(ff,'-loglevel','error','-y','-i',root/'work/v4/fog/s%02d.webp','-vf','scale=192:192,tile=8x7','-frames:v','1',fog/'apparition.png')
from PIL import Image
glow=Image.new('RGBA',(32,32))
for y in range(32):
 for x in range(32):
  d=((x-15.5)**2+(y-15.5)**2)**.5/16
  glow.putpixel((x,y),(255,255,255,int(255*max(0,1-d)**2)))
glow.save(fog/'glow.png')

exec((base/'content.py').read_text('utf8'),globals())
exec((base/'brewing.py').read_text('utf8'),globals())
exec((base/'herbology.py').read_text('utf8'),globals())
exec((base/'ores.py').read_text('utf8'),globals())
exec((base/'decor.py').read_text('utf8'),globals())
lang.update({'key.mc_hp.previous':'上一个已装备魔咒','key.mc_hp.next':'下一个已装备魔咒','key.mc_hp.summon':'快速切到飞来咒','key.mc_hp.descend':'坐骑下降','item.mc_hp.meteor_caller':'流星召唤器','key.mc_hp.wheel':'法术轮盘','key.mc_hp.book':'法术书','key.categories.mc_hp':'魔杖'})
im=canvas()
stamp(im,0,0,'..............5./..........5..64./........54..64../..3....54..64.../.353..54.564..5./..3..54.564..54./....544564..54../..1222454..54.../.1255532..54..3./.2566653254...../1256665324...3../125565532...353./.12454321....3../.01233210......./..011110......../....00..........',['#251c3d','#50336d','#88518e','#efa145','#ffc967','#ffefa2','#fffdf6'])
png('item/meteor_caller',im)
j('models/item/meteor_caller',dict(parent='minecraft:item/generated',textures=dict(layer0='mc_hp:item/meteor_caller')))
for tex in (src/'ui/wand').glob('*.png'):save('textures/gui/'+tex.name,tex.read_bytes())
root_icons=src/'spells'
for folder in ['combat/disarm','combat/stun','combat/avada','combat/incendio','patronus','utility/lumos','utility/accio']:
 key=folder.split('/')[-1]
 save('textures/gui/spells/'+key+'.png',(root_icons/folder/'icon.png').read_bytes())
for t in ('zh_cn','en_us'):j('lang/'+t,lang)
text('index.tsv','\n'.join(records))
print('asset records:',len(records))
