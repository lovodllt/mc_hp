# Raptor forequarters, horse haunches, two overlapping fans of flight feathers.
body=bone('trunk',root,(0,23,0));neck=bone('neck',body,(0,26,11));head=bone('head',neck,(0,36,16))
cream='dfd6c5';snow='f6f0e4';clay='975031';bay='713728';coffee='482433';grey='766e63';ink='4e4945'
box(body,'barrel',(0,23.44,2),(10.49,11.6,21.49),bay)
box(body,'hindquarters',(0,24.1,-10.4),(11.3,11.3,10.22),clay,(-8,0,0))
box(body,'back',(0,28,-2),(9.71,3.12,19),clay)
box(body,'keel',(0,23.8,10.1),(10.82,12.64,9.51),cream,(14,0,0))
rod(neck,'ruff',(0,26,11),(0,36,16),9.12,9.63,cream)
box(head,'skull',(0,37.49,17.85),(9.26,8.66,9.45),snow,(8,0,0))
box(head,'cere',(0,37.04,23.31),(5.16,3.41,4.27),gold,(13,0,0))
box(head,'bill',(0,36.08,25.81),(3.49,2.81,3.32),'ca7425',(33,0,0))
box(head,'hook',(0,34.43,26.86),(2.24,2.71,1.71),'704036',(-11,0,0))
jaw=bone('jaw',head,(0,34.88,21))
box(jaw,'bill',(0,34.51,23.04),(3.79,1.33,5.83),brass,(5,0,0))
for s,side in both:
 for j in range(4):
  rod(head,'plume',(s*(1+j*.9),40.11,17),(s*(1.4+j*1.19),42.14+.79*j,11.9-.71*j),1.71,1.36,[cream,snow,cream,grey][j])
  rod(head,'plume',(s*4,36.88,19.11-j*.96),(s*5.47,34.3+j*.91,14.52-j*.97),1.67,2.17,[snow,cream,snow,cream][j])
 box(head,'mask',(s*4.42,38.36,20.67),(1.29,3.59,4.02),ink,(12,-s*19,0))
 box(head,'iris',(s*4.97,38.09,21.31),(.88,2.21,2.61),'ffad27',(0,-s*22,0),.24)
 box(head,'pupil',(s*5.31,38.09,21.69),(.56,1.83,1.31),deep,(0,-s*22,0))
 box(head,'gleam',(s*5.55,38.64,21.77),(.36,.61,.62),snow,(0,0,0),1)
 box(head,'brow',(s*4.66,39.78,20.31),(1.87,1.29,5.87),cream,(19,-s*13,0))
 box(head,'nares',(s*2.58,37.37,23.84),(.24,.58,1.12),coffee,(14,0,0))
 for j in range(5):
  y=33-j*1.94;z=16.48-j*.77
  rod(neck,'plume',(4.18*s,y+1,z),(s*5.52,y-3.68,z-3.48),2.08,2.81,[snow,cream,'dfc198',cream,'c89361'][j])
 for j in range(3):
  rod(body,'plume',(s*(j*1.61+.79),27,14.22-j*.28),(s*(j*1.81+.39),17.47+j*1.38,13.39),1.94,2.01,[snow,cream,'d6b891'][j])
 wing=bone('wing_'+side,body,(s*5,27.6,7))
 arm=bone('arm_'+side,wing,(s*5,27.6,7));fan=bone('fan_'+side,arm,(s*18,27.6,7))
 for i in range(7):
  x=5+2*i;rod(arm,'plume',(s*x,27.6,7),(s*(x+1.41),27.6,-5-1.4*sin(i)),1.46,2.58,grey if i%2 else ink)
 rod(arm,'leading edge',(s*4,27.83,7),(s*18,27.83,7),3.75,4.8,cream)
 for j in range(12):
  x=18+2.12*j;z=7-.061*j*j
  X=x+1.89+j*.99;Z=-10-5.48*sin(j*.255)-.71*j
  rod(fan,'plume',(s*x,27.68,z),(s*X,27.68,Z),1.31,3.41,[ink,'635c55',grey][j%3])
  rod(fan,'plume',(s*(X-(X-x)*.21),27.69,Z+(z-Z)*.21),(s*(X+1.26),27.69,Z-2.28),1,2.07,'e5ddce')
  rod(fan,'plume',(s*x,28.54,z+.94),(s*(x+(X-x)*.62),28.54,z+(Z-z)*.59),1.33,3.2,['a59a87','c1b59f'][j%2])
  if j<10:rod(fan,'plume',(s*x,29.41,z+1.5),(s*(x+(X-x)*.36),29.41,z+(Z-z)*.29),1.22,3.1,cream if j%2 else snow)
 chain(fan,'leading edge',[(s*17.81,28,7),(s*29,28,6.47),(s*40.9,28,-.37),(s*51.45,28,-12.34)],[3.84,2.84,2.01],[cream,grey,ink])
legs={}
for s,side in both:
 for fore in [True,False]:
  key=('fore_' if fore else 'hind_')+side;x=s*4.54
  P=[(24.8,9.7),(16.4,8.23),(9.84,10.44),(2.52,9.94)] if fore else [(24.36,-10.9),(16.81,-7.56),(9.73,-13.3),(2.52,-11.71)]
  U,V,W,H=[(x,*p) for p in P]
  A=bone(key+'_upper',body,U);B=bone(key+'_middle',A,V);C=bone(key+'_cannon',B,W);D=bone(key+'_foot',C,H)
  legs[key]=(P,fore,s,[A,B,C,D])
  rod(A,'thigh',U,V,4.09,5.06,cream if fore else clay)
  box(A,'cap',U,(4.46,8.64,6.96),cream if fore else bay,(-13,0,0))
  rod(B,'shank',V,W,2.74,3.02,'c4a586' if fore else bay)
  box(C,'joint',W,(2.87,2.44,2.91),brass if fore else coffee)
  rod(C,'shin',W,H,1.96,2.14,'cb863b' if fore else coffee)
  if fore:
   for j in range(4):box(C,'scute',(x,3.36+1.56*j,10.1+.08*j),(2.16,.6,2.34),gold)
   box(D,'palm',(x,1.82,H[2]),(3.14,1.54,2.9),gold)
   for i in [-1,0,1]:
    z=H[2]+3.18-abs(i)*.55
    rod(D,'digit',(x+i,1.8,H[2]),(x+i*1.85,1.06,z),1.06,1.03,brass)
    box(D,'talon',(x+i*1.85,.59,z+.42),(.87,1.18,1.47),black)
  else:
   box(D,'sock',(x,2.31,H[2]),(2.64,2.76,3.01),cream)
   box(D,'hoof',(x,1,H[2]+.55),(3.24,2,3.71),black)
prev=body
for i,((y,z),(Y,Z)) in enumerate(zip([(27,-14),(23,-19),(16,-21),(9,-20)],[(23,-19),(16,-21),(9,-20),(4.1,-23)])):
 n=bone('tail_'+str(i),prev,(0,y,z));prev=n
 for s in [-1,0,1]:rod(n,'tail',(s*1.41,y,z),(s*1.57,Y,Z+.81*s),1.91,3.1,coffee if s else ink)
bone('rider_mount',body,(0,29.66,-2))
anchors={'seat':'rider_mount'}
exec(src('ik').replace('2.46*sin','4.37*sin'))
actions={'idle':4,'walk':1.5,'bow':3,'flight':1.25}
def pose(kind,t):
 a=t*tau;v,k=animate();f=kind=='flight';step=kind=='walk';p=pulse(t,.05,.42,.66,.96)*(kind=='bow')
 drop=-.17+.14*sin(2*a)-1.81*p
 k(body,0,drop+f*(18-1.32*cos(a)),0,'position')
 k(neck,2.6*sin(a)+51*p+15*f);k(head,6*p-17*f,8*sin(a)*(1-p),-4*sin(a));k(jaw,10*max(0,sin(a))**8)
 for s,side in both:
  k('wing_'+side,-4 if f else -17)
  k('arm_'+side,0,0,s*(13+30*cos(a) if f else 63+sin(a)))
  k('fan_'+side,0,s*(7 if f else 82),s*(15*cos(a-.81)-3 if f else 27))
  k('fan_'+side,1,1,1 if f else .48,'scale')
 for i in range(4):k('tail_'+str(i),(47 if i==0 else 4)*f+2*sin(2*a-i),6*sin(a-i*.57),4*sin(a-i*.46))
 legs_pose(lambda node,r:k(node,*r),step,t,drop,f,a)
 return v



