# Hinged midnight-blue case and three paper rockets.
blue='252249';indigo='40396b';ruby='982b3f'
case=bone('case',root,(0,0,0));lid=bone('lid',case,(0,8.94,-5.82))
box(case,'tray',(0,.62,0),(15,1.24,11.74),blue)
box(case,'lining',(0,3.86,0),(13.51,5.48,10.18),deep)
for s,_ in both:
 box(case,'panel',(0,4.91,s*5.53),(15,7.93,.94),blue)
 box(case,'panel',(s*7.04,4.91,0),(1.01,7.93,10.31),indigo)
 for y in [1.02,8.37]:
  box(case,'binding',(0,y,s*6.04),(15.41,.49,.25),gold)
  box(case,'binding',(s*7.57,y,0),(.24,.5,12.11),brass)
 for j in [-1,1]:
  box(case,'corner',(s*7.11,4.48,j*5.62),(.93,8.81,1.03),ruby)
  box(case,'stud',(s*7.12,1.41,j*6.24),(.66,.66,.27),lit)
 box(case,'strap',(s*4.89,4.51,6.12),(1.28,8.35,.36),ruby)
 box(lid,'strap',(s*4.89,10.69,0),(1.3,.49,11.86),ruby)
 box(lid,'hinge',(s*4.89,8.91,-5.96),(2.29,1.09,1.31),brass)
box(lid,'lid',(0,9.79,0),(15.18,1.84,11.92),indigo)
box(lid,'trim',(0,9.19,0),(15.38,.29,12.24),gold)
box(case,'lock',(0,8.13,6.24),(2.14,1.63,.39),brass)
for node,h,z in [(case,4.54,6.23),(lid,10.94,0)]:
 for i,line in enumerate(['...*...','..***..','*..*..*','.*****.','..***..','.*.*.*.','...*...']):
  for j,ch in enumerate(line):
   if ch=='.':continue
   pos=((j-3)*.77,h+(3-i)*.77,z) if node==case else ((j-3)*.77,h,z+(i-3)*.77)
   box(node,'star',pos,(.73,.7,.25) if node==case else (.73,.25,.7),lit if j==3 else gold)
colors=['ff4654','ffd156','68e9fa']
for j in range(3):
 x=(j-1)*4
 b=bone('rocket'+str(j),case,(x,5.5,0))
 box(b,'paper',(x,5.66,0),(2.07,3.31,2.07),colors[j])
 for y in [4.41,6.28]:box(b,'stripe',(x,y,0),(2.16,.51,2.16),ivory)
 box(b,'cap',(x,7.58,0),(2.83,.89,2.83),ruby)
 box(b,'point',(x,8.34,0),(1.42,.71,1.42),gold)
for i in range(18):
 a=tau*i/18
 n=bone('spark'+str(i),case,(0,6,0))
 box(n,'spark',(0,6,0),(.77,1.68,.77),lit if i%2 else ivory,(0,0,0),1)
for i in range(42):
 n=bone('star'+str(i),case,(0,6,0))
 for y,d,col in [(6,1.31,colors[i%3]),(5.14,.61,lit)]:
  box(n,'trail',(0,y,0),(d,d,d),col,(0,0,0),.99)
actions={'closed':2,'open':3,'launch':5}
def pose(kind,t):
 v,k=animate();go=kind=='launch';t=t%1
 op=pulse(t,.025,.19,.81,.98)*(kind!='closed')
 k(lid,-108*op-.12*sin(pi*t)**2)
 for j in range(3):
  u=clamp((t-.22-j*.083)/.21)
  d=.001+.999*(1-sm((u-.89)/.11)+sm((t-.978)/.021))
  k('rocket'+str(j),(j-1)*11*u*u*go,3.04*op+go*(24+6*(j==1))*u**1.6,0,'position')
  k('rocket'+str(j),d,d,d,'scale')
 for i in range(18):
  j=i%3;a=i*2.4;u=clamp((t-.22-j*.083-(i//3)*.012)/.225)
  d=.001+go*sin(pi*u)
  k('spark'+str(i),go*((j-1)*(4+10*u*u)+.91*sin(a)),go*(4+u**1.66*21),go*cos(a),'position')
  k('spark'+str(i),d,d,d,'scale')
 for i in range(42):
  j=i%3;a=(i//3)*tau/14+.41*j;u=clamp((t-.416-j*.083)/.32)
  d=.001+go*sm(u/.1)*(1-sm((u-.43)/.57))
  r=(1-(1-u)**4)*(10.56+2.85*sin(i*4))
  k('star'+str(i),go*((j-1)*15+r*cos(a)),go*(26+6*(j==1)+r*sin(a)-11*u*u),go*r*.53*sin(i*5),'position')
  k('star'+str(i),d,d,d,'scale')
  k('star'+str(i),0,0,degrees(a)-90)
 return v

