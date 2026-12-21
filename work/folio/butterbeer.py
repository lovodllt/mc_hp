# Wood tankard, dark hoops, amber drink, overflowing head.
mug=bone('tankard',root,(0,0,0));foam=bone('froth',mug,(0,10.27,0))
for i in range(12):
 a=tau*i/12
 r=(0,degrees(a),0)
 box(mug,'grain',(3.94*sin(a),5.3,3.94*cos(a)),(2.26,9.97,.92),['985025','b36328','87431f','ac5b25'][i%4],r)
 for j,y in enumerate([.83,2.31,8.37,9.92]):
  box(mug,'hoop',(4.37*sin(a),y,4.37*cos(a)),(2.43,1.0 if j in (0,3) else .5,.46),['483132','ae6526','b3672f','543534'][j],r)
 if i%2==0:box(mug,'rivet',(4.59*sin(a),.86,4.59*cos(a)),(.5,.5,.34),lit,r)
for y,h,d,c0 in [(.26,.52,8.01,'58312a'),(9.61,.7,7.35,'e49328')]:
 box(mug,'drink',(0,y,0),(d,h,d*.69),c0)
 for s,_ in both:box(mug,'drink',(0,y,s*d*.39),(d*.65,h,d*.19),c0)
chain(mug,'handle',[(4.06,8.69,0),(6.81,8.69,0),(7.96,7.61,0),(7.96,4.36,0),(6.51,2.94,0),(4.14,2.94,0)],[1.31,1.16,1.25,1.13,1.31],[brass,gold,'8c4524',gold,brass])
box(mug,'label',(0,5.34,4.6),(3.28,3.28,.29),'6d2c24',(0,0,45))
for s,_ in both:
 rod(mug,'wheat',(s*.26,4.46,4.81),(s*.26,6.18,4.81),.29,.28,gold)
 for i in range(3):rod(mug,'wheat',(s*.26,4.63+.57*i,4.82),(s*.86,5.01+.57*i,4.82),.28,.24,lit)
random.seed(122)
for x in range(-4,5,2):
 for z in range(-4,5,2):
  if x*x+z*z>20:continue
  h=random.uniform(1.39,2.86)+1.18*(x*x+z*z<9)
  box(foam,'head',(x,9.94+h*.46,z),(2.04,h,2.06),random.choice(['ffe5aa','fff4ce','ffedba']))
for x,z,L in [(-2.18,4.34,3.7),(-.99,4.48,1.9),(2.33,4.26,2.31),(-4.39,1.17,4.54),(-4.22,-2.06,2.16)]:
 box(foam,'foam',(x,10.79-L*.49,z),(1.35,L,1.34),'ffe6b0')
for j in range(7):
 a=2.4*j
 n=bone('fizz'+str(j),foam,(2.91*sin(a),11.81,2.91*cos(a)))
 box(n,'fizz',bones[n][0]['origin'],(.59,.65,.62),lit,(0,0,0),.41)
actions={'fizz':3,'toast':2}
def pose(kind,t):
 v,k=animate();p=pulse(t,.09,.43,.53,.93)*(kind=='toast')
 k(mug,0,3.19*p,1.88*p,'position');k(mug,7*p,2*p,-11*p)
 k(foam,0,.1*sin(t*tau*2),0,'position')
 for j in range(7):
  u=(t*2+j*.397)%1;d=.001+.8*sin(pi*u)**2
  k('fizz'+str(j),0,3.93*u,.25*sin(u*tau),'position');k('fizz'+str(j),d,d,d,'scale')
 return v
