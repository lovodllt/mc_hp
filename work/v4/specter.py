import cv2 as C,numpy as np
from pathlib import Path
w=Path('work/v4/fog')
C.setNumThreads(3)
N=512
Y,X=np.mgrid[0:N,0:N].astype('f')
def clip(x):return np.clip(x,0,1)
def soft(x):
 a=clip(x);return a*a*(3-2*a)
def blur(x,v):return C.GaussianBlur(x,(0,0),v) if v<7 else C.resize(C.GaussianBlur(C.resize(x,(128,128)),(0,0),v*.25),(N,N),interpolation=C.INTER_CUBIC)
def noise(seed):
 r=np.random.default_rng(seed)
 return sum(C.resize(r.normal(size=(i,i)).astype('f'),(N,N),interpolation=C.INTER_CUBIC)*v for i,v in [(5,.56),(11,.37),(22,.24),(44,.137),(88,.094),(176,.052),(352,.025)])
def sample(a,x,y):
 return C.remap(a,np.float32(x),np.float32(y),C.INTER_LINEAR,borderMode=C.BORDER_REFLECT)
def skull():
 # surface field in skull space; camera looks down z
 n=206
 y,x,z=np.ogrid[-1.36:1.36:n*1j,-1.36:1.36:n*1j,-1.36:1.36:n*1j]
 x=x.astype('f');y=y.astype('f');z=z.astype('f')
 L=x*.964+z*.266;D=-x*.266+z*.964
 B=y*.99-L*.128;A=abs(L*.99+y*.128)
 def egg(a,b,c,l,h,d):
  return (np.sqrt(((A-a)/l)**2+((B-b)/h)**2+((D-c)/d)**2)-1)*min(l,h,d)
 def union(u,v,s=.04):return np.minimum(u,v)-np.maximum(0,s-abs(u-v))**2/(4*s)
 f=egg(0,-.434,-.12,.74,.733,.794)
 for j in [(0,-.14,.064,.641,.478,.62),(.33,-.241,.493,.325,.127,.176),(.487,.114,.424,.17,.142,.209),(0,.25,.42,.393,.20,.264),(0,.025,.623,.102,.30,.106),(.375,.08,.466,.236,.15,.21),(.174,.337,.435,.214,.162,.20)]:
  f=union(f,egg(*j),.076)
 f=-union(-f,egg(.316,-.024,.59,.235,.211,.42),.045)
 f=-union(-f,egg(.041,.218,.62,.067,.136,.245),.02)
 f=-union(-f,egg(0,.126,.66,.047,.119,.112),.022)
 for i in range(5):
  f=union(f,egg(.045+i*.079,.472-i*.009,.588-i*i*.009,.044,.086-i*.004,.056),.006)
 # lower jaw
 for i in range(5):
  f=union(f,egg(.044+i*.078,.76-i*.024,.45-i*i*.009,.042,.074,.058),.01)
 f=union(f,egg(0,.841,.318,.351,.136,.198),.024)
 for i in range(14):
  u=i/13;f=union(f,egg(.22+.30*u,.827-.586*u,.27-.21*u,.12-.045*u,.118,.13),.035)
 hit=(f<0);depth=n-1-hit[:,:,::-1].argmax(axis=2).astype('f')
 depth[~hit.any(axis=2)]=52
 def smooth(a):return C.resize(a,(N,N),interpolation=C.INTER_CUBIC)
 mask=smooth((depth>52).astype('f'))
 d=C.GaussianBlur(smooth(depth),(0,0),3)
 dy,dx=np.gradient(d*2.5)
 light=clip(.42+(.72*dy-.4*dx+.17)/np.sqrt(1+dx*dx+dy*dy))
 rim=clip(abs(blur(d,8)-d)*.087)
 density=clip((d-125)/31)*mask*(light*.54+rim*.78+.23)*clip((d-72)/45)
 return density*(1-.78*soft((Y-343)/60)),mask
def serpent():
 # side view, parametric coiling spine and tapered viper skull
 m=np.zeros((N,N),'f')
 def curve(P,base):
  for j in range(180):
   u=j/179;v=1-u;x,y=(np.array([v**3,3*v*v*u,3*u*u*v,u**3])@P).astype(int)
   C.circle(m,(int(x),int(y)),round(base(u)),1.,-1)
 curve(np.array([[148,166],[422,69],[460,281],[267,302]]),lambda u:17+14*np.sin(u*3.14))
 curve(np.array([[267,302],[126,331],[238,424],[337,414]]),lambda u:17-15*u)
 def p(points,val=1):C.fillPoly(m,[np.array(points,'i')],val)
 p([(228,137),(187,122),(141,129),(103,151),(65,184),(63,198),(99,202),(134,190),(159,181),(192,184),(211,166)])
 p([(189,168),(151,198),(112,232),(84,237),(99,242),(140,234),(187,206),(216,162)])
 p([(84,195),(91,220),(98,195)]);p([(109,194),(112,209),(117,191)])
 p([(105,159),(150,148),(137,166),(121,170)],0)
 C.ellipse(m,(79,185),(7,3),-21,0,360,0.,-1)
 d=C.distanceTransform(m.astype('uint8'),C.DIST_L2,5)
 dy,dx=np.gradient(blur(d,2))
 v=m*(.17+.58*clip(dy*.8+.22)+.82*np.exp(-d*.24))
 return v,m
a,b,c,d,e=[noise(i) for i in range(5)]
edge=clip((246-np.maximum(abs(X-256),abs(Y-256)))/52)
def paint(name,n):
 src,mask=skull() if name=='s' else serpent()
 sm=blur(src,16)
 for i in range(n):
  t=i/(n-1);u=t*182;decay=soft((t-.43)/.56) if name=='s' else .04
  q=sample(a,X-u*.22,Y+u);h=sample(b,X+u*.47,Y+u*.81)
  vx=X+q*26+h*13;vy=Y+h*27+q*12
  z=sample(c,vx+u*.17,vy+u*.92);l=sample(d,vx-u*.25+z*14,vy+u+z*18)
  curl=sample(e,vx+u*.15+l*21,vy+u*.9+z*29)
  den=clip(.56+.38*z+.41*curl+.2*l)
  amp=4.8+decay*74+(1-soft(t/.24))*18
  if name=='v':amp=3.4
  U=X+(q+.34*l+.19*z)*amp;V=Y+(h+.37*z+.24*curl)*amp+decay*44
  m=sample(src,U,V)
  fleck=sample(sm,vx+z*28,vy+h*22+u*.24)
  wisps=clip(1-abs(z+.34*curl+.24*l)*3.7)
  v=(m*(.22+.86*den)+fleck*(.58*den+.56*wisps+.2*clip(l))+blur(m,7)*.21)
  v=(v+.26*blur(v,19))*edge*(.68 if name=="s" else .75)
  v*=clip(1-decay*(.65+.47*q))
  col=np.stack([v*.68+v**2*.049,v*.99,v**2*.44+.035*v],2)
  if name=='v':
   eye=np.exp(-((X-129)**2/40+(Y-160)**2/8))
   col+=eye[:,:,None]*np.array([.38,1.34,1.41],dtype='f')
  C.imwrite(str(w/f'{name}{i:02}.webp'),np.uint8(255*clip(col)),[C.IMWRITE_WEBP_QUALITY,86])
if __name__=='__main__':
 paint('s',50);paint('v',36)



