for s,side in [(1,"l"),(-1,"r")]:
 for fore in [True,False]:
  key=('fore_' if fore else 'hind_')+side
  x=s*(3.95 if fore else 3.85)
  P=[(24.8,9.7),(16.4,8.23),(9.84,10.44),(2.52,9.94)] if fore else [(24.36,-10.9),(16.81,-7.56),(9.73,-13.3),(2.52,-11.71)]
  U,V,W,H=[(x,*v) for v in P]
  thigh=bone(key+'_upper',body,U);shin=bone(key+'_middle',thigh,V);foot=bone(key+'_cannon',shin,W);hoof=bone(key+'_hoof',foot,H)
  legs[key]=(P,fore,s,[thigh,shin,foot,hoof])
  rod(thigh,'upper limb',U,V,2.54 if fore else 3.03,3.01 if fore else 4.01,char)
  box(thigh,'cap',(x,U[1]+.25,U[2]+.19),(3.09 if fore else 3.34,6.21,4.44 if fore else 4.8),mid,(19 if fore else -24,0,0))
  chain(thigh,'blade',[(x+s*1.12,U[1]+3.58,U[2]-1.62,.92,1.4),(x+s*1.73,U[1]-.24,U[2]+.12,.62,.81),(x+s*1.22,V[1],V[2])],[rim,'414b62'])
  box(shin,'elbow',V,(2.61,2.34,2.87),mid,(19 if fore else -18,0,0))
  rod(shin,'shank',V,W,1.55,1.89,char)
  rod(shin,'tendon',(x+s*.8,V[1],V[2]),(x+s*.81,W[1],W[2]),.49,.66,rim)
  box(foot,'knee',W,(2.18,2.06,2.56),mid,(-18 if fore else 25,0,0))
  rod(foot,'cannon',W,H,1.3,1.55,char)
  rod(foot,'tendon',(x+s*.64,W[1],W[2]),(x+s*.67,H[1],H[2]),.33,.53,rim)
  J=V if fore else W
  chain(shin if fore else foot,'spur',[(x,J[1]-.35,J[2]-.59,1.41,1.13),(x,J[1]+.41,J[2]-1.84,.51,.46),(x,J[1]+1.68,J[2]-2.71)],[mid,rim])
  box(hoof,'fetlock',(x,2.31,H[2]-.04),(2.02,1.86,2.19),mid,(15,0,0))
  for i in [-1,1]:
   box(hoof,'split hoof',(x+i*.686,1.15,H[2]+.47),(1.24,1.57,3.13),black,(12,0,0))
   box(hoof,'toe',(x+i*.691,.38,H[2]+.67),(1.26,.76,3.52),char)
   rod(hoof,'hoof wall',(x+i*1.18,1.82,H[2]+.46),(x+i*1.19,.57,H[2]+2.27),.31,.43,rim)
# Whiplike, articulated tail
points=[(26.82,-14.7),(24.78,-19.05),(20.38,-21.68),(15.27,-22.06),(10.71,-23.39),(7.74,-25.79),(6.53,-28.89),(6.91,-31.49),(8.12,-33.76)]
prev=body
for i,((y,z),(yy,zz)) in enumerate(zip(points,points[1:])):
 t=bone('tail_'+str(i),prev,(0,y,z));prev=t
 d=[2.71,2.11,1.71,1.28,1.06,.89,1.03,1.09][i]
 rod(t,'tail',(0,y,z),(0,yy,zz),d,d,char)
 box(t,'caudal plate',(0,y,z),(d*1.12,d*1.21,d*1.18),mid,(degrees(atan2(z-zz,y-yy)),0,0))
 if i<2:
  chain(t,'tail spine',[(0,y,z-.38,.83,1.17),(0,y+.33,z-1.57,.38,.33),(0,y+1.54,z-2.42)],[mid,rim])
 if i==7:
  chain(t,'tail crest',[(0,y-.15,z+.84,1.42,1.63),(0,yy+.12,zz-1.14,1.07,1.35),(0,yy+2.47,zz-3.47,.67,.77),(0,yy+4.62,zz-4.42)],[char,mid,rim])
  for s in [-1,1]:
   chain(t,'plume',[(s*.29,y,z+.04,.84,1.13),(s*.59,yy-.74,zz-.91,.66,.81),(s*.41,yy+.55,zz-3.76,.38,.46),(s*.29,yy+1.61,zz-4.81)],[black,char,mid])
  rod(t,'tuft',(0,y+.2,z+.7),(0,yy+2.46,zz-.98),.82,.81,mid)


