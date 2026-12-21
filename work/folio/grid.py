from pathlib import Path
from PIL import Image
import sys
w=Path('work/folio/frames')
def grid(files,cols,size,n):
 W,H=size;im=Image.new('RGB',(cols*W,H*((len(files)+cols-1)//cols)))
 for i,f in enumerate(files):im.paste(Image.open(w/(f+'.jpg')).resize(size),(i%cols*W,i//cols*H))
 im.save(w/(n+'.jpg'),quality=93)
if len(sys.argv)==1:grid([x+str(i) for x in 'mimic broom cauldron wraith hippogriff'.split() for i in range(2)],2,(496,310),'grid')
else:grid([x+str(i) for x in ['disarm','stun'] for i in range(6)],3,(420,236),'spell')
