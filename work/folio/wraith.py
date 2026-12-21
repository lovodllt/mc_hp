# No insignia, armour, eyes or luminous material. Long broken strips trail the torso.
deep='050608';black='0e0f13';char='17181d';mid='23252a';rim='303238';bonegrey='807e73'
body=bone('mantle',root,(0,49,0));hood=bone('cowl',body,(0,54,2.05))
rod(body,'back',(0,31,-1.11),(0,50,0),6.43,5.55,black)
rod(body,'thorax',(0,39,.87),(0,51,1.3),8.26,5.47,char)
rod(body,'neck',(0,50,0),(0,56,3.1),4.8,5.37,black)
box(hood,'void',(0,56.24,5.41),(6.55,8.34,5.83),'010103',(14,0,0))
box(hood,'cowl',(0,60.72,3.42),(7.8,3.22,10.71),char,(15,0,0))
box(hood,'crown',(0,62.01,2.57),(5.42,1.79,8.76),mid,(16,0,0))
rod(hood,'rag',(0,61.14,-.21),(0,53.34,-3.28),7.16,4.06,char)
for s,side in both:
 box(hood,'rag',(s*3.55,56.76,3.87),(1.82,9.44,9.41),char,(14,0,s*9))
 chain(hood,'veil',[(0,60.42,8.94),(s*2.86,59.57,9.32),(s*3.94,56.96,9.27),(s*3.89,52.88,7.47),(s*2.58,49.05,5.25)],[1.21,1.26,.97,.64],[mid,mid,char,mid])
 rod(hood,'drape',(s*3.71,57.73,6.55),(s*4.61,48.54,4.6),1.54,2.93,black)
 for j in range(3):
  chain(body,'rag',[(s*1.17,53.62-j*.78,2.74),(s*5.84,51.22-j,2.84-j*1.71),(s*8.31,48.44-j,1.33-j*1.52),(s*8.86,45-j*1.61,-1-j*1.69)],[2.48,2.24,1.73],[char,mid,char])
  rod(body,'rag',(s*(4.39-j*1.41),50-j,3.17),(s*(.89-j*.61),41.45-1.62*j,3.49),1.21,.71,[mid,char,black][j])
 arm=bone('sleeve_'+side,body,(s*6.88,48.61,0))
 hand=bone('wrist_'+side,arm,(s*8.63,35.44,3.77))
 rod(arm,'rag',(s*6.88,48.67,0),(s*8.63,35.44,3.77),3.37,4.91,char)
 chain(hand,'rag',[(s*8.63,35.44,3.77),(s*9.03,30.44,9.41),(s*8.81,27.88,13.43)],[3.14,2.28],[char,black])
 rod(hand,'ulna',(s*8.84,29,12.65),(s*8.54,26.43,16.88),1.24,1.32,'56564e')
 box(hand,'palm',(s*8.46,25.74,17.61),(3.12,1.29,3.51),'716d63',(26,0,0))
 for j in range(4):
  x=s*(7.11+j*.92);l=2.39+sin(j)*1.41
  chain(hand,'finger',[(x,25.41,18.31),(x+s*(j-1.5)*.39,24.01,18+l),(x+s*(j-1.5)*.51,21.33,18.42+l),(x,20.46,17.89+l)],[.69,.52,.36],[bonegrey,'6d6960','b1ad9c'])
 chain(hand,'thumb',[(s*7.17,26.19,17.31),(s*5.67,24.49,18.58),(s*5.39,22.86,19.8)],[.8,.63],[bonegrey,'aba695'])
 for j in range(5):
  x=s*(6.46+j*1.12)
  flap=bone('rag_'+side+str(j),hand,(x,30,9))
  chain(flap,'rag',[(x,31.1,10.73),(x+s*.47,25.46,7.1),(x-s*.76,20.32+j%3,3.12),(x+s*.54,14.32+j*1.24,-.71)],[1.74,1.13,.61],[mid,char,black])
 for i in range(4):
  x=s*(5.71+i*.91)
  stream=bone('train'+side+str(i),body,(x,50,-1))
  chain(stream,'rag',[(x,50,-1),(x*1.17,43.43,-5.82),(x*1.27,34+i*1.36,-9),(x*1.39,31.24+i,-15.31),(x*1.69,24.74+i*1.56,-19.3-i*1.37)],[1.76,1.32,1.01,.52],[char,mid,char,black])
  rod(arm,'rag',(x,47.72,1),(x+s*1.97,35.33-i*1.64,-1.3-i*.52),1.12,1.41,mid if i%2==0 else black)
 chain(hood,'rim',[(s*1.68,61.84,6.43),(s*3.61,60.13,5.7),(s*4.93,55.09,4.88),(s*5.11,50.12,3.56)],[1.34,1.47,.91],[mid,char,mid])
 chain(hood,'drape',[(s*4.39,54.13,6.86),(s*3.25,49.67,5.72),(-s*2.37,46,4.12),(-s*4.62,43.48,3.17)],[1.67,1.52,.83],[black,char,mid])
# Unequal ribbons, three moving joints from shoulder to frayed hem.
random.seed(71)
for i in range(19):
 a=tau*i/19;x=4.83*cos(a);z=3.89*sin(a)-.72
 start=(x*1.28,48.9,z);waist=(x*.84,33,z*.93-.41)
 knee=(x*1.34,19.5+2.12*sin(i*4.8),z*1.38-3)
 length=random.uniform(4,12.44);u=x*1.81;v=z*1.39-9.1
 p=bone('pleat'+str(i),body,start);q=bone('hem'+str(i),p,waist);r=bone('wisp'+str(i),q,knee)
 c=[char,'1d1f21','131519','26272b','111217'][i%5]
 rod(p,'rag',start,waist,2.21,1.58,c)
 rod(q,'rag',waist,knee,2.04,1.59,c)
 chain(r,'rag',[knee,(u,length+5.02,v),(u*.89,length+1.99,v-4.11),(u*1.18,length+.34,v-random.uniform(7,13.81))],[1.74,1.09,.52],[c,char,black])
 if i%2==0:rod(r,'fray',knee,(u+.79,length+2.8,v-7.01),.52,.4,mid)
actions={'drift':5,'hunt':2.5,'drain':3.5}
def pose(kind,t):
 a=t*tau;v,k=animate();f=kind=='hunt';p=pulse(t,.07,.38,.69,.96)*(kind=='drain')
 k(body,0,4.51+1.15*sin(a)+1.9*p,4*p,'position');k(body,15*f+9*p+1.32*sin(a),4*sin(a),2*cos(a))
 k(hood,9+6*cos(a)-18*p-6*f,10*sin(a),5*sin(a))
 for s,side in both:
  k('sleeve_'+side,-10*sin(a+s)-21*f-39*p-(10+9*sin(a))*(s==1),-s*7*p,s*(5+5*sin(a)+8*p))
  k('wrist_'+side,7*cos(a+s)-14*p-11*f,s*(6+6*sin(a)),s*8*sin(a))
  for i in range(4):k("train"+side+str(i),14*sin(a+i*.33)+19*f,12*cos(a+i*.41),s*6*sin(2*a+i*.48))
  for j in range(5):k('rag_'+side+str(j),-5+9*sin(a+j*.4)+35*p+13*f,11*sin(a+.49*j),4*sin(2*a+j))
 for i in range(19):
  b=a+i*.67
  k('pleat'+str(i),3*sin(b)+9*f,0,3*cos(b))
  k('hem'+str(i),6*sin(b-.92)+12*f+6*p,9*cos(b),5*cos(b-1.01))
  k('wisp'+str(i),10*sin(b-1.91)+4*sin(2*b)+9*f,18*cos(b-1.54),8*sin(b-.71))
 return v

