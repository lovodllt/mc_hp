# The bottom board is the only support. The spine is the hinge for the folios.
body=bone('binding',root,(0,0,0));lid=bone('cover',body,(0,5.07,-7.2))
random.seed(933)
fur=['46232a','602834','793b2a','96502f','b26b40','c58448']
box(body,'bottom cover',(0,.64,0),(20.12,1.28,16.46),hide)
box(lid,'top cover',(0,9.51,0),(20.12,1.28,16.46),'5b2b24')
for node,y,sg in [(body,1.31,1),(lid,8.84,-1)]:
 box(node,'leather lip',(0,y,0),(19.95,.28,16.12),'8e472e')
 box(node,'pages',(0,y+1.48*sg,-.18),(18.86,2.78,15.04),'deb57c')
 for j,c in enumerate(['fff2be','d7b077','efd9a4','c49b69','fff0c9','debe92','eed6ab']):
  box(node,'folio',(0,y+sg*(.3+j*.39),-.14+(.14 if j%3==0 else 0)),(19.05+(j%3)*.2,.345,15.38+(j%2)*.22),c)
 box(node,'mouth',(0,y+sg*3.19,.86),(17.2,.89,13.69),'662232')
 box(node,'gullet',(0,y+sg*3.64,.57),(15.81,.17,12.38),'37121e')
 for j in range(11):
  x=(j-5)*1.4+sg*.32;h=1.94 if j in (1,9) else .77+.45*(j%2)
  box(node,'fang',(x,y+sg*(3.53+h/2),7.5),(.74,h,.89),ivory,(-sg*9,0,x*sg*1.2))
  box(node,'point',(x*.996,y+sg*(3.58+h),7.34),(.38,.41,.54),pale)
 for s,_ in both:
  for j in range(3):box(node,'molar',(s*8.15,y+sg*3.96,5.24-2.84*j+sg*.49),(.82,1.01,.92),ivory)
  box(node,'corner cap',(s*9.12,y-sg*.58,7.25),(1.96,1.05,2.05),brass)
box(body,'leather spine',(0,5.02,-7.74),(20.07,9.81,1.67),'54252a')
for x in [-8.68,-5.44,5.44,8.68]:
 box(body,'spine rib',(x,4.99,-8.44),(.86,9.78,.67),'8e4930')
 for s,_ in both:box(body,'binding stud',(x,5+s*3.79,-8.86),(.81,.69,.41),gold)
for j in range(4):
 fold=bone('leaf'+str(j),body,(0,5.07,-7.2))
 box(fold,'pages',(0,5.07,-4.86),(18.58,.41,4.67),'ccb082')
 for s,_ in both:
  box(fold,'folio',(s*8.91,5.05,-2.82),(.81,.34,8.94-j*.48),['e6cb9c','faedbe'][j%2])
for x in range(-9,10,2):
 for z in range(-7,8,2):
  if z>=3 and abs(x)<=5:continue
  h=random.uniform(1.3,2.68)
  box(lid,'shag',(x,10.26+h*.23,z),(2.16,h,2.56),random.choice(fur[1:5]),(-24,0,-x*2.16))
for s,_ in both:
 for j in range(8):
  z=j*1.91-6.72
  rod(lid,'shag',(s*8.46,10.94,z),(s*(10.5+random.random()),8.39+random.random()*1.48,z-.57),1.63,1.87,random.choice(fur[1:5]))
for i,x in enumerate([-3.47,0,3.47]):
 y=10.72+(.45 if i==1 else 0)
 box(lid,'fold',(x,y-.29,5.57),(3.98,2.48,4.81),fur[2],(-8,0,0))
 box(lid,'socket',(x,y,7.87),(2.11,1.77,.63),deep,(-13,0,0))
 eye=bone('iris'+str(i),lid,(x,y,8.15))
 box(eye,'iris',(x,y+.06,8.21),(1.15,1.08,.29),'dd8122',(-9,0,0),.15)
 box(eye,'slit',(x,y+.04,8.41),(.63,.83,.16),deep,(-9,0,0))
 box(eye,'glint',(x-.29,y+.31,8.52),(.29,.3,.19),'fff6df',(0,0,0),.92)
 box(lid,'shag',(x,y+.95,6.54),(3.68,.85,3.37),fur[4],(4,0,x*3))
 for j in range(2):box(lid,'shag',(x-1.18+2.33*j,y+1.11,4.98),(1.81,1.35,2.78),fur[j+2],(-21,0,0))
tongue=bone('tongue',body,(0,5.14,4))
box(tongue,'tongue',(0,5.27,8.06),(2.91,.6,8.55),'af2751',(-2,0,0))
tip=bone('tip',tongue,(0,5.41,12.14))
for s,_ in both:rod(tip,'fork',(s*.69,5.41,12),(s*1.25,4.23,15.18),1.05,.77,'db4866')
actions={'prowl':3,'hop':1,'bite':1.25}
def pose(kind,t):
 a=t*tau;v,k=animate();attack=kind=='bite';hop=kind=='hop'
 p=pulse(t,.02,.24,.25,.51)*attack;l=pulse(t,.25,.49,.63,.97)*attack
 snap=pulse(t,.49,.55,.68,.92)*attack
 u=clamp((t-.17)/.59);air=4*u*(1-u)*hop
 close=pulse(t,.015,.14,.17,.3)*hop+.82*pulse(t,.67,.76,.8,.98)*hop
 k(body,0,air*5.17+l*4.65,9.61*l,'position')
 k(body,-11*air*cos(pi*u)+8*l,0,3*air*sin(a))
 opening=-10.59-2.3*sin(a)-20*p-19*l+46*snap+8.51*close-8.45*air
 k(lid,opening)
 for i in range(4):k('leaf'+str(i),opening*(i+1)/5)
 k(tongue,-5-5*sin(a)+11*snap);k(tip,12*sin(2*a),16*sin(a))
 k(tongue,1,1,.83+.17*l-.74*max(snap,close),'scale')
 for i in range(3):
  k('iris'+str(i),.22*sin(a+.51*i),.14*cos(a+i),0,'position')
  k('iris'+str(i),1,1-.9*max(0,sin(a+.14*i))**52,1,'scale')
 return v
