atlas=Image.new('RGBA',(S,S));emission=Image.new('RGB',(S,S))
for (i,d),(x,y,X,Y) in uv.items():
 key,o,siz,col,em=boxes[i];rgb=bytes.fromhex(col)
 o['faces'][d]=dict(uv=[x,y,X,Y],texture=0)
 grain=o['name']=='grain';fur=o['name'] in ['shag','plume','rag','bristle']
 for u in range(x,X):
  shift=random.randint(-12,10) if grain or fur else 0
  for v in range(y,Y):
   if random.random()<.15:shift=round(shift*.55)+random.randrange(-4,5)
   val={'up':6,'down':-11}.get(d,0)+random.randrange(-6,6)+shift
   if Y-y>3:val+=round(5-10*(v-y)/(Y-y-1))+(11 if v==y else -5 if v==Y-1 else 0)
   if o['name']=='pages' and (v-y)%3==1:val-=23
   if fur and (v>Y-3 or u==x):val+=8
   atlas.putpixel((u,v),tuple(max(0,min(255,a+val)) for a in rgb)+(255,))
 if em:emission.paste(tuple(round(a*em) for a in rgb),(x,y,X,Y))
 for img in [atlas,emission]:
  for xi in range(x,X):
   for yi,yj in [(y-1,y),(Y,Y-1)]:img.putpixel((xi,yi),img.getpixel((xi,yj)))
  for yi in range(y-1,Y+1):
   for xi,xj in [(x-1,x),(X,X-1)]:img.putpixel((xi,yi),img.getpixel((xj,yi)))
