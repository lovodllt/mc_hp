body=bone('shaft',root,(0,11,0));end=bone('brush',body,(0,10,-15))
c=woods[wood];shade=lambda f:mixcol(c,f)
for (y,z),(Y,Z),d in zip([(9,-17),(10,-8),(10,6),(11,16),(13,21)],[(10,-8),(10,6),(11,16),(13,21),(13.45,26.23)],[2.46,2.2,1.92,1.69,1.41]):
 rod(body,'grain',(0,y,z),(0,Y,Z),d,d,c)
for z,y,d in [(-16,9.1,5.55),(-13,9.5,4.82),(-10,9.83,2.81),(8,10.33,2.44),(17,11.45,2.31),(25.9,13.46,2.05)]:
 box(body,'ferrule',(0,y,z),(d,d,.82),gold,(-6,0,0))
 box(body,'trim',(0,y,z+.46),(d*.94,d*.94,.19),lit,(-6,0,0))
box(body,'grip',(0,12.18,18.98),(2.14,2.14,4.27),shade(.65),(-21,0,0))
for z in range(18,21):box(body,'grip wrap',(0,12.16+(z-19)*.38,z),(2.28,2.28,.24),brass,(-21,0,0))
box(body,'pommel',(0,13.58,26.55),(1.25,1.28,.7),ice,(0,0,45),.8)
box(body,'leather seat',(0,11.31,-2.73),(4.29,1.11,7.35),hide)
box(body,'saddle trim',(0,10.87,-2.8),(4.37,.32,7.51),brass)
for s,_ in both:
 chain(body,'footrest',[(0,10,5),(s*2.41,8.7,5),(s*3.4,4.68,7),(s*6.71,4.68,7)],[.65,.55,.77],[brass,gold,brass])
 box(body,'step',(s*5.23,4.78,7),(3.04,.64,1.76),mid)
random.seed(58)
for i in range(34):
 a=i*2.4;r=1+3.63*(i/34)**.54;f=random.uniform(.76,1.22)
 x=cos(a)*r;y=sin(a)*r*.85
 C=shade(f*.74);z=-29+random.uniform(-3.53,2.9)
 chain(end,'bristle',[(x*.35,9.39+y*.39,-12.7),(x*.77,8.65+y*.71,-19.9),(x,8.43+y,-24.84),(x*1.11,9.38+y+random.random()*2,z)],[1.27,1.27,.74],[C,C,shade(f)])
for j in [-1,1]:
 box(end,'band',(0,9.03,-18+j*.57),(7,6.75,.69),gold if j>0 else brass,(-6,0,0))
 box(end,'rune',(j*3.55,9.03,-18),(.44,1.64,1.64),ice,(45,0,0),.58)
bone('rider_mount',body,(0,11.92,-2.59));anchors={'seat':'rider_mount','wood':wood,'color':'#'+c}
actions={'hover':3,'sprint':2,'bank':3}
def pose(kind,t):
 a=t*tau;v,k=animate();rush=(kind=='sprint')*pulse(t,0,.29,.72,1);bank=kind=='bank'
 k(body,0,1.15*sin(a)+2*rush+bank*2.11,2*sin(a)*rush,'position')
 k(body,2.61*sin(a+.31)+6*rush-9*bank*cos(a),8*bank*sin(a),(26 if bank else 4)*sin(a))
 k(end,4*sin(a-.83)+1.6*rush*sin(6*a),4*sin(2*a),-5*sin(a))
 return v

