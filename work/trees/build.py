"""Voxel trees and pixel materials. Run from the project root with Python and Pillow."""
from pathlib import Path
from PIL import Image,ImageDraw
import base64,math,random,json,uuid,io,zipfile
from collections import deque
W=Path('work/trees')
B=Path('outputs/blocks/wood')
T=Path('outputs/biomes/vegetation/trees')
C=Path('outputs/collections/trees')
C.mkdir(parents=True,exist_ok=True)
def dump(o):return json.dumps(o,ensure_ascii=False,separators=(',',':'))
def data(im):
 f=io.BytesIO();im.save(f,'PNG');return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
def color(s):return tuple(bytes.fromhex(s))
def pal(s):return list(map(color,s.split()))
def img():return Image.new('RGBA',(16,16))
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'mc_hp/trees/'+s))
trees=[
 ('willow','柳树','柳木','罗恩的第二根魔杖','垂枝','423531 564339 6b5743 80694f 97805e','98734c b69161 d1b07c e5ca93 f3daac','304c39 426449 5a8552 78a75a 98c565 c1da78'),
 ('holly','冬青','冬青木','哈利的魔杖','红果','483c40 5f5250 78675d 907d6d a89680','b69272 d0b58d e5cca7 f7e2c6 fff1d3','103033 184740 1c614d 2c7957 489c6c 81b978'),
 ('hawthorn','山楂树','山楂木','德拉科的魔杖','白花','392832 4e3336 684238 815541 946750','673938 885044 a96a52 c98765 e9aa7a','394630 4b613a 658049 83a051 aabd69 ced680')]
def materials(id,bark,wood,leaf):
 r=random.Random('wand/'+id);b=pal(bark);w=pal(wood);l=pal(leaf)
 log,cut,plank=img(),img(),img()
 for x in range(16):
  v=r.choice([0,1,2,2,3])
  for y in range(16):
   if r.random()<.18:v=r.randint(0,3)
   log.putpixel((x,y),b[max(0,min(4,v+r.choice([0,0,0,1])))])
   d=max(abs(x-7.5),abs(y-7.5))
   cut.putpixel((x,y),b[r.randint(1,3)] if d>7 else w[[2,1,3,2,1,2,3][int(d)]])
 for x,y in [(2,3),(10,12),(6,9),(14,1)]:
  for i in range(3):log.putpixel(((x+i//2)%16,(y+i)%16),b[0 if i<2 else 1])
  log.putpixel((x-1,y),b[4])
 for y in range(16):
  tone=2
  for x in range(16):
   if r.random()<.33:tone=r.choice([1,2,2,3])
   plank.putpixel((x,y),w[0 if y%4==3 or x==(y//4*7+4)%16 else min(4,tone+(y%4==0))])
 leaves=img()
 for i in range(74):
  x=r.randrange(16);y=r.randrange(16);v=r.choice([0,1,1,2,2,3])
  pattern=[(0,0,1),(0,1,0),(0,2,0),(-1,2,1),(-1,3,0)] if id=='willow' else [(0,0,1),(1,0,2),(-1,1,0),(0,1,1),(1,1,0),(0,2,0)]
  for a,c,h in pattern:leaves.putpixel(((x+a)%16,(y+c)%16),l[v+h])
 special=leaves.copy()
 if id=='willow':
  special=img()
  for x in [0,3,7,9,13]:
   shift=0
   for y in range(16):
    if y in (4,8,11):shift+=r.choice([-1,0,1])
    special.putpixel(((x+shift)%16,y),l[r.choice([1,2,3])])
    if y%3!=1:special.putpixel(((x+shift+(-1 if y%2 else 1))%16,y),l[r.choice([3,4,5])])
 else:
  g=ImageDraw.Draw(special)
  if id=='holly':
   for x,y in [(2,3),(5,4),(3,6),(11,11),(13,9)]:
    g.rectangle((x,y,x+1,y+2),'#811e35');g.rectangle((x,y,x+1,y+1),'#ec3e33');g.point((x,y),'#ffaf68')
  else:
   for x,y in [(3,3),(7,5),(3,8),(12,11),(10,2),(9,13)]:
    g.rectangle((x-1,y,x+1,y+1),'#efcabe')
    g.line((x-1,y,x+1,y),'#fff6e6');g.line((x,y-1,x,y+1),'#fffdf1');g.point((x,y),'#eeab48')
 sap=img();g=ImageDraw.Draw(sap)
 g.line((7,15,7,5),b[1],2);g.line((7,14,7,7),b[4])
 for x,y in [(3,9),(11,7),(6,5),(8,2),(12,11)]:
  g.line((7,min(13,y+3),x,y),b[2])
  g.rectangle((x-2,y-1,x+1,y+1),l[2]);g.rectangle((x-1,y-2,x+2,y),l[3]);g.line((x-1,y-2,x+1,y-2),l[5])
  if id!='willow':g.point((x,y+1),'#fe523e' if id=='holly' else '#fff0e3')
  else:g.line((x-2,y,x-2,y+3),l[4])
 return dict(log=log,log_top=cut,planks=plank,leaves=leaves,**{dict(willow='fronds',holly='berry_leaves',hawthorn='blossom_leaves')[id]:special},sapling=sap)
def adjacent(p):
 for i in range(3):
  for s in [-1,1]:
   a=list(p);a[i]+=s;yield tuple(a)
def reach(start,allowed):
 seen=set(start);q=deque(seen)
 while q:
  for p in adjacent(q.popleft()):
   if p in allowed and p not in seen:seen.add(p);q.append(p)
 return seen
def make(id,n):
 r=random.Random(13239+19*n+len(id));m={}
 def path(*points):
  a=list(points[0]);m[tuple(a)]=0
  for dest in points[1:]:
   while tuple(a)!=dest:
    i=max(range(3),key=lambda j:abs(dest[j]-a[j])+r.random()*.7)
    a[i]+=1 if a[i]<dest[i] else -1;m[tuple(a)]=0
 def crown(x,y,z,rx,ry,rz):
  for i in range(-math.ceil(rx),math.ceil(rx)+1):
   for j in range(-math.ceil(ry),math.ceil(ry)+1):
    for k in range(-math.ceil(rz),math.ceil(rz)+1):
     if (i/rx)**2+(j/ry)**2+(k/rz)**2<r.uniform(.76,1.21):
      m.setdefault((x+i,y+j,z+k),1)
 top=[0,-1,1][n];tilt=[1,-1,1][n]
 if id=='willow':
  path((0,0,0),(0,3,0),(tilt,4,0),(tilt,7+top,0),(0,8+top,0))
  path((0,0,0),(-1,0,0),(-1,1,0),(0,2,0))
  path((0,0,1),(0,1,1),(0,1,0))
  crown(0,8+top,0,3.4,2.05,3.1)
  for j in range(7):
   angle=j*math.tau/7+.2+n*.8;d=3.1+1.6*r.random()+top*.3
   x,z=round(d*math.cos(angle)),round(d*math.sin(angle));y=6+top+(j%3==1)
   path((tilt,4+top,0),(round(x*.62),y-1,round(z*.6)),(x,y,z))
   crown(x,y,z,2.28,1.63,2.22)
  for x,y,z in sorted(m.copy()):
   if x*x+z*z<14 or m[x,y,z]!=1 or (x,y-1,z) in m:continue
   if r.random()>(.17 if z>1 and x>0 else .39):continue
   for k in range(1,min(y,r.randint(2,7))):m[x,y-k,z]=2
 elif id=='holly':
  h=9+top;path((0,0,0),(0,h-1,0))
  for j in range(9):
   a=math.tau*j/4.35+n;d=2 if j<5 else 1
   x,z=round(math.cos(a)*d),round(math.sin(a)*d);y=3+j//2+top
   path((0,y-1,0),(x,y,z));crown(x,y,z,1.92,1.68,1.83)
  crown(0,h-2,0,2.44,2.23,2.37);crown(0,h,0,1.37,1.85,1.31)
 else:
  path((0,0,0),(0,2,0),(-tilt,3,0),(-tilt,5+top,0))
  crown(-tilt,7+top,0,2.78,1.52,2.32)
  for j in range(5):
   a=j*math.tau/5+n*.65;d=r.uniform(2.4,3.58)+top*.4
   x,z=round(math.cos(a)*d),round(math.sin(a)*d);y=5+top+(j%2)
   path((0,2,0),(round(x*.63),y-1,round(z*.68)),(x,y,z))
   crown(x,y,z,2.19,1.38,2.11)
 if id!='willow':
  for p in sorted(m):
   if m[p]==1 and any(a not in m for a in adjacent(p)) and r.random() < (.3 if id=='holly' else .62):m[p]=2
 logs={p for p,t in m.items() if t==0}
 assert reach([(0,0,0)],logs)==logs
 good=reach(logs,m)
 return [[x,y,z,3 if t==0 and (x,y+1,z) not in logs else t] for (x,y,z),t in sorted(m.items()) if (x,y,z) in good]
def savebb(name,rows,tex,folder):
 # One model unit per block for whole-tree inspection. Individual materials are 16x16.
 groups=[];els=[];textures=[];keys=list(tex)
 for i,k in enumerate(keys):
  textures.append(dict(name=k+'.png',id=str(i),uuid=uid(name+k),source=data(tex[k]),internal=True,width=16,height=16,uv_width=16,uv_height=16))
 for t,k in enumerate([0,3,4,0]):
  ids=[]
  for x,y,z,q in rows:
   if q!=t:continue
   u=uid(name+str((x,y,z)));ids.append(u)
   faces={d:dict(uv=[0,0,16,16],texture=1 if t==0 and d in ['up','down'] else k) for d in ['east','west','north','south','up','down']}
   els.append(dict(type='cube',name=keys[k] if t!=3 else 'wood',uuid=u,faces=faces,**{'from':[x-.5,y,z-.5],'to':[x+.5,y+1,z+.5]}))
  groups.append(dict(name=keys[k] if t!=3 else 'wood',uuid=uid(name+'group'+str(k)),origin=[0,0,0],children=ids))
 o=dict(meta=dict(format_version='4.10',model_format='free',box_uv=False),name=name,resolution=dict(width=16,height=16),outliner=groups,elements=els,textures=textures)
 (folder/(name+'.bbmodel')).write_text(dump(o),'utf8')
catalog=[]
for id,cn,wood,owner,tag,*colors in trees:
 tex=materials(id,*colors);keys=list(tex);folder=T/id;wooddir=B/id
 for path in [folder,wooddir]:path.mkdir(exist_ok=True,parents=True)
 for k,im in tex.items():im.save(wooddir/(id+'_'+k+'.png'))
 (wooddir/'materials.json').write_text(dump(dict(size=16,files={k:id+'_'+k+'.png' for k in keys},log={'ends':'log_top','side':'log'},wood={'all':'log'},cutout=keys[3:])),encoding='utf8')
 forms=[]
 for n in range(3):
  rows=make(id,n);name=id+'_'+str(n+1)
  s=[max(p[i] for p in rows)-min(p[i] for p in rows)+1 for i in range(3)]
  form=dict(name=name,size=s,palette=['mc_hp:'+id+'_'+keys[k] for k in [0,3,4]]+["mc_hp:"+id+"_wood"],blocks=rows)
  (folder/(name+'.json')).write_text(dump(form),'utf8')
  savebb(name,rows,tex,folder);forms.append(form);print(name,s,len(rows))
 catalog.append(dict(id=id,cn=cn,wood=wood,owner=owner,tag=tag,forms=forms,images=[data(i) for i in tex.values()]))
view=(W/'viewer.html').read_text('utf8').replace('/*LIB*/',Path('work/three.js').read_text('utf-8-sig')).replace('/*DATA*/',dump(catalog))
(C/'杖木图鉴.html').write_text(view+'<!--'+Path('work/three.LICENSE').read_text('utf8')+'-->','utf8')
