import json,uuid,base64,random,io,math
from PIL import Image
from pathlib import Path
out=Path('outputs/entities/creatures/niffler')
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
start()
f='222835';d='151a24';l='303846';p='ce896f';h='head'
def tilt(a):parts[-1]['rotation'][0]=a
box('body',0,6,0,8.6,8,7.6,f)
box('body',0,6,0,7.2,7.2,8.6,f)
box('body',0,9,.3,7,5.5,6.6,f)
box('body',0,2.5,0,7,2.5,6,d)
box('pouch',0,4.6,4.12,5.8,3.6,1.05,d)
box('pouch',0,6.25,4.55,5.9,.55,.65,l)
for y,z,w,b,c in [(12.6,2,7.4,5.2,5.8),(12.7,2,6.3,6.1,5),(12.45,2,8,3.4,4.6),(12.65,4.65,6.2,4.1,1.25),(15.78,2,4.4,.62,3.5)]:
 box(h,0,y,z,w,b,c,f)
for i in range(5):box(h,i*.72-1.44,16,2.6,.68,.7+(.35 if i==2 else 0),1.3,l,-12+i*7);tilt(-24)
for s in [-1,1]:
 box(h,s*2.12,12.98,5.29,1.82,2,.48,'493630',s*7)
 box(h,s*2.12,13,5.57,1.49,1.72,.3,'805638')
 box(h,s*2.11,13.1,5.76,1.23,1.43,.19,'100e15')
 box(h,s*2.11-.25,13.49,5.89,.36,.36,.12,'fff6dc')
 box(h,s*2.11+.32,12.76,5.88,.17,.17,.09,'b38d62')
 box(h,s*3.2,11.75,4.38,1.06,1.7,1.6,f,-s*17)
 box(h,s*.76,12.29,7.67,.39,.24,.19,'5b302d',s*13)
 g='foot'+str(s)
 box(g,s*3.5,3.1,-.6,3.1,4.9,5.8,d)
 box(g,s*3.25,.77,2.15,2.5,1.29,3.6,'986354')
 for j in range(3):
  box(g,s*3.25+(j-1)*.74,.48,4,.6,.74,1.55,p)
  box(g,s*3.25+(j-1)*.74,.42,4.86,.36,.38,.6,'eac59a')
 g='paw'+str(s);y=8.25+s*.68
 box(g,s*4,y+.12,2.5,2.5,3.15,3.8,f,s*13)
 box(g,s*3.44,y,4.45,2.38,2.4,2.7,d,s*22)
 box(g,s*2.34,y,5.55,1.65,1.55,1.35,'aa705d',s*15)
 for j in range(3):
  box(g,s*1.86,y+.48-j*.46,6.24,1.16,.35,.49,p,s*(j-1)*10)
  box(g,s*1.25,y+.42-j*.46,6.31,.45,.22,.31,'ffe0af',s*21)
box(h,0,12.28,5.77,2.6,1.74,1.58,'ba7964');tilt(16)
box(h,0,12.05,6.54,3.4,1.12,1.62,'e29c7d');tilt(9)
box(h,0,11.83,7.46,3.02,.69,.74,'e6a085')
box(h,0,11.41,6.9,2.93,.16,1.82,'643333')
box(h,0,11.14,6.68,2.8,.42,1.97,'b86c5d')
for i in range(3):box('tail',0,2.26-i*.32,-4-i*2.25,4-i*.56,2.7-i*.52,3.7,d);tilt(-9)
N=18
for i in range(N):
 u=min(i/11,1);x=-1.73+3.46*u+max(0,i-11)*.19;y=7.57+1.36*u-1.24*math.sin(math.pi*u)-max(0,i-11)*.45
 g='link'+str(i);w=.56 if i%2 else .29
 for s in [-1,1]:
  box(g,x+s*w*.5,y,6,.135,.67,.24,'d89530')
  box(g,x,y+s*.31,6,w+.12,.145,.25,'ffdc79')
box('link17',x,y-.7,6,1.08,1.08,.46,'e7a337',45)
box('link17',x,y-.7,6,.69,.69,.54,'39d4bf',45)
groups[h]['origin']=[0,10.6,1.7];groups['tail']['origin']=[0,2,-3]
save('Niffler')
path=out/'Niffler.bbmodel';m=json.loads(path.read_text());tracks={}
for g,bone in groups.items():
 if g not in [h,'tail'] and not g.startswith(('paw','link')):continue
 keys=[]
 for j in range(49):
  t=j/12;a=t*math.pi/2;v=(1-math.cos(a))/2;L=.24*math.sin(2*a);R=1.07*v+.13*math.sin(2*a)
  if g==h:q=[5*math.sin(2*a)-13*v,23*math.sin(a),-8*math.sin(a)]
  elif g=='tail':q=[0,16*math.sin(2*a),0]
  else:
   i=int(g[4:]) if g.startswith('link') else (11 if g=='paw1' else 0)
   u=min(1,i/11);q=[max(0,i-11)*.075*math.sin(2*a),L*(1-u)+R*u+.21*v*math.sin(math.pi*u),0]
  keys.append(dict(uuid=uid(),time=t,channel='rotation' if g in [h,'tail'] else 'position',interpolation='linear',data_points=[dict(zip('xyz',[str(round(k,5)) for k in q]))]))
 tracks[bone['uuid']]=dict(name=g,type='bone',keyframes=keys)
m['animations']=[dict(uuid=uid(),name='animation.niffler.inspect',length=4,loop='loop',snapping=12,animators=tracks)]
path.write_text(json.dumps(m));atlas.save(out/'Niffler.png')
html=Path('work/view').read_text(encoding='utf-8-sig').replace('LIBRARY',Path('work/three.js').read_text(encoding='utf8')).replace('MODELJSON',json.dumps(m))
(out/'Niffler.html').write_text(html+'<!--'+Path('work/node_modules/three/LICENSE').read_text()+'-->',encoding='utf8')

