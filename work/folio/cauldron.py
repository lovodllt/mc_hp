# Circular voxels, with runs merged only along X. Inner radius keeps the bowl hollow.
black='0c0e13';char='16181c';mid='202227'
shell=bone('iron',root,(0,0,0))
def disk(node,y,h,r,inside,color,em=0):
 for j in range(-8,8):
  z=j+.5;cells=[i for i in range(-8,8) if inside**2<=(i+.5)**2+z*z<=r*r]
  while cells:
   first=last=cells.pop(0)
   while cells and cells[0]==last+1:last=cells.pop(0)
   box(node,'course',((first+last+1)/2,y+h/2,z),(last-first+1,h,1),color,(0,0,0),em)
for y,h,r,i,c in [(1,1,4.6,0,char),(2,1,5.84,0,mid),(3,1,6.81,4.91,char),(4,1,7.5,5.94,mid),(5,2,7.99,6.69,'1a1c21'),(7,1,7.99,6.69,'202227'),(8,1,7.5,6.34,mid),(9,1,6.81,5.65,'1e2024'),(10,1,5.95,4.65,black),(11,1,6.74,4.87,black),(12,1,6.74,4.87,'292b30')]:
 disk(shell,y,h,r,i,c)
for s,_ in both:
 for f,_ in both:
  box(shell,'foot',(s*3.53,1.38,f*3.53),(2,2.76,2),char)
  box(shell,'sabot',(s*3.53,.4,f*3.53),(2.3,.8,2.3),char)
 for j in [-1,1]:box(shell,'handle',(s*7,10.19,2*j),(1.98,.84,.82),mid)
 box(shell,'handle',(s*7.59,10.19,0),(.82,.84,4),mid)


liquid=bone('potion',root,(0,11.34,0))
disk(liquid,10.46,1.1,4.83,0,'167667',.42)
for i in range(16):
 a=i*2.4;r=2.04+sin(i)*1.63
 box(liquid,'foam',(r*cos(a),11.59,r*sin(a)),(.9,.08,.42),'57cfa2',(0,0,0),.58)
for i in range(7):
 a=i*2.4;t=bone('bubble'+str(i),liquid,(2.97*cos(a),11.54,2.97*sin(a)))
 box(t,'bubble',bones[t][0]['origin'],(.74,.74,.74),ice,(0,0,0),.72)
actions={'brew':2,'simmer':3}
anchors={'placement':[1,1,1],'surface':'potion'}
def pose(kind,t):
 v,k=animate();p=kind=='brew'
 k(liquid,0,.135*sin(t*tau*2),0,'position')
 for i in range(7):
  u=(t*(2 if p else 1)+i*.389)%1;d=(.66+.3*sin(i))*sin(pi*u)**1.2+.001
  k('bubble'+str(i),.32*sin(tau*u),u*(3.74 if p else 1.24),0,'position')
  k('bubble'+str(i),d,d,d,'scale')
 return v


