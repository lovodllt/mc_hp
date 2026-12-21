# Full-length everyday robes, in subdued plain cloth. No school insignia.
coat,lining,shade,edge={
 'apothecary':('183a32','275347','132629','46705b'),
 'librarian':('362337','52344d','251b2c','78516a'),
 'watch':('151926','282d40','0f1220','41455c')
}[asset]
brown='603629';boot='35232c';leather='86472e';seam='33212b';cream='ffdfab'
skin2=mixcol(skin,.8)
body=bone('body',root,(0,11.8,0))
head=bone('head',body,(0,23.7,0))
box(body,'robe',(0,17.96,0),(8.28,12.53,5.02),coat)
box(body,'long robe',(0,9.68,0),(8.99,9.41,5.76),coat)
box(body,'long robe',(0,4.35,0),(9.81,5.21,6.19),coat)
box(body,'standing collar',(0,23.8,-.85),(8.65,2.17,4.58),lining)
box(body,'neckline',(0,23.79,2.28),(3.24,1.47,.67),ivory if books else shade)
box(body,'gather',(0,14.11,0),(8.97,.66,5.89),shade)
# The outer folds swing less than the feet beneath the hem.
for s,side in both:
 leg=bone('leg_'+side,body,(2*s,12,0));shoe=bone('boot_'+side,leg,(2*s,2,0))
 fold=bone('drape_'+side,body,(s*2.21,14,0))
 x=s*2
 box(leg,'trousers',(x,8.38,0),(3.55,7.58,3.59),shade)
 box(leg,'boot shaft',(x,4.08,0),(3.59,4.71,3.86),boot)
 box(shoe,'toe',(x,1.4,.45),(3.85,2.04,5.02),boot)
 box(shoe,'sole',(x,.31,.48),(3.91,.62,5.09),black)
 box(fold,'skirt',(s*2.65,7.82,.13),(5.14,12.41,6.32),coat,(0,0,s*6))
 box(fold,'pleat',(s*3.57,7.99,.63),(1.31,12.29,6.31),lining,(0,0,s*8))
 box(fold,'pleat',(s*1.42,7.94,.67),(1.36,12.37,5.84),coat,(0,0,s*3))
 box(fold,'robe edge',(s*.56,7.98,3.43),(.84,12.25,.46),lining,(0,0,s*2.8))
 box(fold,'lining',(s*4.64,7.83,-.38),(1.37,12.48,6.35),shade,(0,0,s*6))
 # Quiet fabric-on-fabric details along the opening
 rod(body,'collar',(s*3.22,24.22,2.52),(s*.42,21.48,2.97),1.27,.81,lining)
 rod(body,'placket',(s*.41,21.54,2.83),(s*.49,14.24,2.93),.78,.49,lining)
 rod(body,'seam',(s*3.74,21.5,2.46),(s*2.86,14.56,2.74),.76,.51,shade)
 arm=bone('arm_'+side,body,(s*5.62,22.13,0))
 elbow=bone('elbow_'+side,arm,(s*5.68,16.85,0))
 hold=bone('hold_'+side,elbow,(s*5.68,12.63,.78))
 x=s*5.66
 box(arm,'sleeve',(x,19.88,0),(3.86,6.62,4.81),coat)
 box(arm,'shoulder',(x,22.36,0),(3.96,2.35,4.91),coat,(0,0,-s*12))
 box(elbow,'sleeve',(x,15.34,-.41),(4.22,4.48,5.64),coat)
 box(elbow,'bell',(x,13.98,-1.11),(4.71,2.74,7.11),coat)
 box(elbow,'sleeve fold',(x,13.74,-3.01),(4.62,5.23,3.18),shade,(21,0,0))
 box(elbow,'cuff',(x,12.88,-1.15),(4.79,.63,7.13),lining)
 box(elbow,'hand',(x,12.29,.52),(2.82,2.63,2.97),brown if night else skin)
 box(elbow,'thumb',(x-s*1.27,12.61,1.37),(.9,1.47,1.46),leather if night else skin)
 if night or books:
  box(body,'cloak',(s*2.59,12.94,-4.31),(5.53,21.94,1.57),shade,(7,0,s*3))
  box(body,'cloak fold',(s*4.52,13.49,-3.86),(2.14,21.01,1.43),coat,(8,0,s*6))
  box(body,'mantle',(s*3,22.46,-1),(5.71,3.12,7.31),lining,(0,0,-s*15))
  box(arm,'mantle',(s*5.86,21.58,-.16),(4.77,3.97,6.06),lining,(0,0,s*13))
  rod(body,'mantle edge',(s*6.68,20.46,2.89),(s*.73,22.84,3.29),.64,.64,edge)
box(body,'fastening',(0,22.29,3.44),(1.08,1.08,.41),'b2905e',(0,0,45))
if books:
 for j in range(4):box(body,'button',(0,20.57-j*1.56,3.21),(.37,.37,.35),'ab8761')
else:
 # Two unrelated, battered felt profiles.
 felt=coat if potion else shade
 brim=13.69 if potion else 12.25
 box(head,'brim',(0,31.32,-.19),(brim,.77,11.54),felt,(0,0,3 if potion else -2))
 for s,_ in both:box(head,'brim edge',(s*brim*.51,31.59,-.21),(1.39,.64,8.08),felt,(0,0,s*14))
 for x,y,d,h,z,r in [(0,32.74,8.38,2.76,8.36,0),(.18,34.89,6.67,2.51,6.58,-7),(.73,36.69,5.08,2.33,4.99,-15),(1.77,38.26,3.47,1.89,3.56,-24),(3.16,39.36,2.16,1.45,2.06,-12),(4.62,39.61,1.46,.9,1.14,6)]:
  box(head,'felt',((1 if potion else -1)*x,y-(.15*(y-32) if potion else 0),0),(d,h,z),felt,(0,0,r*(1 if potion else -1)))
 box(head,'hat band',(0,32.54,0),(8.64,1.22,8.61),shade if potion else lining)
 if potion:
  rod(head,'herb stem',(3.16,32.29,4.48),(5.01,35.72,4.28),.29,.33,'83734a')
  for i in range(3):box(head,'leaf',(3.74+i*.6,33.41+i*.83,4.4),(1.45,.63,.44),'819852',(0,0,(-1)**i*28))
