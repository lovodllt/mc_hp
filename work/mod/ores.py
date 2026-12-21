"""Hand-authored pixel patterns and voxel geometry. Generated alongside content.py."""
import random
kinds=['amber','moonsilver','dragonfire','shadow','stardust']
titles=['琥珀','月银','龙火晶','幽影晶','星尘']
gems=['raw_amber','raw_moonsilver','dragonfire_crystal','shadow_crystal','stardust']
palettes=[['482120','8e3b18','d96910','f69f1e','ffce4e','fff1a6','fffada'],
 ['27374c','485779','6c8aa6','93b9d1','c2e7f7','ebffff','ffffff'],
 ['380f22','741028','c52923','f75521','ff9733','ffda66','fffaba'],
 ['15122a','2b1845','482278','6e39b5','a470ec','dcaaff','f4eeff'],
 ['100f29','1e2457','313f8f','516ac1','76c2ff','ffcd59','fffbcb']]
P=[['#'+x for x in pal] for pal in palettes]
def blockdef(k,title,model,tier='iron',inv=True):
 lang['block.mc_hp.'+k]=title
 if model:state(k,model)
 if inv:j('models/item/'+k,dict(parent=blk(k)))
 tag(k,'mineable/pickaxe',['blocks'])
 if tier:tag(k,'needs_'+tier+'_tool',['blocks'])
 loot(k)
def unit(k):
 return dict(parent='minecraft:block/cube_all',textures={'all':blk(k)})
def drop(k,gem,bonus=False):
 silk=dict(condition='minecraft:match_tool',predicate=dict(enchantments=[dict(enchantment='minecraft:silk_touch',levels=dict(min=1))]))
 a=dict(type='minecraft:item',name=hp(k),conditions=[silk])
 b=dict(type='minecraft:item',name=hp(gem),functions=[dict(function='minecraft:apply_bonus',enchantment='minecraft:fortune',formula='minecraft:ore_drops'),dict(function='minecraft:explosion_decay')])
 pools=[dict(rolls=1,entries=[dict(type='minecraft:alternatives',children=[a,b])])]
 if bonus:pools.append(dict(rolls=1,conditions=[dict(condition='minecraft:inverted',term=silk),dict(condition='minecraft:random_chance',chance=.04)],entries=[dict(type='minecraft:item',name=hp(bonus))]))
 loot(k,dict(type='minecraft:block',pools=pools))
def stamp(im,x,y,pattern,pal,rev=False):
 for j0,row in enumerate(pattern.split('/')):
  for i0,ch in enumerate(row[::-1] if rev else row):
   if ch!='.' and 0<=x+i0<im.width and 0<=y+j0<im.height:im.putpixel((x+i0,y+j0),ImageColor.getrgb(pal[int(ch)]))
def rock(name,base,seed):
 r=random.Random(seed);im=canvas();d=ImageDraw.Draw(im)
 for y in range(16):
  for x in range(16):d.point((x,y),shade(base,r.randrange(-6,7)))
 for t in range(46):
  x,y=r.randrange(16),r.randrange(16);v=r.randrange(-16,14)
  w=r.randrange(1,5);h=r.randrange(1,3);d.rectangle((x,y,x+w,y+h),shade(base,v));d.line((x,y,x+w-1,y),shade(base,v+6))
 if name=='meteorite':
  for x,y in [(1,1),(8,6),(2,11),(12,0),(14,13)]:
   stamp(im,x,y,'.110./10001/10002/.233.',['#151526','#252238','#454963','#616580'])
 return im
png('block/meteorite',rock('meteorite','#333247',375))
blockdef('meteorite','陨石岩',unit('meteorite'));drop('meteorite','meteorite','meteoric_iron')
veins=['.111./16531/15321/13431/.121.','..44/4653/5321/21..','..4/.53/362/521/21.','..4./.531/4621/321./21..','..5../..4../54645/..4../..5..']
for ix,(ore,label,gem,pal) in enumerate(zip(kinds,titles,gems,P)):
 for deep in ([True] if ix==4 else [False,True]):
  k=('deepslate_' if deep and ix!=4 else '')+ore+'_ore'
  im=rock('meteorite' if ix==4 else k,'#333247' if ix==4 else '#48484f' if deep else '#79797b',ix+18*deep)
  d=ImageDraw.Draw(im)
  if ix==4:
   d.line([(0,12),(3,12),(8,7),(10,7),(14,3),(15,3)],pal[2],3)
   d.line([(0,12),(3,12),(8,7),(10,7),(14,3),(15,3)],pal[4])
   for x,y in [(0,2),(6,5),(11,10)]:stamp(im,x,y,veins[ix],pal)
   for x,y in [(10,2),(3,8),(6,13),(14,4)]:d.point((x,y),pal[5])
  else:
   if ix==1:d.line([(0,12),(5,10),(7,7),(12,5),(15,1)],pal[1],2)
   if ix==2:d.line([(0,7),(4,9),(8,5),(9,8),(15,11)],pal[2])
   for i,(x,y) in enumerate([[(1,1),(9,5),(3,10)],[(1,10),(5,7),(9,4),(12,1),(1,2),(10,11)],[(1,2),(5,5),(8,1),(11,8),(2,10)],[(1,5),(5,1),(9,7),(4,10),(12,1)]][ix]):
    stamp(im,x,y,veins[ix],pal,ix==0 and i==1)
   for x,y in [(10,2),(1,13),(7,9),(13,13)]:stamp(im,x,y,'43/21',pal)
  png('block/'+k,im);blockdef(k,('深层' if deep and ix!=4 else '')+label+'矿石',unit(k),'stone' if ix==0 else 'iron' if ix in (1,2,3) else 'diamond')
  drop(k,gem,'star_core' if ix==4 else False)
  tag(k,'ores/'+ore,['blocks','items'])
 k=ore+'_block'
 im=canvas();d=ImageDraw.Draw(im)
 for y in range(16):
  for x in range(16):
   dist=min(x,y,15-x,15-y);v=[0,4 if x+y<16 else 1,2][min(dist,2)]
   if dist>1:v=2+int((x+2*y)%13<5)+int((x+2*y)%13<2) if ix==1 else 1+int((x+y)%9<4)
   d.point((x,y),pal[v])
 if ix!=1:
  for r,c in [(6,0),(5,3),(4,1),(3,2)]:d.polygon([(7,7-r),(8+r,7),(8,8+r),(7-r,8)],fill=pal[c])
  stamp(im,5,5,'.44../.65../46345/..4../..5..',pal)
  for x,y in [(2,2),(12,2),(2,12),(12,12)]:stamp(im,x,y,'54/31',pal)
 png('block/'+k,im);blockdef(k,label+'块',unit(k))
 g='moonsilver_ingot' if ix==1 else gem
 recipe(k,'AAA/AAA/AAA',A=g);recipe(g,[k],9)
 if ix in [2,3]:
  k=ore+'_cluster';blockdef(k,label+'簇',None);drop(k,gem)
  pieces=[];tex={'particle':blk(ore+'_block')}
  for a,c in enumerate(pal):
   path=ore+'_facet_'+str(a);tex[str(a)]=blk(path)
   png('block/'+path,grain(c,16,16,random.Random(a),True))
  def prism(x,z,h,width,lean,other=False):
   rings=[(0,2,width*.88,1),(2,h-3,width,2),(h-3,h-1,width*.72,3),(h-1,h,width*.4,4)]
   if ix==3:rings=[(0,h*.52,width,1),(h*.52,h-2,width*.76,2),(h-2,h-1,width*.57,3),(h-1,h,width*.27,4)]
   for y,u,w0,shade0 in rings:
    w=w0*.5
    def section(x0,z0,x1,z1,offset):
     tones=[shade0+offset,shade0-1,shade0+1,shade0,shade0+2,1]
     faces={f:dict(texture='#'+str(max(0,min(6,n)))) for f,n in zip(['north','east','south','west','up','down'],tones)}
     pieces.append({'from':[x0,y,z0],'to':[x1,u,z1],'faces':faces,'rotation':dict(origin=[x,0,z],axis='x' if other else 'z',angle=lean)})
    section(x-w,z-w,x+w,z+w,0)
    section(x-w*.8,z-w-.05,x-w*.47,z+w+.05,2)
    if ix==2 and shade0==2:section(x-w*.2,z-w-.04,x+w*.55,z-w+.02,1)
  formation=[(8,9,15,3.4,0),(5,8,10,2.3,22.5),(11,9,12,2.5,-22.5),(8,5,8,2,-22.5,True),(7,11,8,2,22.5,True),(5,5,6,1.8,0),(11,5,7,1.7,0)]
  if ix==2:formation=[(7,9,12,4.5,22.5),(9,8,10,4,-22.5),(6,7,8,3.7,45),(10,8,8,3.4,-45),(7,6,7,4,-45,True),(10,10,6,3.2,45,True),(4,10,6,2.8,0),(11,5,6,2.8,0)]
  for args in formation:prism(*args)
  j('models/block/'+k,dict(parent='minecraft:block/block',textures=tex,elements=pieces))
  j('blockstates/'+k,dict(variants={'facing='+f:dict(model=blk(k),x=x,y=y) for f,x,y in [('up',0,0),('down',180,0),('north',90,0),('east',90,90),('south',90,180),('west',90,270)]}))
  recipe(k,' A /AAA',A=gem)
for mode,ticks in [('smelting',200),('blasting',100)]:
 data('mc_hp/recipes/moonsilver_'+mode,dict(type='minecraft:'+mode,ingredient=[dict(item=hp(k)) for k in ('moonsilver_ore','deepslate_moonsilver_ore','raw_moonsilver')],result=hp('moonsilver_ingot'),experience=.8,cookingtime=ticks))
recipe('moonsilver_ring',' M /M M/ M ',4,M='moonsilver_ingot')


jade=['#102837','#164835','#16755a','#2ca972','#63ef97','#aeffbd','#faffd9']
for k,title,i in [('raw_amber','粗琥珀',0),('amber_powder','琥珀粉',0),('raw_moonsilver','粗月银',1),('moonsilver_ingot','月银锭',1),('moonsilver_ring','月银箍环',1),('dragonfire_crystal','龙火晶',2),('shadow_crystal','幽影晶',3),('stardust','星尘',4),('meteoric_iron','陨铁碎片',1),('star_core','星核',4),('floo_powder','飞路粉',5),('floo_box','飞路粉盒',5),('floo_permit','飞路网登记证',0)]:
 lang['item.mc_hp.'+k]=title
 pal=jade if i==5 else P[i];im=canvas();d=ImageDraw.Draw(im)
 if k=='raw_amber':stamp(im,2,1,'....00000.../..00455430../.0556664330./056644433210/055433332210/054433221210/043322112210/043322122310/032223334310/032333444210/.0233443210./..01111100../....0000....',pal)
 if k=='raw_moonsilver':
  for x,y in [(3,2),(1,6),(8,4),(6,9)]:stamp(im,x,y,'..000../.06540./0665430/0544330/0433220/.02110./..000..',pal)
 if k=='moonsilver_ring':
  for a,c in enumerate([0,2,5,1]):d.ellipse((a+1,a+1,14-a,14-a),fill=pal[c])
  d.ellipse((5,5,10,10),(0,0,0,0));d.arc((2,2,13,13),185,285,pal[6]);stamp(im,9,0,veins[4],pal)
 if k=='moonsilver_ingot':stamp(im,0,3,'......000000..../.....06555540.../....0655555430../...065544444430./..0655544433320./.065554333322210/054443332221110./04333221111000../.0221110000...../..00000.........',pal)
 if k in ('dragonfire_crystal','shadow_crystal','meteoric_iron'):
  stamp(im,2,0,'..........0./........050./.......0540./......06530./.....0654310/....06544320/...065434210/..065433320./.065433210../.05433310.../.0433210..../.032210...../..0110....../..000.......',pal,k=='shadow_crystal')
  stamp(im,1 if i!=3 else 10,8,veins[2],pal)
 if k.endswith('_powder') or k=='stardust':
  stamp(im,1,5,'......00....../.....0650...../....064430..../...05334320../..0643432220./.053234322310/0434232221100/.0011111000../...00000.....',pal)
  for x,y in [(1,6),(5,3),(11,5),(14,8),(1,13),(9,2)]:d.point((x,y),pal[5])
  stamp(im,9,0,veins[4],pal)
 if k=='star_core':
  for a,c in [(7,0),(6,3),(5,2),(4,1)]:d.polygon([(7,7-a),(8+a,7),(8,8+a),(7-a,8)],fill=pal[c])
  stamp(im,3,3,'....4..../....5..../..4.6.4../...565.../456666654/...565.../..4.6.4../....5..../....4....',pal)
 if k=='floo_box':
  d.rectangle((1,4,14,14),pal[0]);d.rectangle((2,5,13,13),pal[2]);d.rectangle((1,6,14,7),'#d79340')
  d.rectangle((3,2,12,4),'#74492c');d.rectangle((4,3,11,3),'#f9c666');stamp(im,5,7,veins[4],pal)
 if k=='floo_permit':
  d.rectangle((2,1,12,14),'#593422');d.rectangle((3,2,11,13),'#ebcf88')
  for y in [4,6,8,10]:d.line((5,y,9,y),'#af7845')
  d.rectangle((1,1,13,2),'#ce914c');d.ellipse((8,8,14,14),jade[2],jade[0]);stamp(im,9,9,veins[4],jade)
 icon(k,im)


# 3 x 3 x 1 multiblock. Full source geometry and the item share the same pixels.
materials=dict(brick='#a6523b',clay='#b86648',redstone='#8d4436',mortar='#532f2b',ash='#332630',coal='#21181d',iron='#434049',soot='#1b161e',oak='#6e3926',wood='#995630',bark='#522e24',bronze='#bb7936',gold='#e4ad50',sun='#ffe098',slate='#605f69',rock='#908b88',lime='#b8b1a4',carve='#d2c7b1',pearl='#ecdfc1',jade='#197865',gem='#70f4b5',onyx='#1d1a29',black='#2b2937',jet='#413b4b',edge='#535060',coalred='#bf3821',rose='#ff9744',wine='#672538')
for m,c in materials.items():
 r=random.Random(m);im=canvas()
 for x in range(16):
  for y in range(16):
   v=r.randrange(-6,6)+round(4*sin(x//2+y*7.3))
   if m in ['wood','bark','oak']:v+=round(10*cos(y*3.6+x*.2))
   if m in ['bronze','gold','sun']:v+=round(10*cos((x+y)*.77))
   im.putpixel((x,y),shade(c,v))
 png('block/floo_'+m,im)
for hot in (False,True):
 im=canvas(16,16*16)
 ramp=['#07725e','#10a962','#25dd70','#6fff8c','#baffbd','#fbffce'] if hot else ['#ba2418','#e54617','#ff7517','#ffad29','#ffdc4d','#fff4b0']
 for frame in range(16):
  phase=frame*pi/8
  for x in range(16):
   for y in range(16):
    v=0
    for a,h,width,q in [(1,8,2.8,.5),(4,12,3.7,1.3),(8,15,3.8,3.8),(11,10,3,2.2),(14,8,2.5,5)]:
     t=y/(h+2.6*sin(phase*2+q*3))
     dist=abs(x-a-sin(phase+q+.51*y)*t*2.4)
     v=max(v,(1-t*.80)-dist/(width+.55*sin(q+phase+t*4))*.63 if t<=1 else 0)
    if v>.16:im.putpixel((x,16*frame+15-y),ImageColor.getrgb(ramp[min(5,int((v-.14)*6.8))]))
 name='floo_'+('green' if hot else 'fire')
 png('block/'+name,im);dump(assets/('textures/block/'+name+'.png.mcmeta'),dict(animation=dict(frametime=2)))
def fireplace(style):
 raw=[]
 def cub(a,b,c,x,y,z,t):
  raw.append([a,b,c,x,y,z,t])
 def pair(a,b,c,x,y,z,t):
  cub(a,b,c,x,y,z,t);cub(48-x,b,c,48-a,y,z,t)
 def band(m,y,h,p=0,z=1):
  cub(p,y,z,48-p,y+h,16,m)
 def badge(x,y,z,r,mat):
  for i in range(-r,r+1):
   a=r-abs(i)
   cub(x+i,y-a,z,x+i+1,y+a+1,z+.65,mat)
 # Inner herringbone brickwork, iron grate and charred logs.
 cub(10,1,14,38,35,16,'soot')
 for row in range(8):
  for j0 in range(-1,4):
   a=11+j0*8+row%2*4
   if 11<a+8 and a<37:cub(max(11,a),row*4+1,13.3,min(37,a+7.7),row*4+4.6,14,'ash' if (j0+row)%3==0 else 'coal')
 cub(9,0,2,39,2,16,'ash')
 for a in [15,29]:cub(a,2,3,a+3,4,12,'iron')
 for j0 in range(3):
  cub(14+j0,2.2+j0*1.3,6+j0*1.8,34-j0,4+j0*1.3,8+j0*1.8,'coalred' if j0==1 else 'bark')
 for a in range(15,34,3):
  cub(a,3,5,a+1,4,8,'rose');cub(a,2,2,a+1,6,3,'iron')
 cub(14,3,1.6,34,5,2.5,'coal')
 for a in (13,34):
  cub(a,2,2,a+1,8,4,'iron');cub(a-.5,7,1.5,a+1.5,9,4.5,'bronze')
 if style==0:
  pair(2,0,4,12,40,16,'mortar')
  cub(12,32,4,36,40,16,'mortar')
  for r0 in range(10):
   for j0 in range(-1,6):
    a=2+j0*8+(r0%2)*4
    for l,u in ([(2,12),(36,46)] if r0<8 else [(2,46)]):
     if a+7.7>l and a<u:cub(max(l,a),r0*4+.18,3.3,min(u,a+7.7),r0*4+3.8,4.1,['brick','clay','brick','redstone'][(r0*5+j0*3)%4])
  pair(1,0,1,14,3,16,'bark');pair(2,3,1.7,13,5,16,'wood')
  pair(1,26,2,13,29,16,'bark');pair(2,29,1,14,31,16,'wood')
  for i in range(4):pair(10+2*i,30+i,2,14+2*i,35+i,11,'clay' if i%2 else 'brick')
  cub(19,34,1,29,39,10,'brick')
  band('bark',39,2,1,2);band('wood',41,4,0,0);band('oak',45,1,0,0)
  for a in [5,40]:
   cub(a,40,-.1,a+3,46,1,'iron')
   for b in (41,44):cub(a+1,b,-.3,a+2,b+1,0,'bronze')
  pair(4,32,1,10,35,5,'oak');pair(5,35,1,9,40,5,'wood')
  badge(23,37,0,3,'bark');badge(23,37,-.25,2,'bronze')
 elif style==1:
  pair(2,0,5,12,40,16,'slate')
  for a in range(7):pair(2,5*a,4,12,5*a+4.7,14,'rock' if a%2 else 'lime')
  for a in (2,6,10):
   pair(a,5,1.8,a+2,27,6,'carve')
   pair(a+.5,6,1.4,a+1.5,26,2,'pearl')
  for y,h,m,p in [(0,3,'slate',0),(3,1,'carve',0),(4,2,'rock',1),(26,2,'rock',1),(28,2,'carve',0),(30,1,'slate',0)]:
   pair(p,y,.6,14-p,h+y,16,m)
  cub(4,37,4,44,43,16,'slate')
  for i in range(6):
   pair(10+i*2,30+i*1.55,2,14+i*2,36+i*1.55,14,'carve' if i%2==0 else 'lime')
   pair(10+i*2,29+i*1.55,1,13+i*2,31+i*1.55,5,'rock')
  pair(1,31,3,10,43,16,'lime')
  for a in (2,6):pair(a,32,2,a+3,41,5,'rock');pair(a+1,33,1.7,a+2,39,3,'slate')
  band('rock',42,1,1);band('carve',43,2,0,0);band('slate',45,1,1);band('lime',46,2,0,0)
  badge(23,40,.4,5,'slate');badge(23,40,0,4,'bronze');badge(23,40,-.3,3,'jade');badge(23,40,-.6,1,'gem')
 else:
  pair(2,0,3,12,40,16,'black')
  for i in range(4):pair(3+i*2,5,1.8,4+i*2,30,5,'jet' if i!=2 else 'bronze')
  for y,h,m,a in [(0,2,'onyx',0),(2,1,'gold',0),(3,2,'jet',1),(5,1,'bronze',2),(28,1,'gold',2),(29,3,'jet',1),(32,1,'gold',0)]:
   pair(a,y,1,14-a,h+y,16,m)
  for y,m,r0 in [(17,'onyx',4),(17,'bronze',3),(17,'black',2),(17,'gold',1)]:
   pair(7-r0,y-1,1+r0*.1,8+r0,y+2,2,m);pair(6.5,y-r0,1+r0*.1,8.5,y+1+r0,2,m)
  for i in range(3):pair(11+i*2,30+i,3,14+i*2,36+i,15,'onyx')
  band('black',33,8,2,3);band('bronze',34,1,2,2);band('gold',40,1,1,1)
  band('jet',41,2,1,1);band('onyx',43,2,0,0);band('bronze',45,1,0,0);band('black',46,2,0,0)
  for a in (5,9,13,17):pair(a,36,2,a+2,39,4,'bronze' if a%3 else 'gold')
  badge(23,37,1.4,6,'onyx');badge(23,37,1,5,'gold');badge(23,37,.6,4,'wine')
  cub(23,34,0,24,41,1,'sun');cub(21,37,0,26,38,1,'sun')
 return raw


flooModels=[]
for idx,k in enumerate(['cottage_fireplace','college_fireplace','manor_fireplace']):
 title=['乡村','学院','贵族'][idx]+'飞路网壁炉'
 blockdef(k,title,None,None,False)
 raw=fireplace(idx)
 flooModels.append(raw)
 def obj(coords,material,uv=None):
  faces={d:dict(texture='#'+material) for d in ['down','up','north','south','east','west']}
  if uv:
   for face in faces.values():face['uv']=uv
  return {'from':coords[:3],'to':coords[3:],'faces':faces}
 def part(parts):
  mats=sorted({s['faces']['north']['texture'][1:] for s in parts})
  return dict(parent='minecraft:block/block',textures={m:blk('floo_'+m) for m in mats}|dict(particle=blk('floo_'+['brick','lime','jet'][idx])),elements=parts)
 inv=[obj([round(x/3,4) for x in e[:6]],e[6],[0,0,16,16]) for e in raw]
 inv.append(obj([5.3,1.4,2,10.7,6.7,2.1],'fire',[0,0,16,16]))
 m=part(inv);m['display']=dict(gui=dict(rotation=[25,32,0],scale=[.72]*3));j('models/item/'+k,m)
 variants={}
 for i in range(9):
  x=i%3*16;y=i//3*16
  parts=[]
  for a,b,c,X,Y,Z,mat in raw:
   if X>x and a<x+16 and Y>y and b<y+16:parts.append(obj([max(a-x,0),max(b-y,0),c,min(X-x,16),min(Y-y,16),Z],mat))
  for green in [False,True]:
   sub=k+'_'+str(i)+('_green' if green and i in (1,4) else '')
   q=parts.copy()
   if i in [1,4]:
    bottom,top=(3,32 if green else 19)
    uv=[0,16*(top-min(top,y+16))/(top-bottom),16,16*(top-max(bottom,y))/(top-bottom)]
    for z in (5.1,10.2):q.append(obj([0,max(bottom-y,0),z,16,min(16,top-y),z+.03],'green' if green else 'fire',uv))
   j('models/block/'+sub,part(q))
   for ang,d in enumerate(('north','east','south','west')):variants[f'facing={d},green={str(green).lower()},part={i}']=dict(model=blk(sub),y=ang*90)
 j('blockstates/'+k,dict(variants=variants))
 recipe(k,'TTT/S S/SFS',T=['#minecraft:planks','minecraft:chiseled_stone_bricks','minecraft:gold_ingot'][idx],S=['minecraft:bricks','minecraft:stone_bricks','minecraft:polished_blackstone_bricks'][idx],F='minecraft:campfire')
dump(cache/'floo.geo.json',flooModels)
for path,vals in tags.items():
 if '/ores/' in path:path=path.replace('minecraft/tags/','forge/tags/')
 data(path,dict(replace=False,values=sorted(set(vals))))
