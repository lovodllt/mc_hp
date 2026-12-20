import json,uuid,base64,random,io,math
from PIL import Image
from pathlib import Path
out=Path('outputs')
uid=lambda:str(uuid.uuid4())
models=[]
def start():
 global atlas,X,Y,H,parts,groups
 atlas=Image.new('RGBA',(512,512));X=Y=H=0;parts=[];groups={}
 random.seed(81)
def box(g,x,y,z,a,b,c,col,r=0,wood=False):
 global X,Y,H
 faces={}
 for d,w,h in zip('ewudsn',[c,c,a,a,a,a],[b,b,c,c,b,b]):
  w,h=[max(1,round(t*(4 if wood else 2))) for t in [w,h]]
  if X+w>512:X=0;Y+=H;H=0
  H=max(H,h)
  for j in range(h):
   k=random.choice([-16,-8,0,0,9]) if wood else 0
   for i in range(w):
    if wood and random.random()<.12:k=random.randint(-19,14)
    v=k+random.choice([-9,-4,0,0,0,4,10])+(13 if j==0 and h>2 else 0)-(13 if j==h-1 and h>2 else 0)
    atlas.putpixel((X+i,Y+j),tuple(max(0,min(255,int(col[n:n+2],16)+v)) for n in (0,2,4)))
  faces[dict(e='east',w='west',u='up',d='down',s='south',n='north')[d]]=dict(uv=[X,Y,X+w,Y+h],texture=0)
  X+=w
 p=[x,y,z];s=[a,b,c];u=uid()
 parts.append(dict(name=g+str(len(parts)),uuid=u,type='cube',origin=p,rotation=[0,0,r],faces=faces,box_uv=False,**{'from':[i-j/2 for i,j in zip(p,s)],'to':[i+j/2 for i,j in zip(p,s)]}))
 groups.setdefault(g,dict(name=g,uuid=uid(),origin=p,children=[]))['children'].append(u)
def save(name):
 buf=io.BytesIO();atlas.save(buf,'PNG');src='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode()
 m=dict(meta=dict(format_version='4.10',model_format='free',box_uv=False),name=name,resolution=dict(width=512,height=512),elements=parts,outliner=list(groups.values()),textures=[dict(name=name+'.png',id='0',uuid=uid(),source=src,internal=True,width=512,height=512,uv_width=512,uv_height=512)])
 (out/(name+'.bbmodel')).write_text(json.dumps(m))
 models.append([parts,src])
gold='d69342';light='ffda7d';dark='503128';mint='65ffdd'
for name,col,angle in zip(['oak','spruce','birch','jungle','acacia','dark_oak','mangrove','cherry','bamboo','crimson','warped','pale_oak'],'b5824b 845335 e3cb91 b47754 cc6334 503020 913b35 e6aaa5 c6b34d 833953 287976 d7cdbb'.split(),[0,4,2,-4,7,-2,5,3,0,-6,6,1]):
 start()
 shade=lambda f:''.join('%02x'%int(int(col[n:n+2],16)*f) for n in (0,2,4))
 def wand(g,x,y,l,t,color,r=0):box(g,x,y,0,l,t,t,color,r,g=='wood')
 wand('wood',-7,2,5.6,1.55,shade(.78))
 wand('wood',-9.7,2,.7,1.85,col)
 wand('wood',-4.4,2,1,1.8,col)
 for x in [-9.22,-3.96]:wand('brass',x,2,.35,1.92,gold)
 wand('wood',-1.85,2,4.2,1.21,col)
 x=.15;y=2
 for t,l,r in [(1,4.9,angle),(.72,3.35,angle*.45),(.46,1.85,angle*.45)]:
  dx=l*math.cos(math.radians(r));dy=l*math.sin(math.radians(r))
  wand('wood',x+dx/2,y+dy/2,l+.1,t,col,r);x+=dx;y+=dy
 for a,b in [(-3.4,.59),(-2.7,.43),(-2.15,.23)]:
  for s in [-1,1]:box('core',a,2,s*.61,b,.21,.04,mint)
 save(name)
start()
fur='286269';deep='183743';cream='ffdda2';red='ce6736'
box('body',0,5,0,7,8,6,fur)
box('belly',0,5,3,5,6,1,cream)
for i,(y,z,w,h,color) in enumerate([(3,-4,4,4,deep),(4,-6,5,5,fur),(6,-8,6,5,fur),(9,-9,6,2,red),(11.5,-9,6,3,fur),(14,-8,5,2,cream),(15.5,-7,4,1,cream)]):
 box('tail',i*.93,y,z,w,h,4,color)
box('head',0,10,1.6,9,6,7,fur)
box('chin',0,8,4.7,7,2,1.4,cream)
box('nose',0,8.8,5.65,2.6,1.6,1.2,cream)
box('nose',0,9.34,6.32,1.35,.75,.5,'35212a')
for s in [-1,1]:
 g='ear'+str(s)
 box(g,s*3.3,13.6,1.3,2.7,3.6,2,deep,-s*14)
 box(g,s*3.3,13.65,2.35,1.55,2,.2,red,-s*14)
 box(g,s*3.95,15.68,1.3,1.3,1.35,1.3,gold,-s*14)
 box('head',s*3.8,8.65,4,2.4,1.65,2.6,cream,s*12)
 box('head',s*2.6,10,5.16,2.7,2.5,.35,deep)
 box('head',s*2.4,10,5.42,1.42,1.75,.3,'15131d')
 box('head',s*2.4-.23,10.45,5.6,.47,.48,.1,'fffbe8')
 box('head',s*2.45,11.8,5.2,1.8,.48,.35,gold,s*12)
 box('foot'+str(s),s*2.35,.85,1.4,2.7,1.7,5,deep)
 box('arm'+str(s),s*2.96,5.6,3.15,2,2.6,3.1,fur,s*20)
 box('arm'+str(s),s*1.93,5,4.55,1.7,1.8,1.7,deep,s*20)
box('treasure',0,5.45,4.65,2.7,2.7,.85,gold,45)
box('treasure',0,5.45,5.12,1.85,1.85,.18,light,45)
box('treasure',0,5.45,5.25,.86,.86,.16,'a05424')
save('coinpine')
start()
iron='333044';rim='575067';copper='ac5631'
for s in [-1,1]:
 for t in [-1,1]:box('feet',5*s,1.6,5*t,2.5,3.2,2.5,iron)
box('pot',0,4,0,12,3,12,iron)
box('pot',0,7,0,14,5,14,iron)
box('belt',0,6,0,14.25,1,14.25,copper)
for s in [-1,1]:
 for x in [-5,0,5]:box('belt',x,6,s*7.23,.7,.7,.3,gold)
 for y,w,t,col in [(10,13,2,iron),(11.5,15,1,rim),(12.25,15,.5,gold)]:
  box('rim',0,y,s*(w-1.5)/2,w,t,1.5,col)
  box('rim',s*(w-1.5)/2,y,0,1.5,t,w-3,col)
 for z in [-2,2]:box('handles',s*7.25,9,z,1.5,1.5,1.1,gold)
 box('handles',s*7.55,9,0,.9,1,4,copper)
box('brew',0,10.35,0,10,1.5,10,'159990')
for i in range(18):box('brew',random.randrange(-4,5),11.11,random.randrange(-4,5),random.choice([.5,1,1.5]),.05,.5,random.choice([mint,'22c9ae']))
for x,y,z,w in [(2,12,2,1),(-2,13,-2,1.4),(-1,15,-2,.65)]:box('bubbles',x,y,z,w,w,w,mint)
save('cauldron')
out.joinpath('preview.html').write_text('<!doctype html><meta charset=utf-8><script>'+Path('work/three.js').read_text(encoding='utf8')+'</script><script>const data='+json.dumps(models)+'</script>'+Path('work/ui').read_text(encoding='utf8'),encoding='utf8')

