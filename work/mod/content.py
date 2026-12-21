"""Generate Forge resource and data packs in the same pass as the existing assets."""
from PIL import Image,ImageDraw,ImageColor
import random,re
from collections import defaultdict
def hp(k):return 'mc_hp:'+k
def blk(k):return hp('block/'+k)
def data(path,obj):dump(out/'data'/(path+'.json'),obj)
def png(path,im):
 buf=io.BytesIO();im.save(buf,'PNG');save('textures/'+path+'.png',buf.getvalue())
def icon(k,im):
 png('item/'+k,im)
 j('models/item/'+k,dict(parent='minecraft:item/generated',textures=dict(layer0=hp('item/'+k))))
def state(k,model):
 j('blockstates/'+k,dict(variants={'':dict(model=blk(k))}))
 j('models/block/'+k,model)
def loot(k,obj=None):
 data('mc_hp/loot_tables/blocks/'+k,obj or dict(type='minecraft:block',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name=hp(k))])]))
def recipe(k,shape,count=1,**mapping):
 def ing(s):return dict(tag=s[1:]) if s.startswith('#') else dict(item=s if ':' in s else hp(s))
 obj=dict(result=dict(item=hp(k),count=count))
 if isinstance(shape,list):obj.update(type='minecraft:crafting_shapeless',ingredients=list(map(ing,shape)))
 else:obj.update(type='minecraft:crafting_shaped',pattern=shape.split('/'),key={u:ing(v) for u,v in mapping.items()})
 data('mc_hp/recipes/'+k,obj)
 data('mc_hp/advancements/recipes/'+k,dict(parent='minecraft:recipes/root',criteria=dict(start=dict(trigger='minecraft:inventory_changed',conditions=dict(items=[dict(items=['minecraft:crafting_table'])]))),rewards=dict(recipes=[hp(k)])))
tags=defaultdict(list)
def tag(k,t,scopes=('blocks','items')):
 for scope in scopes:tags['minecraft/tags/'+scope+'/'+t].append(hp(k))
def canvas(w=16,h=16):return Image.new('RGBA',(w,h))
def shade(col,n):return tuple(max(0,min(255,x+n)) for x in ImageColor.getrgb(col))
def grain(col,w,h,r,vertical=False):
 im=canvas(w,h)
 for y in range(h):
  for x in range(w):
   a,b=(y,x) if vertical else (x,y)
   im.putpixel((x,y),shade(col,r.randrange(-7,8)+[-27,7,0,-6,8,-3,0,-7][b%8]+round(4*sin(a*.65+b*6.64))))
 return im
treeColors=dict(willow='#b49765',holly='#dbc699',hawthorn='#995739')
suffixes=dict(stairs='楼梯',slab='台阶',fence='栅栏',fence_gate='栅栏门',door='门',trapdoor='活板门',pressure_plate='压力板',button='按钮')
vanilla=zipfile.ZipFile(client)
for ix,(wood,col) in enumerate(treeColors.items()):
 r=random.Random(401+ix);pre=wood+'_';title=woods[wood]['label']
 # Resolve blockstate rotations against the installed game's generic block templates.
 def schema(n):
  raw=vanilla.read('assets/minecraft/'+n+'.json').decode()
  return json.loads(re.sub(r'minecraft:(block/|item/)?(stripped_)?oak_',lambda m:'mc_hp:'+(m[1] or '')+(m[2] or '')+pre,raw))
 for name in vanilla.namelist():
  if re.fullmatch(r'assets/minecraft/models/block/(stripped_)?oak_.*\.json',name) and not any(s in name for s in ['leaves','sign','planks']):
   path=name[17:-5]
   j(path.replace('oak_',pre),schema(path))
 for suffix in [*suffixes,'wood','log','planks','sapling','stripped_log','stripped_wood']:
  name=suffix.replace('stripped_','stripped_oak_') if suffix.startswith('stripped') else 'oak_'+suffix
  k=name.replace('oak_',pre)
  if suffix=='sapling':lang['block.mc_hp.'+k]=title+'树苗'
  if suffix in suffixes:lang['block.mc_hp.'+k]=title+suffixes[suffix]
  if suffix.startswith('stripped'):lang['block.mc_hp.'+k]='去皮'+title+('原木' if suffix.endswith('log') else '树皮木')
  j('blockstates/'+k,schema('blockstates/'+name));j('models/item/'+k,schema('models/item/'+name))
  loot(k)
  if suffix in ('slab','door'):
   raw=vanilla.read('data/minecraft/loot_tables/blocks/'+name+'.json').decode().replace('minecraft:oak_',hp(pre))
   loot(k,json.loads(raw))
  if suffix in suffixes:
   tag(k,'fence_gates' if suffix=='fence_gate' else 'wooden_'+suffix+('' if suffix=='stairs' else 's'))
  elif suffix=='sapling':tag(k,'saplings')
  elif suffix=='planks':tag(k,'planks')
  else:tag(k,'logs_that_burn')
  if suffix!='sapling':tag(k,'mineable/axe',['blocks'])
 for kind in ('leaves',('fronds','berry_leaves','blossom_leaves')[ix]):
  k=pre+kind;tag(k,'leaves')
  raw=vanilla.read('data/minecraft/loot_tables/blocks/oak_leaves.json').decode().replace('minecraft:oak_leaves',hp(k)).replace('minecraft:oak_sapling',hp(pre+'sapling'))
  table=json.loads(raw);table['pools']=table['pools'][:2];loot(k,table)
 for extra in ['','stripped_']:
  recipe(extra+pre+'wood','LL/LL',3,L=extra+pre+'log')
 data('mc_hp/tags/items/'+pre+'logs',dict(values=[hp(e+pre+t) for e in ['','stripped_'] for t in ['wood','log']]))
 recipe(pre+'planks',['#mc_hp:'+pre+'logs'],4)
 stick='minecraft:stick';plank=pre+'planks'
 for k,pat,n in [('stairs','P  /PP /PPP',4),('slab','PPP',6),('door','PP/PP/PP',3),('trapdoor','PPP/PPP',2),('fence','PSP/PSP',3),('fence_gate','SPS/SPS',1),('button','P',1),('pressure_plate','PP',1),('boat','P P/PPP',1)]:
  recipe(pre+k,pat,n,P=plank,**({'S':stick} if 'S' in pat else {}))
 recipe(pre+'chest_boat',[pre+'boat','minecraft:chest'])
 def carved(t):
  im=grain(col,16,16,r,True);d=ImageDraw.Draw(im)
  d.rectangle((0,0,15,15),outline=shade(col,-61));d.rectangle((1,1,14,14),outline=shade(col,23))
  for x in [3,9]:
   d.rectangle((x,3,x+3,12),outline=shade(col,-38))
   if t!='door_bottom':d.rectangle((x+1,4,x+2,11),fill=(0,0,0,0))
  if t=='door_bottom':d.rectangle((12,2,13,3),fill='#ffcc61',outline='#542e1b',width=0)
  for y in (2,13):d.line((0,y,3,y),fill='#604138');d.point((2,y),'#ffd579')
  png('block/'+pre+t,im)
 for t in ('door_top','door_bottom','trapdoor'):carved(t)
 png('block/stripped_'+pre+'log',grain(col,16,16,r,True))
 top=grain(col,16,16,r,True);d=ImageDraw.Draw(top)
 for i in range(1,8,3):d.rectangle((i,i,15-i,15-i),outline=shade(col,-25))
 png('block/stripped_'+pre+'log_top',top)
 im=canvas();d=ImageDraw.Draw(im);d.rectangle((4,0,11,15),fill=col,outline=shade(col,-64));d.rectangle((6,2,9,6),fill=(0,0,0,0),outline=shade(col,-46));d.line((7,2,7,6),shade(col,-32));d.rectangle((6,9,9,13),outline=shade(col,-36));d.point((10,8),'#ffda71');icon(pre+'door',im)
 for chest in [False,True]:
  k=pre+('chest_boat' if chest else 'boat');tag(k,'chest_boats' if chest else 'boats',['items'])
  lang['item.mc_hp.'+k]=lang['entity.mc_hp.'+k]=title+('运输船' if chest else '船')
  tex=grain(col,128,128 if chest else 64,r)
  if chest:
   d=ImageDraw.Draw(tex)
   for b in range(64,128,14):
    d.rectangle((0,b,127,b+13),fill='#a56230',outline='#4b3021')
    d.line((0,b+4,127,b+4),fill='#59312a');d.line((0,b+5,127,b+5),fill='#ecaa4d')
    for a in range(7,128,14):d.rectangle((a,b+3,a+1,b+6),fill='#ffd16a')
  png('entity/'+k,tex)
  im=canvas();d=ImageDraw.Draw(im);d.polygon([(0,8),(8,5),(15,7),(12,12),(5,14),(1,12)],fill=shade(col,-41),outline=shade(col,-75))
  d.line([(1,9),(5,11),(14,8)],fill=shade(col,32),width=2)
  if chest:d.rectangle((6,2,12,8),fill='#b2662a',outline='#542919');d.line((6,4,12,4),'#542919');d.line((9,4,9,5),'#ffdf85')
  d.line((1,13,8,6),fill=shade(col,-68),width=2);d.line((1,12,8,5),shade(col,15));icon(k,im)
 for hanging in [False,True]:
  suffix='hanging_sign' if hanging else 'sign'
  k=pre+suffix
  for wall in [False,True]:
   part=('wall_' if wall else '')+suffix;name=pre+part
   lang['block.mc_hp.'+name]=title+('悬挂式' if hanging else '')+'告示牌'
   j('blockstates/'+name,schema('blockstates/oak_'+part))
   loot(name,dict(type='minecraft:block',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name=hp(k))])]))
   tag(name,('wall_hanging_signs' if wall else 'ceiling_hanging_signs') if hanging else ('wall_signs' if wall else 'standing_signs'),['blocks'])
   tag(name,'mineable/axe',['blocks'])
  tag(k,suffix+'s',['items'])
  j('models/block/'+k,dict(textures=dict(particle=blk(pre+'planks'))))
  if hanging:recipe(k,'C C/LLL/LLL',6,C='minecraft:chain',L='stripped_'+pre+'log')
  else:recipe(k,'PPP/PPP/ S ',3,P=plank,S='minecraft:stick')
  tex=grain(col,64,32,r)
  if hanging:
   d=ImageDraw.Draw(tex)
   for a in [0,6,12,18]:
    d.rectangle((a,6,a+2,11),'#443f47');d.line((a+1,6,a+1,11),'#c3aa83')
  png('entity/signs/'+('hanging/' if hanging else '')+wood,tex)
  im=canvas();d=ImageDraw.Draw(im)
  if hanging:
   for a in [3,12]:d.line((a,0,a,6),'#48393c',2);d.point((a,2),'#f3d993')
  else:d.rectangle((7,7,8,15),shade(col,-46))
  y=5 if hanging else 2
  d.rectangle((1,y,14,y+7),fill=col,outline=shade(col,-50))
  d.line((2,y+1,13,y+1),shade(col,28));d.line((4,y+3,11,y+3),shade(col,-80));d.line((5,y+5,9,y+5),shade(col,-74));icon(k,im)
vanilla.close()

# Material sprites, with silhouettes and highlights designed at inventory scale.
names=dict(unicorn='独角兽毛',dragon='火龙心弦',phoenix='凤凰羽毛',brass_ring='黄铜箍环',pale_oak_blank='苍白橡木杖坯',mandrake_root='曼德拉草根',root_slices='曼德拉草根片',root_powder='曼德拉草根粉',pestle='研磨杵',earmuffs='防护耳罩',mandrake_seeds='曼德拉草种子',knut='铜纳特',sickle='银西可',galleon='金加隆')
for k,title in names.items():
 lang['item.mc_hp.'+k]=title
 im=canvas();d=ImageDraw.Draw(im);line=d.line;box=d.rectangle
 if k in ['knut','sickle','galleon','brass_ring']:
  dark,mid,light,shine={'knut':('#602a24','#b45a33','#f29253','#ffdaa1'),'sickle':('#353954','#838cab','#ccdbeb','#ffffff'),'galleon':('#7d3915','#e89b21','#ffdd59','#ffffbb'),'brass_ring':('#653322','#b5702b','#f6bf55','#fff9bc')}[k]
  for i,c in enumerate([dark,mid,light,dark,mid]):d.ellipse((1+i,1+i,14-i,14-i),fill=c)
  d.arc((2,2,13,13),190,300,fill=shine);d.arc((1,1,14,14),20,105,fill=dark)
  if k=='brass_ring':d.ellipse((4,4,11,11),fill=(0,0,0,0))
  if k=='knut':d.polygon([(7,5),(10,8),(8,10),(5,7)],fill=light);box((7,7,8,8),dark)
  if k=='sickle':d.ellipse((5,5,10,10),shine);d.ellipse((7,4,11,8),mid)
  if k=='galleon':d.polygon([(7,4),(8,6),(11,7),(9,8),(8,11),(7,9),(4,8),(6,7)],fill=shine)
 if k=='unicorn':
  for offset,c in [(2,'#70639c'),(1,'#b4ccfc'),(0,'#fffdf4')]:
   line([(2+offset,14),(2+offset,11),(8+offset,8),(9+offset,4),(12+offset,1)],c)
   line([(4+offset,14),(5+offset,12),(10+offset,9),(10+offset,5),(12+offset,1)],c)
  line((8,4,11,6),'#b98233',2);line((8,4,10,5),'#fff299');line((4,4,6,4),'white');line((5,3,5,5),'white')
 if k=='dragon':
  path=[(1,14),(7,10),(5,6),(9,3),(12,9),(7,10),(6,5),(11,4),(14,1)]
  for a,c in [(4,'#551d2e'),(2,'#ba3135'),(1,'#ff9170')]:line(path,c,a)
  line((9,9,10,11),'#ffd564',2);line((11,3,13,5),'#ffd564')
 if k=='phoenix':
  d.polygon([(4,12),(3,8),(6,5),(6,8),(8,3),(14,0),(14,5),(11,6),(13,6),(9,10),(6,11)],fill='#a62636')
  d.polygon([(4,11),(8,6),(9,4),(13,1),(11,6),(7,10)],fill='#ef5926')
  line([(1,15),(8,8),(12,3)],'#ffcf49');line((8,7,8,5),'#fff0a1');line((6,10,10,8),'#ffab28')
 if k in ['pestle','pale_oak_blank']:
  a,b,c=('#403347','#887e91','#d9cdbe') if k=='pestle' else ('#8b6957','#d1ba98','#ffefd2')
  for w,t in [(5,a),(3,b),(1,c)]:line((3,12,12,3),t,w)
  if k=='pestle':d.ellipse((1,9,6,14),b,a);line((2,11,4,10),c)
  else:line((7,6,9,8),'#9f5d28',2)
 if k=='earmuffs':
  d.arc((2,1,13,15),180,360,'#422335',3);d.arc((3,2,12,15),180,360,'#bb7256')
  for a in [0,10]:
   d.ellipse((a,6,a+5,14),'#4d2437');d.ellipse((a+1,7,a+4,13),'#9d3745');line((a+2,8,a+2,10),'#ffae89');box((a+2,10,a+3,11),'#ffd173')
 if k=='mandrake_root':
  for a in (3,7,11):line([(8,6),(a,2),(a+1,1)],'#345a36',3);line((8,6,a,1),'#9fc143')
  for a in [4,10]:line([(7,9),(a,12),(a+1,14)],'#8a4b2d',3)
  d.ellipse((3,4,12,12),'#cb8548','#583020');line((6,5,9,5),'#ffcd78');d.point((5,8),'#301729');d.point((10,8),'#301729');box((7,9,8,10),'#43212a')
 if k in ['root_slices','mandrake_seeds']:
  for a,b in [(7,2),(2,6),(7,9)]:
   if k=='root_slices':d.ellipse((a,b,a+7,b+5),'#e7b36a','#824227');line((a+2,b+2,a+4,b+2),'#fff0a9')
   else:d.ellipse((a,b,a+4,b+5),'#7a4433','#38251f');line((a+1,b+2,a+2,b+1),'#f2b652');line((a+3,b+1,a+5,b-1),'#89ab39',2)
 if k=='root_powder':
  d.polygon([(1,12),(7,5),(10,6),(15,12),(7,14)],fill='#c5894c',outline='#783a28')
  for a,b in [(3,11),(7,7),(7,9),(5,9),(9,10),(6,4),(12,6),(3,5)]:line((a,b,a+1,b),'#ffe289')
 icon(k,im)
armor=canvas(64,32);d=ImageDraw.Draw(armor)
for a,b in [(0,8),(16,8)]:
 d.rectangle((a+3,b,a+4,b+4),'#552334');d.rectangle((a+1,b+3,a+6,b+7),'#631f31');d.rectangle((a+2,b+3,a+5,b+6),'#ac3841');d.rectangle((a+3,b+4,a+4,b+5),'#efb04e')
d.rectangle((8,3,15,4),'#823449');d.line((8,3,15,3),'#de915c');png('models/armor/earmuffs',armor)
lang['block.mc_hp.mandrake']='曼德拉草';lang['block.mc_hp.wand_light']='荧光闪烁'
state('wand_light',dict(textures=dict(particle='minecraft:block/glass'),elements=[]))
variants={}
for age in range(8):
 im=canvas();d=ImageDraw.Draw(im);baseY=15-age//2
 for s in (1,-1):
  for t in range(1+age//3):
   a=8+s*(age//2+t+1);b=baseY-3-age+t*3
   d.line((8,baseY,a,b),'#51652a',2)
   d.polygon([(a,b),(a+s*2,b-1),(a+s,b+3),(8,baseY)],fill=['#74a63c','#3e822f','#255c32'][t])
   d.line((a,b,8,baseY-1),'#b3cf4c')
 if age>=4:d.ellipse((5,baseY-1,11,17),'#c18951','#694026')
 if age>=6:
  d.point((7,baseY+1),'#381f27');d.point((10,baseY+1),'#381f27')
 if age==7:
  d.rectangle((8,14,9,15),'#572621')
  for a,b in [(4,5),(9,2),(12,8)]:d.ellipse((a-1,b-1,a+1,b+1),'#9e56a4');d.point((a,b),'#fff5b7')
 k='mandrake_'+str(age);png('block/'+k,im);variants['age='+str(age)]=dict(model=blk(k))
 j('models/block/'+k,dict(parent='minecraft:block/crop',textures=dict(crop=blk(k))))
j('blockstates/mandrake',dict(variants=variants))
tag('mandrake','crops',['blocks']);tag('dittany','crops',['blocks'])
data('mc_hp/loot_tables/blocks/mandrake',dict(type='minecraft:block',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name=hp('mandrake_seeds'))])]))

# Block models use integer voxel dimensions. All four horizontal faces are usable.
palette=dict(walnut='#69402d',edge='#402935',maple='#ae7148',brass='#c08e43',glint='#ffdc72',ink='#263348',cloth='#39436b',paper='#ebce91',wax='#ffedba',fire='#fff988',stone='#716877',basalt='#413949',red='#b13f42',blue='#36a8b1',jade='#3c8973',glass='#a4dfcf')
for u,(tone,col) in enumerate(palette.items()):png('block/inlay_'+tone,grain(col,16,16,random.Random(u)))
def box(x,y,z,X,Y,Z,tone):
 elements.append({'from':[x,y,z],'to':[X,Y,Z],'faces':{side:dict(texture='#'+tone) for side in ['north','south','west','east','up','down']}})
def layer(p,y,h,t):box(p,y,p,16-p,y+h,16-p,t)
def corners(p,y,h,width,t):
 for a in (p,16-p-width):
  for b in (p,16-p-width):box(a,y,b,a+width,y+h,b+width,t)
for k,title in dict(wand_bench='星纹制杖台',ledger='巫师商账簿',mortar='石研钵',cutting_board='药材砧板',scroll_stack='羊皮纸卷',brass_lantern='黄铜提灯',potion_shelf='魔药陈列架',candle_cluster='错落烛台').items():
 lang['block.mc_hp.'+k]=title;elements=[]
 if k=='wand_bench':
  corners(1,0,2,4,'edge');corners(1,2,8,4,'walnut');corners(1,3,1,4,'brass')
  layer(2,2,1,'maple');layer(1,9,4,'walnut');layer(0,13,1,'brass');layer(0,14,1,'edge')
  layer(0,15,1,'maple');box(2,15.1,2,14,16.1,14,'ink')
  for a in (0,1):
   for b in (0,15):
    def rail(x,y,z,X,Y,Z,t):box(*([z,y,x,Z,Y,X] if a else [x,y,z,X,Y,Z]),t)
    rail(3,9,b,13,13,b+1,'edge');rail(4,10,b,12,12,b+1,'maple');rail(7,10,b-.1,9,12,b+1.1,'brass')
  for a in (3,12):
   for b in (3,12):box(a,16.1,b,a+1,16.2,b+1,'glint')
  for a in range(-3,4):
   z=abs(a)
   for b in [8-(3-z),8+3-z] if z<3 else [8]:box(8+a,16.1,b,9+a,16.2,b+1,'brass')
  box(8,16.1,8,9,16.2,9,'glint')
 elif k=='ledger':
  box(1,0,3,15,1,13,'red')
  for a in (2,8):box(a,1,3,a+6,3,13,'paper');box(a+1,3,3,a+5,4,13,'wax')
  for a in [3,9]:
   for b in (5,7,9):box(a,4,b,a+3,4.1,b+1,'walnut')
  box(7,3,2,8,4,13,'red');box(11,4,10,13,5,12,'glint')
 elif k=='cutting_board':
  box(1,0,3,15,2,13,'maple')
  for a in [2,13]:box(a,0,3,a+1,2.1,13,'walnut')
  for a in [5,7,8]:box(a,2,7,a+.4,2.1,11,'walnut')
 elif k=='mortar':
  layer(4,0,2,'basalt');layer(5,2,2,'stone');layer(4,4,1,'basalt');layer(3,5,1,'stone')
  for a in [3,11]:box(a,6,3,a+2,9,13,'stone');box(5,6,a,11,9,a+2,'stone')
  layer(5,6,1,'basalt');corners(3,7,2,2,'basalt')
 elif k=='potion_shelf':
  for y in [0,7,14]:layer(0,y,2,'walnut')
  corners(0,2,12,2,'edge');box(2,2,7,14,14,9,'edge')
  for y in [2,9]:
   for z in [2,11]:
    for a,t in enumerate(['red','blue','jade']):
     x=2+a*4
     box(x,y,z,x+3,y+3,z+3,t);box(x+1,y+3,z+1,x+2,y+4,z+2,'glass');box(x+1,y+4,z+1,x+2,y+5,z+2,'maple')
     box(x,y+1,z-.1,x+1,y+2,z+3.1,'glass')
 elif k=='brass_lantern':
  layer(3,0,1,'edge');layer(4,1,1,'brass');layer(5,2,7,'fire');corners(4,2,7,1,'brass')
  layer(3,9,1,'brass');layer(4,10,1,'edge');layer(5,11,1,'brass')
  for x in (6,9):box(x,12,7,x+1,14,9,'edge')
  box(6,14,7,10,15,9,'edge')
 elif k=='candle_cluster':
  layer(3,0,1,'edge');layer(4,1,1,'brass')
  for x,z,y in [(8,8,8),(5,6,6),(9,5,5)]:
   box(x,2,z,x+2,y,z+2,'wax');box(x,y,z,x+1,y+2,z+1,'fire');box(x,y,z+1,x+1,y+1,z+2,'glint')
 else:
  for z,y,t in [(4,0,'red'),(8,0,'jade'),(6,3,'brass')]:
   box(2,y,z,14,y+3,z+3,'paper');box(7,max(0,y-.05),z-.05,9,y+3.05,z+3.05,t)
   for a in (1,14):box(a,y+1,z+1,a+1,y+2,z+2,'walnut')
 used={f['texture'][1:] for el in elements for f in el['faces'].values()}
 state(k,dict(parent='minecraft:block/block',textures={t:blk('inlay_'+t) for t in sorted(used)}|dict(particle=elements[0]['faces']['up']['texture']),elements=elements))
 j('models/item/'+k,dict(parent=blk(k)));loot(k)
 tag(k,'mineable/pickaxe' if k in ['mortar','brass_lantern'] else 'mineable/axe',['blocks'])
for path,vals in tags.items():data(path,dict(replace=False,values=sorted(set(vals))))
P='#minecraft:planks';G='minecraft:gold_nugget';B='minecraft:book';C='minecraft:copper_ingot';S='minecraft:stone'
recipe('brass_ring',' C /G G/ C ',4,C=C,G=G)
recipe('pale_oak_blank',['minecraft:birch_planks','minecraft:white_dye'])
recipe('wand_bench','PRP/PBP/P P',P=P,R='brass_ring',B='minecraft:crafting_table')
recipe('ledger','G/B/P',G=G,B=B,P=P)
recipe('earmuffs','LLL/W W',L='minecraft:leather',W='#minecraft:wool')
recipe('mortar','S S/ S /SSS',S=S)
recipe('pestle','  S/ S /S  ',S=S)
recipe('cutting_board','PPK',P=P,K='minecraft:stick')
recipe('potion_shelf','PPP/VVV/PPP',P=P,V='minecraft:glass_bottle')
recipe('brass_lantern',' C /GLG/ C ',C=C,L='minecraft:lantern',G=G)
recipe('candle_cluster','CCC/ P ',C='minecraft:candle',P=P)
recipe('scroll_stack',['minecraft:paper']*3+['minecraft:string'])
recipe('cauldron',['minecraft:cauldron','minecraft:amethyst_shard'])
