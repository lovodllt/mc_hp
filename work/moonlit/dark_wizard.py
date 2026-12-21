title='黑巫师'
notes='《哈利·波特与火焰杯》魁地奇世界杯后出现蒙面、戴兜帽的袭击者。服饰参考[罗琳的巫师服饰说明](https://www.harrypotter.com/writing-by-jk-rowling/clothing)。本模型为无名敌对巫师，暗酒红衬里、遮面、杖饰和施法动作均为本项目设计，不指定阵营或咒语。'
actions={'idle':3,'walk':1.25,'guard':2,'cast':2.5};labels='待机 迈步 戒备 蓄力施法'
camera=[-.55,.1,2.77,1.06,2.5,1.35,'#988990']
skin='ae745a';potion=False;books=False;night=True;asset0=asset;asset='watch'
exec((w/'robes.py').read_text('utf-8-sig').split('if books:\n for j in range(4)')[0].replace("'151926','282d40','0f1220','41455c'","'282635','502641','171924','aa775e'"))
asset=asset0
box(head,'hood',(0,28.15,-1.02),(9.13,8.67,7.46),coat)
box(head,'inner',(0,27.9,2.62),(8.58,7.43,2.4),shade)
box(head,'face',(0,27.97,3.32),(6.54,5.89,1.84),skin)
box(head,'veil',(0,26.34,3.93),(6.67,3.41,1.72),shade)
box(head,'nose',(0,27.93,4.28),(1.09,1.4,1.39),skin2)
box(head,'cowl',(0,32.16,-.12),(8.19,2.64,9.43),coat,(-6,0,0))
box(head,'hood fold',(0,33.03,-.45),(5.74,2.61,8.88),'343043',(-9,0,0))
box(head,'hood point',(0,32.73,-4.11),(4.32,2.62,4.29),coat,(-23,0,0))
box(head,'shadow',(0,30.39,4.06),(6.73,1.52,1.68),shade)
for s,id in both:
 box(head,'eye',(s*1.63,28.77,4.36),(1.94,.69,.36),'f5dbba')
 box(head,'iris',(s*1.48,28.78,4.55),(.74,.77,.19),'502334')
 box(head,'brow',(s*1.69,29.42,4.48),(2.46,.61,.49),deep,(0,0,s*16))
 box(head,'hood',(s*4.34,28.21,1.69),(1.93,8.41,6.53),coat,(0,0,s*9))
 box(head,'lining',(s*3.49,27.94,4.54),(.78,7.72,.93),lining,(0,0,s*9))
 box(head,'hem',(s*4.26,27.94,4.78),(.73,7.97,.71),'403346',(0,0,s*9))
 box(head,'brow fold',(s*2.65,31.16,4.92),(5.98,1.74,2.41),coat,(0,0,-s*22))
 rod(head,'piping',(s*.11,31.33,6.04),(s*4.29,29.77,6.04),.34,.21,lining)
 box(head,'scarf',(s*1.59,26.18,4.82),(3.71,2.21,.64),'34303e',(0,0,s*23))
 rod(body,'lapel',(s*4.21,24.55,3.46),(s*.64,22.58,3.69),1.68,1.09,coat)
 box(body,'belt',(s*2.46,14.31,3.11),(4.82,1.32,.64),'442c31')
box(body,'clasp',(0,22.38,4.15),(1.38,1.38,.42),'c59e71',(0,0,45))
box(body,'stone',(0,22.38,4.43),(.7,.7,.24),'992944',(0,0,45),.4)
box(body,'buckle',(0,14.33,3.63),(2.51,1.73,.4),'ab825d')
box(body,'buckle',(0,14.33,3.87),(1.74,.99,.34),'342636')
wand='hold_r'
def point(d):return (-5.68,12.61-.919*d,.92+.394*d)
for a0,b0,d,col in [(-2.5,2.3,.87,'2c1c28'),(-2.59,-2.09,1.02,'ad8057'),(2,2.49,.95,'d8ae79'),(2.49,5,.61,'734644'),(5,10.77,.43,'462934')]:
 rod(wand,'grain',point(a0),point(b0),d,d,col,over=.04)
tip=bone('tip',wand,point(10.77))
for j in range(3):
 size=[.56]*3;size[j]=4.23 if j!=1 else 5.3
 box(tip,'spark',point(10.77),size,'ff457d',(0,0,0),.96)
box(tip,'flare',point(10.77),(1.27,1.27,1.27),'ffe2bd',(0,0,45),1)
def pose(kind,t):
 v,k=animate();a=t*tau;u=sin(a);walk=kind=='walk';cast=kind=='cast'
 wind=pulse(t,.03,.32,.398,.54) if cast else 0
 release=pulse(t,.40,.493,.624,.94) if cast else 0
 flare=pulse(t,.419,.49,.512,.638) if cast else 0
 guard=pulse(t,0,.31,.73,1) if kind=='guard' else 0
 k(body,1+1.33*u-5*wind+6*release,4*u-19*wind+17*release,2*wind)
 k(head,5+2*u+6*wind,-11*u+15*wind-15*release,2*u)
 for s,id in both:
  k('leg_'+id,23*s*u*walk);k('boot_'+id,-21*s*u*walk)
  k('drape_'+id,11*s*u*walk-4*release,0,s*(2+3*wind))
  if s<0:
   k('arm_r',-14+11*u*walk-35*wind-49*release-28*guard,-13-25*wind,-13-18*wind+7*release)
   k('elbow_r',-21-4*u-67*wind+12*release-27*guard,0,8*guard)
   k(wand,5+12*wind+7*release-8*guard,-8,7)
  else:
   k('arm_l',-4-18*u*walk-25*wind+21*release-21*guard,4,8+14*release)
   k('elbow_l',-12-34*wind-32*guard,0,17*guard)
 scale=.001+.27*wind+.95*flare
 k(tip,scale,scale,scale,'scale');k(tip,0,59*u,15*u)
 return v