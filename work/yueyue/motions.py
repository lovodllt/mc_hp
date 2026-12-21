# 20 samples per stride, with both contact reversals on a keyframe.
start=.25;period=20/24;cycles=3;step_units=10.24
actions={'idle':3,'look':3,'wriggle':4,'bounce':1.5}
def ramp(a,b,t):
 z=max(0,min(1,(t-a)/(b-a)));return z*z*(3-2*z)
def pose(kind,t):
 u=t%1;f=tau*u;k=actions[kind]
 d={}
 def put(b,ch,*xyz):d[b,ch]=[round(float(x),5) for x in xyz]
 def bump(c,w):return exp(-(((u-c+.5)%1-.5)/w)**2)
 blink=1-.91*max(bump(.73,.02 if k>2 else .035),bump(.81,.018) if kind=='idle' else 0)
 h=0;sy=1+.043*sin(f*2-.32);angle=0;dx=0
 speed=0;pull=0
 if kind=='wriggle':
  sec=u*4
  phase=tau*max(0,min(cycles,(sec-start)/period))
  pull=.5-.5*cos(phase)
  sy=1-.205*pull+.079*max(0,-sin(phase))**2+.018*sin(f*2)
  blink=1-.91*bump(.818,.026)
 if kind=='bounce':
  q=max(0,min(1,(u-.18)/.63));air=4*q*(1-q)
  h=6.8*air+.04
  sy=1-.19*bump(.125,.054)+.18*bump(.24,.077)-.07*bump(.498,.09)+.16*bump(.765,.056)-.19*bump(.843,.047)+.06*bump(.93,.04)
  angle=-4.5*sin(tau*q)*air;blink=1-.85*bump(.83,.031);speed=.44*air
 scaleX=sy**-.53*(1+speed*.02)
 if kind=='wriggle':
  scaleX=1+pull*step_units/48
  put('face','scale',scaleX**-.72,sy**-.55,1)
 # A quarter of the stride expands forward; the existing rear surface
 # absorbs the other half beyond the symmetric expansion. Neighbours share
 # endpoints at every sample. There is no independent appendage.
 accumulated=0
 for node,x,weight in segments:
  extra=.5*step_units*pull*weight/scaleX
  put(node,'position',accumulated,0,0)
  put(node,'scale',1+extra,1,1)
  accumulated+=extra
 put('root','position',dx,0,0)
 put('jelly','scale',scaleX,sy,1/(sy*scaleX))
 put('jelly','position',0,h+abs(angle)*.235,0)
 put('jelly','rotation',0,0 if kind=='wriggle' else 2.2*sin(f),angle)
 put('pearls','position',.21*sin(f),.35*sin(f*2),0)
 gaze(u,f,kind,blink,angle,ramp,bump,put)
 return d
