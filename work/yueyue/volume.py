# X and Y form the sketch, Z is the full depth of the puddle.
cells={}
def fill(x,y,z,key):cells.setdefault((x,y,z),key)
# Squat dome with a broad, irregular contact patch. 14 slices, 0.75 units each.
for y,r in enumerate([10.75,10.58,10.31,10.08,9.93,9.8,9.64,9.42,9.12,8.55,7.75,6.66,5.25,3.2]):
 for x in range(-14,8):
  u=x+3.5
  if abs(u)>=r:continue
  zm=round(2*(r**2.14-abs(u)**2.14)**(1/2.14))
  zp=zm
  if 5<=y<=9 and 2<abs(u)<6:zp=17
  if 3<=y<=6 and abs(u)<=2:zp=20
  for z in range(-zm,zp):fill(x,y,z,'jelly')
for j in range(9):
 a=j*tau/9
 cx=-3+sin(a)*9.08;cz=cos(a)*9.18
 for y,r in enumerate([3.43,3.44,2.97,2.0]):
  for x in range(-16,10):
   for z in range(-26,26):
    if y>=3 and abs(x+3.5)<3 and z>=18:continue
    if (x+.5-cx)**2+((z+.5)*.5-cz)**2<(r+.25*sin(j*5))**2:fill(x,y,z,'jelly')
