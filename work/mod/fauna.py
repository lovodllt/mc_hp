"""Editable free-model rigs. Local +Z points along the Minecraft mob's gaze."""
def fauna(name,colours):
 from PIL import Image
 from uuid import uuid5,NAMESPACE_URL
 import random
 rng=random.Random(name)
 def uid(s):return str(uuid5(NAMESPACE_URL,'mc_hp:'+name+str(s)))
 atlas=Image.new('RGB',(64,64))
 for i,h in enumerate(colours.split()):
  rgb=bytes.fromhex(h)
  for x in range(16):
   for y in range(16):
    value=rng.choice([-6,-2,0,1,2,7])+(12 if (x+2*(y%2))%5==1 and y%3==1 else 0)
    atlas.putpixel((16*(i%4)+x,16*(i//4)+y),tuple(max(0,min(255,c+value)) for c in rgb))
 buf=io.BytesIO();atlas.save(buf,'PNG')
 cubes=[];groups=[];clips=[]
 def group(key,o):
  g=dict(name=key,origin=o,uuid=uid(key),children=[]);groups.append(g);return g
 def cub(g,center,size,t,rot=(0,0,0)):
  def edge(f):return [a+b*f for a,b in zip(center,size)]
  x=16*(t%4)+rng.randrange(5);y=16*(t//4)+rng.randrange(5)
  faces={k:dict(texture=0,uv=[x,y,x+min(11,max(1,round(size[2 if k in ['east','west'] else 0]))),y+min(11,max(1,round(size[2 if k in ['up','down'] else 1])))]) for k in 'north south east west up down'.split()}
  ref=uid(len(cubes));g['children'].append(ref)
  cubes.append({'name':g['name'],'uuid':ref,'from':edge(-.5),'to':edge(.5),'origin':center,'rotation':rot,'faces':faces})
 def clip(action,secs):
  a=dict(name=action,uuid=uid(action),loop='loop',length=secs,snapping=24,animators={});clips.append(a);return a
 def wave(a,g,ch,fn):
  b=a['animators'].setdefault(g['uuid'],dict(type='bone',name=g['name'],keyframes=[]))
  for i in range(17):
   b['keyframes'].append(dict(time=a['length']*i/16,channel=ch,interpolation='linear',data_points=[dict(zip('xyz',fn(2*pi*i/16)))]))
 if name=='ashwinder':
  # Build each posture along one evenly sampled arc, from the nape to the taper.
  def sample_curve(action,v):
   strike=max(0,sin((v-.75)*1.8))**3 if .75<v<2.49 and action=='strike' else 0
   if action=='walk':
    curve=[[3.6*sin(v-7.8*u),1.65+4.5*max(0,1-u*5)**2,15-32*u] for u in np.linspace(0,1,40)]
   else:
    x=.72*sin(v);y=.44*cos(v)
    curve=[[x,13+y-5*strike,1+9*strike],[x+.4,12.8+y-4.5*strike,-1+8*strike],[1+x*.75,11.1+y-3*strike,-2.7+6*strike],
     [1.55+x*.48,8.3+y-1.8*strike,-2.6+4*strike],[.85,5.4+y*.4,-.35+2*strike],[-.55,3.5,2.55],[-3.6,2.1,4.1]]
    for a in np.linspace(2.35,8.45,24):
     r=5.45+(a-2.35)*.96
     curve.append([r*cos(a),1.65+.08*cos(a),r*.83*sin(a)])
    curve.extend([[-9,1,6],[-11,.76,3.1],[-11.8,.5,.35+.5*sin(v)]])
   p=np.array([curve[0]]+curve+[curve[-1]])
   pts=[]
   for k in range(1,len(p)-2):
    a,b,c,d=p[k-1:k+3]
    for t in np.arange(0,1,.125):
     pts.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
   pts=np.array(pts+[p[-1]])
   L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
   P=np.array([np.interp(np.linspace(0,L[-1],41),L,axis) for axis in pts.T]).T
   angles=[]
   for i,(x,y,z) in enumerate(-np.gradient(P,axis=0)):
    angles.append([degrees(atan2(y,hypot(x,z))),-degrees(atan2(x,z)),0])
   angles[0]=[-6-10*strike+3*sin(v),-6*sin(v),0]
   return P,angles,strike
  poses={}
  for action in ['idle','walk','strike']:
   poses[action]=[sample_curve(action,2*pi*i/32) for i in range(33)]
  rest=poses['idle'][0][0]
  for i in range(1,41):
   x,y,z=rest[i];g=group('scale_'+str(i),[x,y,z])
   r=(2.45+.93*min(i/12,1))*min(1,.18+(40-i)*.076)
   h=r*.81
   def shell(dx,dy,dz,w,b,l,t):cub(g,[x+dx,y+dy,z+dz],[w,b,l],t)
   shell(0,0,0,r,h,2.25,1 if i%4 else 2)
   shell(0,h*.45,0,r*.72,.27*r,2.25,2 if i%3 else 3)
   shell(0,-.445*h,0,r*.76,.22*r,2.15,4)
   if i<36:
    for sign in [-1,1]:
     shell(sign*.452*r,-.18*h,.1,.105*r,.14*r,1.48,3 if i%3 else 1)
     if (i*5+sign)%7 in (0,2,3,4) or i<5:
      shell(sign*.51*r,.08*h,.26,.04*r,.105*r,.67,7 if i%2 else 8)
      shell(sign*.51*r,.19*h,-.24,.04*r,.14*r,.52,8 if i%3 else 7)
      if i%3:shell(sign*.51*r,.28*h,-.52,.04*r,.11*r,.48,7)
      shell(sign*.42*r,.406*h,-.05,.18*r,.035*r,.53,8)
    if i%4!=1:
     shell(.14*r*sin(i),.59*h,.13,.31*r,.04*r,.86,3 if i%4 else 8)
    if i in (3,4,9,12,18,19,22,27,31):
     shell(.25*r,.59*h,-.28,.22*r,.047*r,.51,7 if i%2 else 8)
  origin=rest[0].tolist()
  g=group('head',origin)
  def face(x,y,z,w,h,l,t,rot=(0,0,0)):cub(g,[origin[0]+x,origin[1]+y,origin[2]+z],[w,h,l],t,rot)
  face(0,.25,1,4.45,2.45,4.2,1)
  face(0,1.44,.78,3.2,.62,3.1,2)
  face(0,.05,3.32,3.55,1.52,2.19,2)
  face(0,-.51,4.1,3.25,.38,.88,4)
  face(0,-.88,2.12,3.68,.34,4.65,0)
  for s in (-1,1):
   face(s*2.08,.08,.56,1.16,1.84,2.62,3,(0,s*-13,0))
   face(s*2.13,.32,2.17,.83,1.23,1.78,0,(0,-s*14,0))
   face(s*2.25,.32,2.36,.74,.76,1.51,5,(0,-s*14,0))
   face(s*2.53,.32,2.29,.23,.72,.22,0)
   face(s*2.51,.52,2.64,.17,.25,.32,9)
   face(s*2.24,1.04,1.87,.95,.55,2.57,2,(15,-s*12,0))
   face(s*1.16,.27,4.43,.41,.34,.18,0)
   face(s*2.24,-.43,1.35,.91,.26,1.68,8)
   face(s*1.22,-1.1,3.74,.32,.88,.42,10,(-12,0,0))
  g=group('jaw',origin)
  face(0,-1.28,2.1,3.48,.58,4.32,4)
  face(0,-.98,2.3,3.1,.17,3.7,6)
  g=group('tongue',origin)
  face(0,-.96,4.95,.25,.12,1.53,6)
  for s in (-1,1):face(.26*s,-.97,6.18,.14,.12,1.18,5,(0,s*23,0))
  for action,secs in [('idle',3.5),('walk',1.25),('strike',.75)]:
   a=clip(action,secs)
   for g in groups:
    key=g['name'];i=int(key[6:]) if key.startswith('scale_') else 0
    b=a['animators'].setdefault(g['uuid'],dict(type='bone',name=key,keyframes=[]))
    prev=None
    for step,(P,A,hit) in enumerate(poses[action]):
     R=A[i].copy()
     if prev!=None:R[1]+=360*round((prev-R[1])/360)
     prev=R[1]
     v=step*pi/16
     if key=='jaw':R[0]-=hit*27+max(0,sin(v))**7*2.5
     if key=='tongue':R[0]-=hit*12+2*sin(4*v)
     S=[1,1,1]
     if i:S[2]=max(.58,np.linalg.norm(P[i]-P[i-1])/1.8)
     elif key=='tongue':S[2]=.57+.51*max(0,sin(v))**6*(.8+.2*cos(10*v))
     for ch,V in [('position',P[i]-rest[i]),('rotation',R),('scale',S)]:
      b['keyframes'].append(dict(time=secs*step/32,channel=ch,interpolation='linear',data_points=[dict(zip('xyz',[round(float(q),4) for q in V]))]))
 else:
  a=clip('idle',3);pull=clip('withdraw',1.5)
  g=group('cap',[0,1,0])
  for y,w,d,h,c in [(2,5,5,3,1),(4,7,6,2,2),(5,10,9,1.8,0),(6.6,11,9,2.3,2),(6.6,9,11,2,2),(8.3,9,9,1.7,3),(9.5,7,7,1.2,4),(10.4,4,4,.8,5)]:
   cub(g,[0,y,0],[w,h,d],c)
  for i in range(11):
   phi=2*pi*i/11
   c=cos(phi);s=sin(phi)
   for j in (0,1):
    r=5.4 if j==0 else 3.6
    cub(g,[c*r,7.55+j*2.5+rng.random(),s*r],[.41,2+rng.random()*1.8,.41],6,(s*28,0,-c*28))
   cub(g,[c*4.35,8.95,s*4.35],[1,.8,1],5)
   f=group('feeler_'+str(i),[c*2,2,s*2])
   for j in range(4):
    r=2.55+j*1.28
    cub(f,[c*r,1.9-.43*j,s*r],[1.55-j*.22,1.22-j*.14,1.8],(1,2,3,4)[j],(12,90-360*i/11,0))
   wave(a,f,'rotation',lambda v:[5*sin(v+i),13*sin(v+i),4*cos(v+i)])
   wave(a,f,'position',lambda v:[.27*c*sin(v+i),-.15-.4*cos(v+i),.27*s*sin(v+i)])
   wave(pull,f,'scale',lambda v:[1-.69*sin(v*.5)**2,1,1-.69*sin(v*.5)**2])
  wave(pull,g,'scale',lambda v:[1+.1*sin(v/2)**2,1-.32*sin(v/2)**2,1+.1*sin(v/2)**2])
  wave(a,g,'scale',lambda v:[1-.034*sin(v),1+.046*sin(v),1-.034*sin(v)])
 path=src/'entities'/('hostile' if name=='ashwinder' else 'creatures')/name
 path.mkdir(parents=True,exist_ok=True);atlas.save(path/(name+'.png'))
 tex=dict(name=name+'.png',uuid=uid('atlas'),id='0',width=64,height=64,uv_width=64,uv_height=64,source='data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode())
 dump(path/(name+'.bbmodel'),dict(meta=dict(format_version='4.10',model_format='free',box_uv=False),name=name,resolution=dict(width=64,height=64),textures=[tex],elements=cubes,outliner=groups,animations=clips))
fauna('ashwinder','251e25 50494d 847976 39353f b59b83 ff3619 83142b f97720 c94217 ffe070 ffe5ac')
fauna('horklump','5b223c 982c59 b64168 df6381 f78b99 ffbda6 251c30')
