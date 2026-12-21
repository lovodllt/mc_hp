# Two-link solve in the sagittal plane. Upper limb follows the shoulder/hip.
def clamp(x):return max(0,min(1,x))
def sm(x):
 x=clamp(x);return x*x*(3-2*x)
def dist(A,B):return hypot(A[0]-B[0],A[1]-B[1])
def angle(A,B):return atan2(B[1]-A[1],A[0]-B[0])
miss=[]
# Each knot is (frame, stride, lift above the contact plane, toe pitch).
# The first five intervals are planted; all hooves share the same stride.
def moon_stride(t):
 f=((t+.5)%1)*24
 knots=[(0,3.75,0,0),(5,-3.75,0,0),(8,-7.81,2.99,25),(10,-8.99,5.7,37),
 (12,-5.25,7.95,40),(14,0,8.8,22),(16,5.3,8.15,1),(18,9.34,4.73,-16),
 (20,8.27,2.96,-14),(22,6.53,1.18,-7),(24,3.75,0,0)]
 j=1
 while knots[j][0]<f:j+=1
 P,A,B,C=knots[j-2] if j>1 else (-1,5.25,0,0),knots[j-1],knots[j],knots[j+1] if j+1<len(knots) else (25,2.25,0,0)
 dt=B[0]-A[0];u=(f-A[0])/dt
 def channel(i):
  d=(B[i]-A[i])/dt;l=(A[i]-P[i])/(A[0]-P[0]);r=(C[i]-B[i])/(C[0]-B[0])
  m=2*d*l/(d+l) if d*l>0 else 0;n=2*d*r/(d+r) if d*r>0 else 0
  if i==1 and A[0]<=5:m=-1.5
  if i==1 and B[0] in [5,24]:n=-1.5
  return A[i]+sm(u)*(B[i]-A[i])+dt*u*(1-u)*((1-u)*m-u*n)
 return [channel(i) for i in [1,2,3]]
def pose(kind,t):
 a=t*tau
 values={}
 def key(b,v,chan='rotation'):values[(b,chan)]=[round(q,5)+0 for q in v]
 bow=sm((t-.06)/.35)*(1-sm((t-.63)/.32)) if kind=='bow' else 0
 step=kind=='walk';fly=kind=='bound'
 drop=.064*sin(a)
 if step:drop=-.31-.19*cos(2*a)
 if fly:drop=1.22+2.24*cos(a-.66)
 key(body,(0,drop,0),'position')
 key(neck,((3*sin(a-.5) if not step else 3*sin(2*a))+54*bow+(6*cos(a-.2) if fly else 0),0,0))
 key(head,(-1.4*sin(a)+7*bow-(4*cos(a-.3) if fly else 0),sin(a)*9 if not(step or fly) else 0,-3.4*sin(a)*bow))
 key(tail,(8*sin(2*a)+(23+16*sin(a) if fly else 0),12*sin(a),0))
 for s,side in [(1,'l'),(-1,'r')]:
  key('ear_'+side,(8*sin(a*s),s*(5*sin(2*a)+27*max(0,sin(a+.53*s))**16),s*5*sin(a)))
 for k,(P,front,s,names) in legs.items():
  U,V,W,H=P
  l,m,n=dist(U,V),dist(V,W),dist(W,H)
  A,B,C=angle(U,V),angle(V,W),angle(W,H)
  run=rise=0;toe=0
  if step:
   ph=(t+(.5 if s<0 else 0)+(0 if front else .24))%1
   dur=.59
   if ph<dur:run=(.5-ph/dur)*5.55
   else:
    v=(ph-dur)/(1-dur);run=(sm(v)-.5)*5.55;rise=2.15*sin(pi*v)**2;toe=20*sin(tau*v)*sin(pi*v)
  if fly:
   stride,lift,toe=moon_stride(t)
   # Compensate the pivot above and behind the sole so pitch cannot reverse the swing.
   run=stride+2.52*sin(radians(toe))+.55*(1-cos(radians(toe)))
   rise=2.25+lift+2.52*(cos(radians(toe))-1)+.55*sin(radians(toe))
  # Keep the sole above the ground even during toe roll
  rise=max(rise,2.52*(cos(radians(toe))-1)+max(2.205*sin(radians(toe)),-1.1*sin(radians(toe))))
  target=(H[0]+rise-drop,H[1]+run)
  u=A+.053*run+(.05*rise if front else -.026*rise)
  if fly:u=A+.061*run+(.024 if front else -.022)*lift
  # Fold the shoulder to meet the ground, without changing limb lengths.
  aim=angle(U,target)
  lo=acos(max(-1,min(1,(l*l+dist(U,target)**2-(m+n-.01)**2)/(2*l*dist(U,target)))))
  u=min(aim+lo,max(aim-lo,u))
  joint=(U[0]-l*cos(u),U[1]+l*sin(u))
  length=dist(joint,target)
  phi=angle(joint,target)
  b=phi+(1 if front else -1)*acos(max(-1,min(1,(m*m+length**2-n*n)/(2*m*length))))
  c=phi-(1 if front else -1)*acos(max(-1,min(1,(n*n+length**2-m*m)/(2*n*length))))
  miss.append(max(0,length-m-n))
  aa,bb,cc=degrees(A-u),degrees(B-b),degrees(C-c)
  for boneid,rotation in zip(names,[aa,bb-aa,cc-bb,toe-cc]):key(boneid,(rotation,0,0))
 return values
clips={};animations=[]
for kind,duration in [('idle',4),('walk',1.5),('bound',1),('bow',3)]:
 samples=[pose(kind,i/(duration*24)) for i in range(int(duration*24)+1)]
 assert samples[0]==samples[-1],kind
 clips[kind]=(duration,samples)
 tracks={}
 for (boneid,ch),first in samples[0].items():
  data=[p[boneid,ch] for p in samples]
  if not any(any(vector) for vector in data):continue
  keyframes=[]
  for j,xyz in enumerate(data):
   keyframes.append(dict(uuid=uid(f'{kind}.{boneid}.{ch}.{j}'),time=round(j/24,7),channel=ch,interpolation='linear',data_points=[dict(zip('xyz',map(str,xyz)))]))
  tracks[uid(boneid)]=dict(name=boneid,type='bone',keyframes=keyframes)
 animations.append(dict(uuid=uid(kind),name='animation.'+name+'.'+kind,length=duration,loop='loop',snapping=24,animators=tracks))
print('max reach miss',max(miss))





