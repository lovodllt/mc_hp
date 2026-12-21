import json,uuid,base64,random,io,math
from PIL import Image
from pathlib import Path
out=Path('outputs/collections/workshop')
out.mkdir(parents=True,exist_ok=True)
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
 target=Path('outputs/items/wands/basic')
 (target/(name+'.bbmodel')).write_text(json.dumps(m))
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
out.joinpath('preview.html').write_text('<!doctype html><meta charset=utf-8><script>'+Path('work/three.js').read_text(encoding='utf8')+'</script><script>const data='+json.dumps(models)+'</script>'+Path('work/ui').read_text(encoding='utf8'),encoding='utf8')


import zipfile
with zipfile.ZipFile(out/'Blockbench.zip','w',zipfile.ZIP_DEFLATED) as z:
 for d in ['items/wands/basic']:
  for f in sorted((Path('outputs')/d).glob('*.bbmodel')):z.write(f,f.relative_to('outputs').as_posix())
