# Reusable village occupations. +X is the character's anatomical left.
potion=asset=='apothecary';books=asset=='librarian';night=asset=='watch'
coat,lining,trim,shirt,skin,hair,locks,iris={
'apothecary':('245044','456b55','e1ad62','e6c598','cf805a','672727','9d4628','2c8068'),
'librarian':('692939','933f40','cf9543','efe2b9','915138','342937','988379','854422'),
'watch':('21304d','35446a','bf8f51','783044','e2a17c','4b3541','6a4852','537096')
}[asset]
exec((w/'robes.py').read_text('utf-8-sig'))
# Faces have shallow pixel relief, so the silhouettes stay clean from the side.
box(head,'face',(0,27.82,0),(7.94,7.98,7.4),skin)
box(head,'hair',(0,31.53,-.25),(8.45,2.35,8.16),hair)
box(head,'hair',(0,28.36,-3.38),(8.24,6.93,1.64),hair)
box(head,'nose',(0,26.42,3.91),(1.05,1.06,.84),skin2)
box(head,'mouth',(0,25.23,3.77),(1.75,.35,.19),'71352f' if not books else '492824')
for s,side in both:
 x=s*2.06
 box(head,'ear',(s*4.01,27.12,-.06),(1.03,1.87,1.62),skin)
 eye=bone('blink_'+side,head,(x,28.05,3.72))
 box(eye,'eye',(x,27.49,3.77),(1.99,1.22,.25),'f4dbb9')
 box(eye,'iris',(x-s*.12,27.48,3.94),(1.07,1.21,.12),iris)
 box(eye,'pupil',(x-s*.2,27.57,4.07),(.61,1.05,.17),deep)
 box(eye,'highlight',(x-.36,27.91,4.21),(.36,.36,.18),'fff2d3')
 box(head,'brow',(x,28.91,3.89),(2.18,.43,.36),hair,(0,0,s*(9 if night else -4)))
 box(head,'lash',(x,28.12,4.09),(2.11,.25,.21),seam)
 box(head,'sideburn',(s*3.97,29.42,.72),(1.09,4.38,4.86),hair)
 if not books:
  box(head,'blush',(s*2.69,26.39,3.77),(1.49,.43,.17),'ba6350')
  box(head,'ear stud',(s*4.27,26.37,.91),(.53,.81,.51),gold)
for i in range(5):
 x=(i-2)*1.58;h=1.17+.45*((i*3)%4)
 box(head,'fringe',(x,30.93,3.63),(1.79,h,1.22),locks if i%3==0 else hair,(0,0,12))
if potion:
 for s,_ in both:
  for j in range(3):box(head,'freckle',(s*(1.94+.56*j),26.32+.33*(j%2),3.91),(.24,.23,.13),'82402c')
 for j in range(5):
  box(head,'braid',(-4.31-.31*(j%2),27.73-1.59*j,2.14+.63*j),(1.89,2.16,1.94),locks if j%2 else hair,(0,0,(-1)**j*26))
 box(head,'ribbon',(-4.1,21.03,4.71),(1.98,.68,1.96),trim)
 for y,d,h,c0 in [(11.52,3.35,2.43,'236364'),(12.42,3.5,.99,'39a6a0'),(13.22,2.58,.81,'87cec0'),(14.19,1.31,1.31,'a8dfc6'),(14.81,1.84,.44,lit),(15.37,1.27,.71,leather)]:
  box('hold_l','vial',(5.66,y,3.28),(d,h,d),c0,(0,0,0),.22 if d>3 else 0)
 box('hold_l','glass glint',(6.52,12.02,5.06),(.43,1.29,.21),ivory)
elif books:
 for s,_ in both:
  x=s*2.04
  for j in [-1,1]:
   box(head,'frame',(x+j*1.38,27.43,4.34),(.23,2.22,.27),trim)
   box(head,'frame',(x,27.43+1.07*j,4.34),(2.7,.22,.27),trim)
  box(head,'beard',(s*2.96,25.27,3.47),(1.68,2.09,1.34),locks)
  box(head,'whisker',(s*1.21,25.64,4.16),(2.31,.73,.79),'c0ad97',(0,0,-s*9))
  box(head,'grey lock',(s*3.98,28.01,2.46),(.96,3.58,1.44),locks)
 box(head,'bridge',(0,27.44,4.34),(1.35,.24,.23),trim)
 box(head,'beard',(0,24.34,3.91),(5.23,1.78,1.47),locks)
 box(head,'beard tip',(0,23.64,4.17),(3.09,1.33,1.46),'b0a194')
 for j,color in enumerate(['274552','a35632']):
  y=12.48+1.72*j
  for sg in [-1,1]:box('hold_l','book cover',(5.01,y+.69*sg,3.05),(5.35,.27,4.19),color)
  box('hold_l','pages',(5.01,y,3.05),(4.94,1.19,3.91),ivory)
  box('hold_l','spine',(7.58,y,3.05),(.48,1.61,4.23),color)
  for z in [1.87,4.21]:box('hold_l','gold leaf',(7.87,y,z),(.17,1.51,.24),gold)
else:
 for s,side in both:
  box('hold_l','loop',(5.66+s*1.43,11.51,3.71),(.27,2.52,.27),brass)
  for j in [-1,1]:box('hold_l','rail',(5.66+s*1.56,8.11,3.71+j*1.56),(.34,3.73,.34),brown)
 box('hold_l','handle',(5.66,12.62,3.71),(3.07,.36,.35),gold)
 for y in [6.16,10.06]:box('hold_l','lamp cap',(5.66,y,3.71),(3.81,.56,3.81),brass)
 box('hold_l','flame',(5.66,8.09,3.71),(2.91,3.53,2.91),'ffb73c',(0,0,0),.88)
 box('hold_l','wick',(5.66,8.11,4.61),(1.28,2.13,.16),'fff2ae',(0,0,0),1)
 chain('hold_r','wand',[(-5.63,11.93,1.26),(-5.93,13.61,5.01),(-6.8,16.51,11.73)],[.74,.41],[brown,brass])
 box('hold_r','ring',(-5.93,13.61,5.01),(.87,.77,.84),gold)
anchors={'left':'hold_l','right':'hold_r'}
actions={'idle':4,'walk':1,'greet':2.5,('inspect' if potion else 'offer' if books else 'raise'):3}
def pose(kind,t):
 a=t*tau;v,k=animate();walk=kind=='walk'
 greet=pulse(t,.07,.29,.67,.94)*(kind=='greet')
 work=pulse(t,.07,.38,.71,.96)*(kind in ['inspect','offer','raise'])
 stride=23*sin(a)*walk
 k(body,0,-10*(1-cos(radians(stride))),0,'position')
 k(head,2*sin(a)+work*(12 if not night else -3)+greet*9,7*sin(a)+work*(28 if potion else -14 if night else 0),work*4)
 for s,side in both:
  swing=s*stride
  k('drape_'+side,.69*swing+1.1*sin(a+s))
  k('leg_'+side,swing);k('boot_'+side,-swing)
  k('leg_'+side,0,.98*max(0,s*cos(a))**2*walk,0,'position')
  k('blink_'+side,1,1-.98*max(0,cos(2*a+.91))**124,1,'scale')
  if s==1:
   A=-9-(20 if books else 2)-work*(58 if night else 38 if potion else 31)+1.45*sin(a)-swing*.19
   B=(-46 if books else -18)-work*(45 if potion else -17 if books else 38)
   k('arm_l',A,0,5+work*4);k('elbow_l',B)
   k('hold_l',-A-B+work*(13*sin(2*a) if potion else 0),0,-5-work*4)
  else:
   k('arm_r',-swing*.73-5-greet*51,0,-5-greet*47)
   k('elbow_r',-7-greet*73,0,greet*17*sin(3*a))
 return v


