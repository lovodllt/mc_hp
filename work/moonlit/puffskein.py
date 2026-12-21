title='蒲绒绒'
notes='《神奇动物在哪里》蒲绒绒条目及[官方档案](https://www.harrypotter.com/fact-file/creatures/puffskein)记载了圆球般的身体、奶黄色软毛、伸缩长舌和满足时的嗡鸣。用分层毛束和身体轻颤表现触感，未加入音频。'
actions={'idle':2.5,'leap':1,'hum':2,'lick':2.5};labels='待机 弹跳 轻颤 伸舌觅食'
camera=[-.38,.175,1.01,.368,1,.85,'#908277']
body=bone('body',root,(0,0,0))
face=bone('face',body,(0,5.2,4))
butter='ebbb6c';custard='ffdd8c';cream='ffeaba';honey='cf8747'
for y,h,l,d,c in [(1,2,6,6,butter),(2.26,2.52,8.5,8.5,butter),(5.4,4.56,10.03,8.28,custard),(5.1,4,8.26,10.17,custard),(8,2.83,8.51,8.51,custard),(9.71,1.85,5.85,6,cream)]:
 box(body,'shag',(0,y,0),(l,h,d),c)
rng=random.Random(41)
# Locks fan out in staggered rows, leaving the facial patch unobstructed.
for row,(y,r,count,bend) in enumerate([(2.18,3.93,15,-30),(4.23,5.05,18,14),(6.93,4.98,17,17),(8.75,3.86,13,32),(9.69,2.21,8,43)]):
 for i in range(count):
  u=tau*(i+.4*(row%2))/count;x,z=sin(u)*r,cos(u)*r
  if z>2.8 and abs(x)<3.6 and row in [1,2]:continue
  box(body,'shag',(x,y+rng.uniform(-.36,.26),z),(rng.uniform(1.64,2.37),rng.uniform(2,3.23),1.42),rng.choice([[butter,'daa65f','e8b066'],[butter,'f2c67b',custard],[custard,'f5ce7c','f8d492'],[cream,'ffdf9a',custard],[cream,'ffebae','ffe3a1']][row]),(-bend,degrees(u),rng.randint(-14,14)))
crest=bone('crest',body,(0,9.3,0))
for j in (-1,0,1):
 box(crest,'shag',(1.23*j,10.4-.38*abs(j),.8-j*.84),(1.81,2.65,1.67),cream,(-25,0,-26+j*13))
for j in range(-2,3):
 box(body,'shag',(j*1.41,8.29-.21*abs(j),4.59-.195*abs(j)),(1.68,2.5-.25*(j%2),1.44),[cream,'ffde91','ffe7a4'][abs(j)],(-28,0,15-6*j))
for s,id in both:
 for j in range(3):
  box(body,'shag',(s*(3.52+.39*j),3.32+1.19*j,4.1-.32*j),(1.65,2.22,1.26),['ffe4a1','f4c678',custard][j],(12,s*17,s*(22-6*j)))
 x=s*2.15
 eye=bone('eye_'+id,face,(x,5.64,5.18))
 box(face,'cheek',(s*2.23,4.54,4.69),(3.39,2.73,1.43),'ffe1a6',(0,s*6,s*8))
 box(face,'blush',(s*2.91,4.39,5.39),(1.12,.44,.23),'e69e6f')
 box(eye,'iris',(x,5.65,5.37),(1.68,1.72,.73),'472337')
 box(eye,'iris',(x,5.76,5.54),(1.32,1.48,.53),'24182c')
 box(eye,'glint',(x-.26,6.09,5.84),(.51,.49,.1),'fff9dc',em=.45)
 box(eye,'glint',(x+.35,5.37,5.83),(.2,.2,.09),'ffbe75')
 box(face,'muzzle',(s*.72,4.78,5.29),(1.64,1.33,.98),'fff0c1',(0,0,s*12))
 box(face,'lip',(s*.36,4.23,5.75),(.83,.21,.24),'734031',(0,0,s*12))
box(face,'nose',(0,5.12,5.79),(.92,.49,.37),'773948')
tongue=bone('tongue',face,(0,4.09,5.52))
for j in range(7):
 z=5.52+1.51*j
 tongue=bone('curl'+str(j),tongue,(0,4.09,z))
 box(tongue,'tongue',(0,4.09,z+.74),(1.04 if j<6 else .91,.49,1.68),'f28199' if j<6 else 'ff9aa3')
 box(tongue,'crease',(0,4.36,z+.78),(.14,.08,1.46),'d66386')
def lift(kind,t):return 5.38*max(0,1-((t-.49)/.315)**2) if kind=='leap' else 0
def pose(kind,t):
 v,k=animate();a=t*tau;u=sin(a);hum=kind=='hum';leap=kind=='leap'
 q=pulse(t,.12,.37,.67,.87) if kind=='lick' else 0
 amt=.035*u+(.04*sin(10*a) if hum else 0)+(.16*pulse(t,.15,.31,.63,.8)-.23*pulse(t,.01,.11,.14,.23)-.24*pulse(t,.71,.815,.84,.98) if leap else 0)
 k(body,1-amt*.46,1+amt,1-amt*.46,'scale')
 k(body,3*u+8*q,10*u,4*u if not hum else 3*sin(5*a))
 k(crest,-11*sin(2*a)-amt*72,0,12*u)
 k(face,-3*u-4*q,5*u,4*u)
 close=pulse(t,.18,.3,.72,.88) if hum else pulse(t,.75,.789,.81,.85)
 for s,id in both:k('eye_'+id,1,1-.94*close,1,'scale')
 k('tongue',.01+.99*q,.01+.99*q,.01+.99*q,'scale')
 k('tongue',20*q,26*sin(2*a)*q,0)
 for j in range(7):k('curl'+str(j),[4,8,2,-10,-17,-20,-52][j]*q+3*q*sin(3*a-j*.73),4*q*sin(2*a+j),0)
 return v