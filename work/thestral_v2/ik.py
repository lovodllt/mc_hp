# Two-link solve in the sagittal plane. Upper limb follows the shoulder/hip.
def clamp(x):return max(0,min(1,x))
def sm(x):
 x=clamp(x);return x*x*(3-2*x)
def dist(A,B):return hypot(A[0]-B[0],A[1]-B[1])
def angle(A,B):return atan2(B[1]-A[1],A[0]-B[0])
miss=[]
def legs_pose(key,step,t,drop,lift,a):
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
  # Keep the sole above the ground even during toe roll
  rise=max(rise,2.52*(cos(radians(toe))-1)+max(2.46*sin(radians(toe)),-1.36*sin(radians(toe))))
  target=(H[0]+rise-drop,H[1]+run)
  u=A+.053*run+(.05*rise if front else -.026*rise)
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
  bent=[-18+3*sin(a),-20,103+6*sin(a+.3*s),11] if front else [16+2*sin(a),24,-9,21+6*sin(a)]
  for boneid,x,y in zip(names,[aa,bb-aa,cc-bb,toe-cc],bent):key(boneid,(x+(y-x)*lift,0,0))
