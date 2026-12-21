title='狼人'
notes='《哈利·波特与阿兹卡班》中提到辨认狼人的特征。[罗琳的狼人设定](https://www.harrypotter.com/writing-by-jk-rowling/werewolves)说明变身后近似真狼，吻部略短，瞳孔较小，尾端有毛簇。选用四足变身形态，灰褐色背毛和琥珀眼是这只无名个体的配色。'
actions={'idle':3,'stalk':1.25,'howl':3,'pounce':1.5};labels='警戒 潜行 仰啸 扑咬'
camera=[-.88,.16,1.88,.684,2.96,1.78,'#a09794']
coal='252634';ash='454453';grey='696777';frost='99939a';cream='c4b4a6'
body=bone('body',root,(0,12,0))
box(body,'barrel',(0,12.42,-1.02),(7.02,6.41,17.71),ash)
box(body,'waist',(0,11.8,-1.09),(7.62,4.63,12.29),grey)
box(body,'belly',(0,10.36,.01),(5.49,3.66,10.81),frost)
box(body,'shoulders',(0,12.87,5.28),(8.23,7.68,7.02),ash)
box(body,'spine',(0,15.49,.19),(5.51,2.17,15.51),coal,(-6,0,0))
neck=bone('ruff',body,(0,13.34,5.13))
rod(neck,'shag',(0,12.48,5.82),(0,16.28,10.81),7.17,7.39,ash,over=2)
head=bone('head',neck,(0,16,10.71));jaw=bone('jaw',head,(0,14.62,13.36))
box(head,'shag',(0,16.23,12.04),(7.85,6.16,6.45),grey)
box(head,'poll',(0,18.45,11.66),(6.23,2.98,5.32),ash)
box(head,'bridge',(0,16.73,15.29),(2.63,3.08,1.56),ash,(17,0,0))
box(head,'muzzle',(0,15.3,16.92),(4.51,1.93,4.11),cream)
box(head,'nose',(0,16.05,18.77),(3.19,1.43,1.53),'1c1b28')
box(head,'gums',(0,14.23,16.49),(4.19,.38,4.35),'311a2a')
box(jaw,'chin',(0,13.46,16.05),(3.91,1.11,4.81),frost)
box(jaw,'tongue',(0,14.05,16.44),(2.57,.31,3.6),'a4505f')
for s,id in both:
 ear=bone('ear_'+id,head,(s*2.51,18.91,11.01))
 for j in range(3):
  x=s*(2.63+j*.34)
  box(ear,'shag',(x,19.63+1.22*j,11.05-j*.19),(3.06-.98*j,1.78,2.35-j*.49),coal,(0,0,-s*13))
  if j<2:box(ear,'tuft',(x,19.67+1.19*j,12.23-j*.38),(1.86-j,.99,.29),'9d7274')
 x=s*2.19
 box(head,'socket',(x,16.99,15.18),(2.46,1.73,.64),coal,(0,0,s*11))
 box(head,'iris',(x,16.93,15.55),(1.73,.92,.29),'ffa72b',(0,0,s*12),.58)
 box(head,'pupil',(x-s*.14,16.91,15.73),(.32,.82,.18),deep)
 box(head,'brow',(x,17.89,15.5),(3.21,.93,1.18),ash,(0,0,s*21))
 box(head,'fang',(s*1.68,13.91,17.91),(.52,1.42,.55),pale,(-14,0,s*6))
 box(jaw,'fang',(s*1.59,14.11,16.45),(.45,.88,.51),pale)
 for j in range(3):
  box(head,'shag',(s*(3.36+.51*j),15.24-.53*j,13.63-j*.84),(1.68,3.18,2.51),[frost,grey,ash][j],(23,0,s*25))
  box(neck,'shag',(s*(1.15+1.32*j),12.68+j*.19,9.63-.69*j),(2.68,6.02-.37*j,2.95),[cream,frost,grey][j],(-17,0,s*13))
  box(body,'shag',(s*(2.7+.29*j),16.48-.92*j,6.44-j*1.44),(2.11,2.18,5.27),[coal,ash,grey][j],(22,0,0))
 for front in [True,False]:
  tag=('fore_' if front else 'rear_')+id;x=s*2.86;z=5.4 if front else -6.86
  leg=bone(tag,root,(x,12,z));ankle=bone('hock_'+tag,leg,(x,5.14,z-1.33))
  foot=bone('paw_'+tag,ankle,(x,1.31,z))
  if front:
   box(leg,'shag',(x,10.07,z),(3.54,7.13,4.26),grey,(12,0,0))
   rod(leg,'forearm',(x,7.8,z-.58),(x,4.93,z-1.33),2.23,2.39,frost)
  else:
   box(leg,'shag',(x,10.22,z),(4.04,8.18,5.48),ash,(-22,0,0))
   rod(leg,'thigh',(x,8.21,z+1.24),(x,5.06,z-1.44),2.86,3.18,grey)
  rod(ankle,'shin',(x,5.5,z-1.38),(x,1.24,z),1.93,1.96,frost if front else grey,over=.89)
  box(foot,'paw',(x,1.19,z+.46),(2.92,2,3.29),grey)
  for j in [-1,0,1]:
   box(foot,'toe',(x+j*.99,.69,z+1.37-.19*abs(j)),(.94,1.38,2.78),frost)
   box(foot,'claw',(x+j*.99,.48,z+2.73-.19*abs(j)),(.44,.63,.69),coal)
tail=bone('tail',body,(0,13,-8.68));tip=bone('brush',tail,(0,9.98,-14.1))
rod(tail,'shag',(0,13,-8.68),(0,9.77,-14.47),2.61,2.82,ash,over=.97)
rod(tip,'shag',(0,10.4,-13.52),(0,6.72,-18.59),3.51,3.62,coal,over=.8)
rod(tip,'shag',(0,7.15,-18.04),(0,5.24,-20.72),2.63,2.61,frost,over=.93)
for s,_ in both:box(tip,'shag',(s*1.54,7.97,-17.51),(1.22,1.6,4.39),grey,(-37,0,s*18))
def lift(kind,t):return 3.4*max(0,1-((t-.45)/.214)**2) if kind=='pounce' else 0
def pose(kind,t):
 v,k=animate();a=t*tau;u=sin(a);walk=kind=='stalk'
 howl=pulse(t,.08,.35,.73,.97) if kind=='howl' else 0
 jump=kind=='pounce';l=pulse(t,.21,.36,.53,.74) if jump else 0
 brace=pulse(t,.01,.14,.2,.33)+pulse(t,.56,.67,.7,.96) if jump else 0
 k(root,0,0,l*3-brace,'position')
 k(body,1.45*u+6*brace-6*l-6*howl,2*u,0)
 k('ruff',-25*howl+14*brace+8*walk+2*u,0,0)
 k(head,-27*howl+4*u+6*l+6*walk,11*u*(not jump)*(1-howl),-4*u)
 k(jaw,4+21*howl+3*sin(5*a)*howl+(32*pulse(t,.16,.35,.46,.54) if jump else 0))
 k(tail,10*u+15*l,15*sin(a+.5),0);k(tip,7*sin(2*a),12*u,0)
 for s,id in both:
  k('ear_'+id,-29*brace,9*s*u,-s*(4+12*sin(2*a+s)))
  for front in [True,False]:
   tag=('fore_' if front else 'rear_')+id;sign=s*(1 if front else -1)
   stride=sign*u*23 if walk else 0
   fold=max(0,sign*cos(a))*29 if walk else 0
   pitch=stride+(-47 if front else 38)*l+brace*14
   bend=-fold-22*brace
   k(tag,pitch,0,s*3*brace);k('hock_'+tag,bend);k('paw_'+tag,-pitch-bend-15*l)
   k(tag,0,.054*fold,0,'position')
 return v