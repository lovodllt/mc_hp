title='月痴兽'
notes='《神奇动物在哪里》月痴兽条目与[官方档案](https://www.harrypotter.com/fact-file/creatures/mooncalf)描述了浅灰皮肤、突出的双眼、细腿和宽大的蹼足，以及满月时用后腿跳舞的习性。青墨色眼环、星点和舞步为这只无名个体的像素化设计。'
actions={'idle':3,'walk':1.25,'peek':2.5,'dance':4};labels='待机 碎步 探头 满月舞'
camera=[-.49,.155,2.04,.785,1.89,1.36,'#829ab4']
milk='dde3e5';fog='b0bdcc';dove='9aaac1';lilac='898fac'
body=bone('body',root,(0,10,-4));neck=bone('neck',body,(0,11.5,2.7));head=bone('head',neck,(0,19.5,5.15))
box(body,'back',(0,10.75,-.86),(6.8,5.46,10.92),fog)
box(body,'ribs',(0,10.44,-.84),(7.5,3.95,9.33),fog)
box(body,'belly',(0,8.71,-.43),(5.68,2.67,8.37),'cdd7df')
box(body,'spine',(0,13.17,-1),(5.43,1.64,9.37),'bdcad5')
box(body,'bob',(0,11.1,-6.65),(1.61,1.93,1.5),milk,(-24,0,0))
rod(neck,'neck',(0,11,2.22),(0,19.92,5.34),3.31,3.72,fog,over=.89)
rod(neck,'bib',(0,10.2,3.67),(0,19.54,6.36),2.44,1.36,'d1dbe3')
box(neck,'nape',(0,13,2.91),(4.23,3.81,4.2),fog,(17,0,0))
box(head,'skull',(0,21.15,5.96),(8.38,5.77,5.85),fog)
box(head,'crown',(0,23.56,6.18),(6.87,2.11,4.75),'c2cfd7')
box(head,'chin',(0,18.95,7.6),(5.47,2.02,3.12),milk)
box(head,'snout',(0,19.35,9.33),(3.21,1.47,1.94),'ccbbc5')
box(head,'smile',(0,18.88,10.31),(1.16,.146,.09),'6c5866')
for s,id in both:
 ear=bone('ear_'+id,head,(3.43*s,22.35,5.18))
 box(ear,'ear',(s*5.07,22.41,5.04),(3.68,1.52,1.98),dove,(0,s*8,s*13))
 box(ear,'tip',(s*6.81,22.84,4.79),(1.81,1.18,1.44),lilac,(0,s*8,s*16))
 box(ear,'velvet',(s*5.49,22.54,5.95),(2.86,.74,.34),'b795aa',(0,s*8,s*14))
 box(head,'nostril',(s*.92,19.72,10.31),(.48,.3,.09),'6e6273',(0,0,s*17))
 box(head,'dapple',(s*.63,23.45,8.94),(.38,.45,.18),milk)
 x=s*2.37
 box(head,'orbit',(x,21.56,8.29),(4.14,3.38,2.28),dove)
 eye=bone('eye_'+id,head,(x,21.62,8.9))
 for a,b,z,c in [(4.33,2.15,9.16,'1a263e'),(2.15,4.33,9.18,'1a263e'),(3.53,3.53,9.34,'132038'),(3.85,1.83,9.57,'366687'),(1.83,3.86,9.62,'366687'),(3.04,3.04,9.68,'326684'),(2.77,1.68,9.93,'09142b'),(1.69,2.86,9.96,'09142b'),(2.33,2.33,10.01,'0b1429')]:
  box(eye,'iris',(x,21.65,z),(a,b,1.04),c)
 box(eye,'glint',(x-.52,22.38,10.62),(.84,.83,.11),'e1ffff',em=.46)
 box(eye,'glint',(x+.7,21.29,10.61),(.32,.33,.11),'aff8fa',em=.43)
 box(eye,'rim',(x,20.15,10.29),(1.58,.27,.1),'75cbcf')
 for j in range(3):
  box(body,'fleck',(s*3.42,12.79-j%2*.59,-3.57+j*1.25),(.12,.63,.73),milk)
 for front in (True,False):
  tag=('fore_' if front else 'rear_')+id
  x=s*2.27;z=2.6 if front else -4.21
  leg=bone(tag,body if front else root,(x,10,z))
  box(leg,'haunch',(x,9.23,z),(2.05 if front else 2.61,3.9,2.83),fog)
  chain(leg,'shin',[(x,8.41,z),(x,4.64,z-.48),(x,.59,z)],[1.22,.99],[dove,lilac])
  foot=bone('web_'+tag,leg,(x,.64,z))
  box(foot,'web',(x,.42,z+.65),(3.36,.81,3.85),lilac)
  for j in [-1,0,1]:
   box(foot,'toe',(x+j*1.24,.32,z+1.97-.37*abs(j)),(1.25,.64,2.66),'a8a9bf',(0,j*12,0))
def pose(kind,t):
 v,k=animate();a=t*tau;dance=kind=='dance';walk=kind=='walk'
 d=pulse(t,.03,.23,.8,.99) if dance else 0
 p=pulse(t,.08,.29,.68,.95) if kind=='peek' else 0
 b=sin(a);step=sin(3*a)*d
 k(root,0,36*d*sin(2*a),0)
 k(body,-50*d+3*step+1.2*b+6*p,0,6*step)
 k(neck,39*d-3*step+2*b+26*p,7*b+15*p,0)
 k(head,10*d-3*b-21*p,6*sin(2*a)+19*p,5*b+14*p-7*step)
 for s,id in both:
  k('ear_'+id,0,s*11*b,s*(8*sin(2*a+.5*s)-23*p+23*d))
  blink=1-.94*pulse(t,.7,.742,.75,.797)
  k('eye_'+id,1,blink,1,'scale')
  for front in (True,False):
   tag=('fore_' if front else 'rear_')+id
   angle=19*s*b*(1 if front else -1) if walk else 0
   swing=angle+((-27*d+s*24*step) if front else 0)
   k(tag,swing,0,s*(21*d if front else 0))
   k('web_'+tag,-angle+(-25*d if front else 0),0,0)
   k(tag,0,1.18*max(0,s*cos(a)*(1 if front else -1)) if walk else (max(0,s*step)*1.49 if not front else 0),0,'position')
 return v