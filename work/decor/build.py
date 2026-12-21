"""Voxel furnishings. Design coordinates are 1/32 block; z increases away from the viewer."""
from pathlib import Path
from math import *
import json,uuid,base64,struct,zlib,random
root=Path(__file__).resolve().parents[2]
work=root/'work/decor'
out=root/'outputs/blocks/decor'
view=root/'outputs/collections/decor'
view.mkdir(exist_ok=True,parents=True)
def read(p):return p.read_text('utf8')
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=1),'utf8')
def encode(b):return base64.b64encode(b).decode()
def uid(a):return str(uuid.uuid5(uuid.NAMESPACE_DNS,'mc_hp.decor.'+key+'.'+str(a)))
colors=dict(ink='201a2b',black='100f1e',iron='4b475c',edge='78748b',coal='352634',dark='44212a',walnut='70372a',cedar='985339',oak='bb7542',bark='572d23',brass='b47832',gold='e5a641',shine='ffe394',bronze='885126',red='b8323a',scarlet='ed6047',wine='671f35',plum='532c61',violet='9656c0',lilac='cc8aef',purple='7b4594',navy='172e4f',blue='35679a',sky='72c3e8',pale='c6f4ff',ocean='185467',teal='217d7b',aqua='3cd2bc',mint='b8ffdb',green='33602f',leaf='6d9c38',lime='b9cd53',spruce='214134',earth='45201e',clay='aa4b31',pot='d06a3e',peach='f79861',sun='ffcd68',white='fff9df',bone='f3d99a',page='e8bd78',tan='c28e55',brown='855232',deep='302750',water='447fe2',azur='7fafff',light='fffffa',glass='8ed4dd',mist='bccffa',ice='81cce3',jade='269d6c',fern='488154',ivory='eee2bd',smoke='aaa3ad',wax='ffe8a8',flame='ff8c23',bright='fff689',berry='ed7966',rose='e38ca2',pink='ffd6d9')
assert len(colors)<=64
special=dict(glass=37,mist=58,ice=105)
def png():
 def chunk(t,data):return struct.pack('>I',len(data))+t+data+struct.pack('>I',zlib.crc32(t+data))
 r=random.Random(88);buf=bytearray()
 for y in range(128):
  buf.append(0)
  for x in range(128):
   i=y//16*8+x//16; name=list(colors)[i] if i<len(colors) else 'black'
   dx=x%16;dy=y%16
   a=r.randrange(-5,6)
   if name in ('bark','dark','cedar','oak','walnut'):a+=round(8*cos(dy*2.3+dx*.25))
   if name in ('bronze','brass','gold','shine','iron','edge'):a+=round(10*sin((dx+dy)*.7))
   if name in ('page','tan','bone','ivory'):a+=3*(dy%2)
   for c in bytes.fromhex(colors[name]):buf.append(max(0,min(255,c+a)))
   buf.append(special.get(name,255))
 return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',128,128,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(bytes(buf),9))+chunk(b'IEND',b'')
atlas=png()
allmodels=[]
def start(k,title,cat,desc,attachment='floor',light=0):
 global key,info,parts,batch
 key=k;info=dict(id=k,title=title,cat=cat,desc=desc,attachment=attachment,light=light)
 parts=[];batch='frame'
def group(s):
 global batch
 batch=s
def cube(mat,x,y,z,w,h,d):
 assert mat in colors and min(w,h,d)>0,(mat,key)
 parts.append([mat,*[round(q,3) for q in (x,y,z,w,h,d)],batch])
def mid(mat,x,y,z,w,h,d=None):
 d=w if d is None else d
 cube(mat,x-w/2,y,z-d/2,w,h,d)
def roundbox(mat,x,y,z,w,h,d=None,cut=1):
 d=w if d is None else d
 if 2*cut>=min(w,d):mid(mat,x,y,z,w,h,d);return
 mid(mat,x,y,z,w,h,d-2*cut)
 for s in (-1,1):mid(mat,x,y,z+s*(d-cut)/2,w-cut*2,h,cut)
def pix(mat,x,y,z,rows,scale=1,depth=1):
 for a,row in enumerate(rows):
  for i,c in enumerate(row):
   if c!='.':cube(mat[int(c)],x+i*scale,y+(len(rows)-1-a)*scale,z,scale,scale,depth)
def base(x,z,w,d):
 roundbox('dark',x,0,z,w,1.5,d,2)
 roundbox('brass',x,1.5,z,w-.6,.6,d-.6,2)
 roundbox('walnut',x,2.1,z,w-2,.9,d-2,2)
def finish():
 boxes=[];els=[];groups={};faces=['east','west','up','down','south','north']
 for i,(m,x,y,z,w,h,d,g) in enumerate(parts):
  assert min(x,y,z)>=-.001 and max(x+w,y+h,z+d)<=32.01,(key,m,x,y,z,w,h,d)
  j=list(colors).index(m);u=j%8*16+1;v=j//8*16+1
  a=[x/2,y/2,(32-z-d)/2];b=[(x+w)/2,(y+h)/2,16-z/2]
  a,b=([round(t,4) for t in p] for p in (a,b))
  center=[(s+t)/2 for s,t in zip(a,b)]
  bb={'from':[a[0]-8,a[1],a[2]-8],'to':[b[0]-8,b[1],b[2]-8],'type':'cube','name':m,'uuid':uid(i),'origin':[center[0]-8,center[1],center[2]-8],'rotation':[0]*3,'box_uv':False,'faces':{}}
  block={'from':a,'to':b,'faces':{}}
  for f,(p,q) in zip(faces,[(d,h),(d,h),(w,d),(w,d),(w,h),(w,h)]):
   uv=[u,v,u+min(14,max(1,round(p))),v+min(14,max(1,round(q)))]
   bb['faces'][f]={'uv':uv,'texture':0}
   block['faces'][f]={'uv':[c/8 for c in uv],'texture':'#all'}
  if g=='open_book':
   block['rotation']={'origin':[8,4.5,12],'axis':'x','angle':-22.5}
   bb.update(origin=[0,4.5,4],rotation=[-22.5,0,0])
  boxes.append(block);els.append(bb);groups.setdefault(g,[]).append(uid(i))
 folder=out/info['cat']/key;folder.mkdir(exist_ok=True,parents=True)
 transparent=any(row[0] in special for row in parts)
 model=dict(parent='minecraft:block/block',textures={'all':'mc_hp:block/decor/'+key,'particle':'#all'},elements=boxes)
 if transparent:model['render_type']='minecraft:translucent'
 write(folder/(key+'.json'),model)
 tex=dict(name=key+'.png',id='0',uuid=uid('atlas'),internal=True,width=128,height=128,uv_width=128,uv_height=128,source='data:image/png;base64,'+encode(atlas))
 tree=[dict(name=g,uuid=uid(g),children=ids,origin=[0,8,0]) for g,ids in groups.items()]
 bb=dict(meta=dict(format_version='4.10',model_format='free',box_uv=False),name=key,resolution=dict(width=128,height=128),elements=els,outliner=tree,textures=[tex],animations=[])
 write(folder/(key+'.bbmodel'),bb);(folder/(key+'.png')).write_bytes(atlas)
 info['height']=max(row[2]+row[5] for row in parts)/2
 info['size']=len(parts);allmodels.append(dict(**info,parts=parts))

start('quill_letters','羽毛笔与蜡封信','study','靛蓝墨水瓶搭配白羽笔，羊皮纸上压着一枚朱红蜡印。')
group('ink_bottle')
for y,w,h,c in [(0,10,1,'dark'),(1,11,6,'navy'),(7,9,1,'blue'),(8,6,2,'ink'),(10,7,1,'gold'),(11,6,1,'navy')]:roundbox(c,10,y,19,w,h,cut=1.5)
mid('black',10,12,19,4,.1)
cube('blue',6,2,13.4,1,4,.3);cube('pale',7,5,13.3,1,1,.4)
cube('brass',9,3,13.3,3,3,.4);cube('shine',10,4,13.2,1,1,.4)
group('quill')
for i in range(19):
 x=9+i*.79;y=12+i
 if i>3:
  l=[2,3,4,6,6,3,6,5,5,4,2,4,3,2,1][i-4]
  q=[1,2,3,3,2,5,5,4,1,4,3,3,2,1,0][i-4]
  cube('ivory' if i<11 else 'white',x-l,y,18.7,l,1,1)
  if q:cube('bone' if i<10 else 'ivory',x+.85,y,18.8,q,1,.8)
 cube('tan' if i<5 else 'page',x,y,18.4,1.1,1,1.25)
group('post')
for j in range(3):
 x=12+j*1.4;z=5+j%2*2;y=j*1.3
 cube('tan',x,y,z,15,.45,10);cube('bone' if j%2==0 else 'page',x,y+.45,z,15,.85,10)
for i in range(6):
 for x in (15+i,28-i):cube('tan',x,3.9,14-i*.65,1,.12,.8)
roundbox('red',22,4.06,10.4,4,1,4,1);mid('scarlet',22,5.06,10.4,2,.15)
finish()
start('spellbook_stand','咒语书架','study','深红书封、黄铜包角，展开的两页之间垂下一条缎带。')
base(16,16,24,14)
for x in (8,24):
 mid('bark',x,3,17,3,11);mid('gold',x,4,17,3.4,.8);mid('cedar',x,6,17,3.4,6)
cube('dark',2,7,7,28,2,4);cube('brass',3,8,6.5,26,.55,.7)
group('open_book')
for x in (2,16):
 cube('wine',x,9,8,14,17,1.6)
 cube('red',x+.3,9.4,7.5,13.5,16.2,.6)
 cube('page',x+.86,9.9,6.2,12.35,15.2,1.36)
 cube('ivory',x+1.2,10.15,5.8,11.75,14.7,.42)
 for yy in (9.1,24.6):cube('gold',x if x==2 else x+12,yy,7.28,2,1.3,.82)
 for yy in (11.15,23.35):cube('tan',x+2,yy,5.65,10,.28,.18)
cube('bark',15.2,9,6.6,1.6,17,3)
cube('red',15.45,6,5.34,1.1,19.8,1.42)
cube('gold',15.35,5.5,5.25,1.3,.7,1.4)
pix(['red','gold'],4.2,19.4,5.52,['11111','00..0','0.1.0','0...0','00000'],.61,.32)
for i in range(9):
 x=8.1 if i<3 else 4.3
 y=22-i*1.16;w=13.75-x-i%3*.62
 cube('brown',x,y,5.55,w*.53,.45,.35);cube('brown',x+w*.61,y,5.55,w*.39,.45,.35)
pix(['teal','gold','red'],19.45,15,5.45,['....1....','...101...','..10.01..','.10...01.','100020001','.10...01.','..10.01..','...101...','....1....'],.8,.5)
for y in (13.5,12.4):cube('brown',19,y,5.45,8,.4,.37)
finish()
start('brass_telescope','黄铜望远镜','study','分节镜筒配深木三脚架，物镜镀着一层蓝绿色。')
for dx,dz in [(-9,-6),(9,-6),(0,10)]:
 for t in range(8):
  mid('brass' if t in (0,6) else 'walnut' if t%2 else 'cedar',16+dx*(1-t/8),t*2,16+dz*(1-t/8),3 if t==0 else 2.6,2)
for y,w,c in [(16,8,'dark'),(17,7,'brass'),(18,6,'gold'),(19,4,'bronze')]:mid(c,16,y,16,w,1)
group('tube')
for i in range(14):
 w=4+2*(i>=3)+2*(i>=8)+2*(i>=12)
 m='gold' if i in (1,3,8,12) else 'bronze' if i in (0,2,7,13) else 'ocean'
 x=2+i*2;y=15+i*.85;z=19-.4*i
 mid(m,x+1,y-w/2,z,2,w,w)
 if m=='ocean':cube('teal',x,y+.5,z-w/2-.1,2,1,.2)
mid('black',30.5,22.05,13.8,1,8,8);mid('teal',31.25,23.05,13.8,.5,6,6)
cube('aqua',31.5,26.4,11.6,.2,2,1.5);cube('pale',31.5,27.75,13,.2,1,1.5)
cube('brass',13,17,10,6,5,2);cube('shine',15,18,9.5,2,2,1)
finish()
start('divination_orb','占卜水晶球','study','星点藏在蓝紫色的球心，底座用三道黄铜箍固定。',light=6)
for y,w,h,c in [(0,20,2,'dark'),(2,22,1,'brass'),(3,18,1,'gold'),(4,14,2,'navy'),(6,18,1,'bronze'),(7,20,1,'shine')]:roundbox(c,16,y,16,w,h,cut=4)
for x,z in [(8,10),(24,10),(8,22),(24,22)]:
 mid('brass',x,7,z,3,4);mid('gold',x,11,z,2,2)
group('globe')
for j,w in enumerate([10,15,18,20,21,21,20,18,15,10]):
 roundbox('mist',16,8+j*2,16,w,2,cut=round(w*.24))
group('nebula')
for j,w in enumerate([8,12,14,16,16,14,12,8]):
 roundbox(['deep','purple','violet','lilac','azur','water','blue','deep'][j],16,10+j*2,16,w,2,cut=round(w*.22))
for x,y,z in [(12,19,7.3),(20,15,7.7),(17,23,9)]:
 cube('white',x-1.2,y,z,3.2,.72,.7);cube('white',x,y-1.3,z,.8,3.3,.7)
group('reflections')
for a,b,c in [(10,21,6),(11,23,7),(13,24,8),(22,13,7),(23,15,6)]:
 cube('pale',a,b,c,2,1.7,.6)
finish()

start('brass_scales','黄铜天平','herbology','双盘细链，中间的红色刻针指向平衡位置。')
base(16,16,16,10)
for y,w,h,c in [(3,7,2,'bronze'),(5,6,1,'shine'),(6,3,15,'brass'),(21,5,2,'gold'),(23,3,5,'bronze'),(28,2,2,'shine')]:
 mid(c,16,y,16,w,h)
cube('gold',15,6,14.3,.75,15,.4)
cube('scarlet',15.6,25.22,13.7,.8,3,.9)
cube('brass',5,23,15,22,1.5,2);cube('shine',5,24.4,14.9,22,.4,2)
mid('gold',16,22,14,4,4,1.5);mid('red',16,23,13,2,2,1)
for x in (6,26):
 group('pan_'+str(x))
 mid('bronze',x,22,16,2.6,4);mid('gold',x,25,16,2,1)
 for dx,dz in [(-4,-2),(4,-2),(0,4)]:
  for i in range(6):mid('shine' if i%2 else 'brass',x+dx*(1-i/6),10+i*2,16+dz*(1-i/6),.84,2.1)
 for y,w,c in [(7,6,'bronze'),(8,9,'brass'),(9,11,'gold')]:roundbox(c,x,y,16,w,1,cut=2)
 roundbox('bronze',x,10,16,9,.12,cut=2)
finish()
start('phial_case','水晶药瓶匣','herbology','胡桃木匣里放着三支不同高度的塞口瓶，瓶颈用金属环收口。')
base(16,16,30,13)
for x in (2,30):
 mid('dark',x,3,16,2.6,12,10);mid('oak',x,15,16,2.9,1,10)
 mid('gold',x,10,10.8,1,1,.8)
for j,(c,a,b) in enumerate([('red','scarlet','peach'),('teal','aqua','mint'),('purple','violet','pink')]):
 group('flask'+str(j))
 x=7+9*j;t=[18,23,20][j]
 for y,w,h,m in [(3,6,1,c),(4,7,8,c),(12,7,t-14,a),(t-2,6,2,'ice'),(t,4,2,'glass'),(t+2,5,1,'gold'),(t+3,3,2,'brown'),(t+5,4,1,'tan')]:
  roundbox(m,x,y,16,w,h,cut=1)
 mid(b,x-1.8,6,12.38,.85,t-9,.42);mid('white',x-.75,t-4,12.38,.9,1,.42)
 mid('ivory',x,10,12.28,3,3,.4);mid(c,x,11,11.98,1,1,.3)
for z in [9.7,21]:cube('walnut',1,6,z,30,2,1.5);cube('brass',1,8,z-.05,30,.4,1.6)
finish()
start('potted_mandrake','曼德拉草盆栽','herbology','陶盆边探出一颗皱巴巴的小脑袋。陈设版不会生长或尖叫。')
for y,w,h,c in [(0,13,1,'brown'),(1,15,4,'clay'),(5,17,5,'pot'),(10,20,2,'clay'),(12,20,1,'peach'),(13,17,1,'earth')]:
 roundbox(c,16,y,16,w,h,cut=3)
for x,z in [(10,12),(20,21),(12,20),(22,15)]:mid('brown',x,14,z,2,1)
group('root')
roundbox('tan',16,14,16,12,6,10,2);roundbox('page',16,20,16,9,1,8,2)
for x in (12,19):
 cube('dark',x,16.7,10.8,1.6,1.2,.4);cube('brown',x,18.5,10.8,2,.65,.4)
for x in (9,22):mid('tan',x,13.3,10,2.5,2.8,4);mid('page',x,13,7,2.5,2,2)
cube('dark',15,15,10.5,2,1,.7);cube('brown',14.5,16,10.4,3,.5,.7)
group('sprouts')
for j,(dx,dz,dy) in enumerate([(-1,0,1),(1,0,.82),(-.6,.7,1),(.8,.8,.75),(0,-.4,1.25)]):
 for i in range(6):
  y=20+[0,2,4,6,7,6][i]*dy;x=16+dx*(i*2.25+1);z=16+dz*(i*2.25+1)
  mid(['spruce','green','leaf','leaf','lime','leaf'][i],x,y,z,3.2,2.8,[2,3,5,6,5,3][i])
  if i in [2,3,4]:mid('lime',x,y+2.8,z,2.5,.2,1)
finish()
start('herb_rail','草药晾架','herbology','木梁下用麻绳倒挂三束草药，适合放在研钵上方。','wall')
cube('bark',1,25,26,30,4,6);cube('cedar',1,28,25.8,30,1,1)
for x in (3,29):mid('bronze',x,23,27,3,8,5);mid('gold',x,26,24,1.5,1.5,1.4)
for j,x in enumerate([7,16,25]):
 group('bundle_'+str(j));t=[0,-3,1][j]
 mid('gold',x,24,24,1,4,5);mid('tan',x,20+t,22,1,5-t)
 mid('brown',x,12+t,21,2,10,2)
 for sign in [-1,1]:
  for k0 in range(4):
   y=17+t-k0*3
   mid('fern' if (k0+j)%2 else 'green',x+sign*1.6,y,21,3,2.5,3)
   mid('leaf' if j!=1 else 'spruce',x+sign*2.7,y-2,20,2.2,2.8,3)
 for i in range(3):
  y=5+t+(i%2)*2
  mid(['violet','berry','sun'][j],x-2.3+i*2.3,y,19,2.2,3+i%2,3)
  mid(['lilac','scarlet','peach'][j],x-2.3+i*2.3,y-1,18.7,1.9,1.8)
 mid('bone',x,19+t,21,4,1.6,4)
finish()

start('winged_key','飞钥匙玻璃罩','lounge','一把长着银蓝色翅膀的金钥匙，悬在黄铜边玻璃罩里。')
base(16,16,28,19)
roundbox('navy',16,3,16,24,1,15,3)
group('key')
pix(['bronze','gold','shine'],12.5,7,15,['..222..','.21.11.','21...10','21...10','.11.10.','..111..','..222..','...1...','..111..','...1...','...1...','...111.','...1.1.','...11..','...1...'],1,1.8)
for side in (-1,1):
 group('wing_l' if side<0 else 'wing_r')
 for i in range(8):
  x=16+side*(3+i);h=2+min(3,i//2)
  mid('pale',x,18+i*.8,15.9,1.1,1.4,1.4)
  mid('sky' if i<3 else 'ivory',x,18+i*.8-h,16,1.1,h,1)
  if i<6 and i%2==0:mid('sky',x,17+i*.8-h,16,1,1,1)
group('case')
for y,w,d,h in [(4,25,16,19),(23,23,14,2),(25,19,12,2),(27,13,8,1)]:
 roundbox('glass',16,y,16,w,h,d,3)
for x in (5,27):mid('ice',x,6,10.5,.55,15,.55)
mid('pale',7,18,7.9,.7,4,.5);mid('pale',8,22,8,.9,1,.5)
mid('bronze',16,28,16,7,1,5);mid('gold',16,29,16,4,2,3)
finish()
start('floating_candles','礼堂浮烛','lounge','三支高低错落的蜡烛，烛身和火苗各自轻轻浮动。','ceiling',13)
for i,(x,y,z,h) in enumerate([(6,6,12,12),(15,12,19,14),(24,2,13,10)]):
 group('wax'+str(i))
 mid('bone',x,y,z,4,1)
 mid('wax',x,y+1,z,4,h-1)
 mid('white',x,y+h-1,z,4.3,1.2)
 for a in (-1,1):mid('white',x+a,y+h-3+a,z-2,1,3-a,1)
 mid('dark',x,y+h,z,.7,1.6)
 group('fire'+str(i))
 mid('flame',x,y+h+1,z,2.6,2)
 mid('sun',x,y+h+3,z,1.5,1.5)
 mid('bright',x,y+h+1,z-1.3,1.45,1.8,.55)
finish()
start('tea_service','占卜茶具','lounge','一把描金茶壶和两只白瓷杯，杯底留下了占卜用的茶叶。')
base(16,16,31,24)
for w,y,h,m in [(9,3,1,'brass'),(12,4,2,'ivory'),(14,6,6,'white'),(14,12,1,'teal'),(12,13,2,'ivory'),(10,15,1,'gold'),(11,16,1,'teal'),(8,17,1,'ocean'),(4,18,1,'gold'),(2,19,2,'bronze')]:roundbox(m,16,y,20,w,h,cut=2)
for i in range(4):mid('ivory' if i!=3 else 'gold',8-i*1.7,7+i*2,20,4 if i<2 else 3,3,4)
mid('brown',3,16,20,2,.2,2)
for x,y,w,h in [(24,7,4,2),(26,8,3,2),(28,10,2,5),(26,14,3,2),(23,15,5,2)]:mid('teal',x,y,20,w,h,2.5)
pix(['gold','jade'],13.5,7.4,12.8,['..0..','.010.','01110','.010.','..0..'],1,.4)
for x in (9,23):
 group('cup'+str(x))
 for y,w,h,c in [(3,11,1,'teal'),(4,9,.4,'bone'),(4.4,5,1.5,'ivory'),(5.9,7,3,'white'),(8.9,7,.6,'gold'),(9.5,5,.15,'brown')]:roundbox(c,x,y,9,w,h,cut=1)
 for a in range(3):mid('dark',x+a-1,9.65,8+a%2,.8,.1)
 for y in [6,8]:mid('bone',x+4.3,y,9,2,1,1.4)
 mid('teal',x+5,7,9,1,1,1.4)
finish()
start('wizard_chess','巫师棋局','lounge','一盘进行中的巫师棋，深浅两色棋子分别点缀银边和金边。')
base(16,16,32,32)
for a in range(8):
 for b in range(8):cube('ivory' if (a+b)%2 else 'ocean',2+a*3.5,3,2+b*3.5,3.5,.55,3.5)
for j,(a,b,k) in enumerate([(0,0,1),(5,0,3),(2,1,2),(6,1,0),(1,2,0),(3,3,0),(7,3,1),(4,2,0),(0,6,1),(3,7,3),(6,6,2),(2,4,0),(3,5,0),(7,7,1),(7,5,0),(5,4,0)]):
 group('piece_'+str(j))
 x=3.75+3.5*a;z=3.75+3.5*b
 c='navy' if j<8 else 'white';m='edge' if j<8 else 'gold';h=[1.6,3,3.4,5.7][k]
 mid(c,x,3.55,z,2.9,1);mid(m,x,4.55,z,2.4,.5);mid(c,x,5.05,z,1.5,h)
 y=5.05+h
 mid(c,x,y,z,2.35,1.6)
 if k==1:
  for i in (-1,1):mid(c,x+i*.9,y+1.6,z,.75,1,2.4)
 if k==2:mid(c,x+.4,y+1.5,z,1.7,1.5);mid(m,x-.75,y+1.6,z,1,1.1)
 if k==3:mid(m,x,y+1.6,z,.8,2.6);mid(m,x,y+2.8,z,2.5,.6,1)
finish()
write(out/'index.json',[{k:v for k,v in row.items() if k!='parts'} for row in allmodels])
print('Built',len(allmodels),'models',sum(m['size'] for m in allmodels),'elements')
if (work/'gallery.html').exists():
 lib=root/'work/node_modules/three'
 page=read(work/'gallery.html').replace('/*ENGINE*/',read(lib/'build/three.min.js')).replace('/*DATA*/',json.dumps([allmodels,encode(atlas),list(colors)],ensure_ascii=False,separators=(',',':')))
 (view/'preview.html').write_text(page+'<!--'+read(lib/'LICENSE')+'-->','utf8')
