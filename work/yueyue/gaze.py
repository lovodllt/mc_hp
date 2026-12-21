def gaze(u,f,kind,blink,angle,ramp,bump,put):
 # Angles drive both pupils. Their pivots sit 3.45 units behind the pupil plane.
 def hold(a,b,c,d):return ramp(a,b,u)-ramp(c,d,u)
 gx=.27*math.sin(f);gy=.21*math.sin(2*f)
 if kind=='look':
  gx=-hold(.04,.105,.26,.345)+hold(.26,.345,.49,.58)-.36*hold(.68,.74,.85,.94)
  gy=.89*hold(.43,.55,.65,.74)-.96*hold(.67,.77,.86,.94)
  blink=1-.92*max(bump(.301,.015),bump(.91,.019))
  put('jelly','rotation',0,-8*hold(.095,.195,.31,.425)+8*hold(.31,.425,.565,.7),angle)
 elif kind=='wriggle':gx=-.85*math.sin(f+.4);gy=.24*math.sin(f*2)
 elif kind=='bounce':gy=.84*hold(.04,.155,.4,.62)-.75*hold(.4,.62,.81,.95)
 else:gx+=.7*hold(.24,.31,.48,.56);gy+=.43*hold(.24,.31,.48,.56)
 for eye in ['left','right']:
  put(eye,'scale',1,blink,1)
  put('pupil_'+eye,'rotation',-4.6*gy,6.7*gx,0)
