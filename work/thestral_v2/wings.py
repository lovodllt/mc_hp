wingmap={}
for s,side in [(1,'l'),(-1,'r')]:
 def pt(x,z,h=0):return (s*x,27+h,z)
 wing=bone('wing_'+side,body,pt(5,7))
 arm=bone('arm_'+side,wing,pt(5,7))
 fan=bone('fan_'+side,arm,pt(18,7))
 def web(node,x0,x1,z0,z1,edge):
  wingmap[len(boxes)]=(s,x0,x1,z0,z1,edge)
  box(node,'wing membrane',pt((x0+x1)/2,(z0+z1)/2),(x1-x0,.12,z1-z0),char)
 web(arm,4,18,-10,9,[(4,7),(11,4),(18,7),(18,-7),(14,-5.4),(11,-5),(8,-6.4),(4,-9.5)])
 web(fan,18,55,-21,9,[(18,7),(29,6),(41,-1),(49,-8),(54,-15.8),(49.4,-10.26),(47,-10.03),(45,-11.14),(44,-17.8),(41,-12.17),(38.4,-11.66),(36,-12.6),(34,-20.5),(31.9,-14.46),(29.8,-12.19),(27.6,-12.35),(25,-17.5),(23.3,-10.3),(22,-8.4),(18,-7)])
 def spar(node,path,tone):
  for (x,z,d),(xx,zz,dd) in zip(path,path[1:]):
   rod(node,'spar',pt(x,z),pt(xx,zz),d,d*1.08,tone)
   rod(node,'bone ridge',pt(x,z,d*.43),pt(xx,zz,d*.43),d*.28,d*.5,rim)
   rod(node,'underside ridge',pt(x,z,-d*.44),pt(xx,zz,-d*.44),d*.25,d*.43,'464e64')
   box(node,'knuckle',pt(x,z),(d*1.25,d*1.32,d*1.23),mid)
 spar(arm,[(4,7,2.54),(11,4,1.93),(18,7,1.5)],char)
 spar(fan,[(18,7,1.69),(29,6,1.49),(41,-1,1.09),(49,-8,.74),(54,-15.8,.45)],char)
 for i,(x,z) in enumerate([(44,-17.8),(34,-20.5),(25,-17.5),(18,-7)]):
  a,b=[(35,-4),(28,-6),(22.5,-5),(18,-1)][i]
  spar(fan,[(18,7,.91),(a,b,.65),(x,z,.43)],mid)
  rod(fan,'digit',pt(x,z),pt(x+(x-a)*.12,z-1.73),.42,.41,bonegrey)
 rod(arm,'support',pt(11,4),pt(5,-9.5),.79,.83,mid)
 rod(fan,'thumb',pt(18,6.8),pt(17.05,12.11),1.37,1.28,rim)
 rod(fan,'hook',pt(17.05,12.11),pt(18.37,15.05),.92,1.02,bonegrey)
 rod(fan,'hook point',pt(18.37,15.05),pt(21.32,16.63),.55,.49,bonegrey)




