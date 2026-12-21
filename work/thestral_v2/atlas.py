from PIL import ImageDraw
atlas=Image.new('RGBA',(S,S));emission=Image.new('RGB',(S,S))
def tint(rgb,delta):return tuple(max(0,min(255,round(c+delta))) for c in rgb)
for (i,d),(x,y,x2,y2) in uv.items():
 key,o,siz,col,em=boxes[i];rgb=bytes.fromhex(col)
 o['faces'][d]=dict(uv=[x,y,x2,y2],texture=0)
 if i in wingmap:
  if d not in ['up','down']:continue
  if d=='down':o['faces'][d]['uv']=[x,y2,x2,y]
  s,x0,x1,z0,z1,edge=wingmap[i]
  mask=Image.new('L',(x2-x,y2-y))
  px=lambda a,b:((a-x0 if s>0 else x1-a)*3,(b-z0)*3)
  ImageDraw.Draw(mask).polygon([px(a,b) for a,b in edge],fill=255)
  for u in range(mask.width):
   for v in range(mask.height):
    if not mask.getpixel((u,v)):continue
    X=x0+(u+.5)/3 if s>0 else x1-(u+.5)/3;Z=z0+(v+.5)/3
    ang=atan2(max(0,7-Z),X-18)
    rays=[-.03,.12,.74,1.053,1.30,1.57,2.48,pi]
    j=max(k for k in range(len(rays)-1) if ang>=rays[k])
    f=clamp((ang-rays[j])/(rays[j+1]-rays[j]))
    gleam=sin(pi*f)**.8
    val=round(5*gleam)*3+round((7-Z)/5)*3+random.randint(-2,2)
    val+=3 if int(f*18) in (4,12,14) else 0
    if not mask.getpixel((u,max(0,v-2))):val+=17
    atlas.putpixel((x+u,y+v),(*tint((20+round((7-Z)*.47),17,33),val),255))
 else:
  for u in range(x,x2):
   for v in range(y,y2):
    delta={'up':6,'down':-6,'south':2}.get(d,0)+random.randrange(-3,4)
    if not em and y2-y>=4:delta+=round(3*(1-2*(v-y)/(y2-y-1)))*2
    if v==y and y2-y>3:delta+=7
    if v==y2-1 and y2-y>3:delta-=6
    if col==gold or col==bright:delta+=6*int((u-x)%4==0)
    atlas.putpixel((u,v),(*tint(rgb,delta),255))
  if em:emission.paste(tuple(int(cc*em) for cc in rgb),(x,y,x2,y2))
 for img in [atlas,emission]:
  for xi in range(x,x2):
   for yi,yj in [(y-1,y),(y2,y2-1)]:img.putpixel((xi,yi),img.getpixel((xi,yj)))
  for yi in range(y-1,y2+1):
   for xi,xj in [(x-1,x),(x2,x2-1)]:img.putpixel((xi,yi),img.getpixel((xj,yi)))




