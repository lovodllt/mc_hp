for side,x in [('left',-7),('right',1)]:
 eye='pupil_'+side
 for row,width in enumerate([4,6,8,8,8,8,8,8,6,4]):
  y=5.72+(4.5-row)*.348
  edge='552437' if row<6 else '924728'
  slab(side,'rim',[x,y,8.51],[width*.43,.352,.115],edge,only=['south','east','west','up','down'])
  if row in (0,9):continue
  width2=[0,5,6,7,7,7,7,6,5,0][row]
  pixel(side,x,y,8.585,width2*.44,.379,'fff4ce' if row>=3 else 'efdaac','ffdfaf','sclera')
 for row,width in enumerate([3,5,6,6,6,6,5,3]):
  y=5.72+(3.5-row)*.316
  c=['482632','2c1b30','23172b','29182d','301b2a','452030','7c3a23','b96024'][row]
  pixel(eye,x,y,8.875,width*.385,.322,c,'000000','iris')
 pixel(eye,x-.4,6.21,8.90,.68,.68,'fffef5','ffffff')
 pixel(eye,x+.49,5.39,8.91,.33,.33,'fff5ce','fff8ea')
 pixel(eye,x+.03,4.94,8.91,.69,.139,'ffc579','e9772b')
 for s in [-1,1]:
  pixel('face',x+(1 if x>0 else -1)*1.33+s*.32,3.89,8.545,.56,.24,'ff8736ff','ff7134','blush')
for row,pat in enumerate(['#.....#.....#','#.....#.....#','.#...#.#...#.','..###...###..']):
 for i,c in enumerate(pat):
  if c=='#':pixel('smile',-3+(i-6)*.29,3.78+(.8-row)*.293,10.055,.32,.332,'562230')
