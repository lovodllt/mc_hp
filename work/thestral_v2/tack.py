# Optional tack, separate rider anchor
saddle=bone('saddle',body,(0,29.24,-1))
box(saddle,'blanket',(0,29.28,-1.25),(10.49,.79,11.4),red)
box(saddle,'seat',(0,30.03,-1.34),(9.45,1.11,9.51),leather)
box(saddle,'cantle',(0,30.96,-5.91),(9.4,2.89,1.49),hide,(-14,0,0))
box(saddle,'pommel',(0,30.76,3.17),(7.56,2.05,1.57),hide,(12,0,0))
box(saddle,'seat pad',(0,30.6,-1.38),(7.72,.48,7.01),black)
for s,side in [(1,'l'),(-1,'r')]:
 box(saddle,'cloth',(s*5.06,27.44,-1.02),(.59,4.72,10.91),red)
 box(saddle,'binding',(s*5.36,25.31,-1.02),(.24,.44,10.96),gold)
 box(saddle,'flap',(s*5.47,27.07,-1.1),(.49,5.26,5.87),leather)
 box(saddle,'stud',(s*5.81,28.16,-1.2),(.27,1.11,1.11),bright,(45,0,0))
 box(saddle,'girth',(s*4.99,23.39,1.91),(.48,4.71,1.36),hide)
 stir=bone('stirrup_'+side,saddle,(s*6.08,26.19,.39))
 box(stir,'stirrup leather',(s*6.08,22.42,.4),(.42,7.91,.88),leather)
 for v in [-1,1]:rod(stir,'stirrup bow',(s*6.08,18.76,.4),(s*6.08,16.63,.4+v*1.43),.32,.34,gold)
 box(stir,'tread',(s*6.08,16.62,.4),(.82,.36,3.12),bright)
box(saddle,'girth',(0,21.16,1.91),(10.46,.61,1.34),hide)
# Hidden locator cubes are intentionally not used. Empty group stays animatable.
seat=bone('rider_mount',body,(0,30.87,-1.31))




