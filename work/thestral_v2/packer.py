# Sorted shelf pack with one texel gutter
random.seed(391)
pack=[]
for i,(key,o,(a,b,c),col,em) in enumerate(boxes):
 for d,h,j in zip(sides,[c,c,a,a,a,a],[b,b,c,c,b,b]):
  scale=3 if i in wingmap else 2
  pack.append((max(1,round(j*scale)),max(1,round(h*scale)),i,d))
S=512
while True:
 X=Y=H=0;uv={}
 for h,w0,i,d in sorted(pack,reverse=True):
  if X+w0+2>S:X=0;Y+=H;H=0
  uv[i,d]=[X+1,Y+1,X+w0+1,Y+h+1]
  H=max(H,h+2);X+=w0+2
 if Y+H<=S:break
 S*=2
