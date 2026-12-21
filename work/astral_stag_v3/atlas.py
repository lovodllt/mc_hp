# Sorted shelf pack with one texel gutter
random.seed(391)
pack=[]
for i,(key,o,(a,b,c),col,em) in enumerate(boxes):
 for d,h,j in zip(sides,[c,c,a,a,a,a],[b,b,c,c,b,b]):
  pack.append((max(1,round(j*2)),max(1,round(h*2)),i,d))
S=256
while True:
 X=Y=H=0;uv={}
 for h,w0,i,d in sorted(pack,reverse=True):
  if X+w0+2>S:X=0;Y+=H;H=0
  uv[i,d]=[X+1,Y+1,X+w0+1,Y+h+1]
  H=max(H,h+2);X+=w0+2
 if Y+H<=S:break
 S*=2
atlas=Image.new('RGBA',(S,S),(149,210,254,0));emission=Image.new('RGB',(S,S))
for (i,d),(x,y,x2,y2) in uv.items():
 key,o,siz,col,em=boxes[i]
 o['faces'][d]=dict(uv=[x,y,x2,y2],texture=0)
 rgb=bytes.fromhex(col)
 # Uniform surfaces. Preserve the silhouette, muzzle, eyes and antler tips.
 if col in (blue,mid,silver,ivory,light,white,night) and 'eye' not in o['name']:em=max(em,.64)
 opacity={mid:104,blue:100,night:132,silver:144,ivory:161,light:212,white:241,ink:198}.get(col,170)
 if key.startswith('antler'):opacity=max(opacity,193)
 if key=='head':opacity=max(opacity,149)
 atlas.paste((*rgb,opacity),(x,y,x2,y2))
 emission.paste(tuple(int(cc*em) for cc in rgb),(x,y,x2,y2))
 for img in [atlas,emission]:
  for xi in range(x-1,x2+1):
   for yi,yj in [(y-1,y),(y2,y2-1)]:img.putpixel((xi,yi),img.getpixel((min(x2-1,max(xi,x)),yj)))
  for yi in range(y,y2):
   for xi,xj in [(x-1,x),(x2,x2-1)]:img.putpixel((xi,yi),img.getpixel((xj,yi)))
def png(img):
 bb=io.BytesIO();img.save(bb,'PNG');return bb.getvalue()
def data(b):return 'data:image/png;base64,'+base64.b64encode(b).decode()
atlas.save(out/'astral_stag.png');emission.save(out/'astral_stag_emissive.png')
m=dict(meta=dict(format_version='4.10',model_format='free',box_uv=False),name=name,resolution=dict(width=S,height=S),elements=[o for key,o,*_ in boxes],outliner=order,textures=[dict(name=name+'.png',id='0',uuid=uid('atlas'),source=data(png(atlas)),internal=True,width=S,height=S,uv_width=S,uv_height=S)],animations=animations)
(out/'astral_stag.bbmodel').write_text(json.dumps(m,separators=(',',':')),encoding='utf8')
print('bones',len(bones),'cubes',len(boxes),'texture',S,Y+H)



