from PIL import Image
from pathlib import Path
d=Path('work/moonlit/frames')
im=Image.new('RGB',(6*282,4*180))
for i in range(4):
 for j,q in enumerate(['front','view0','side','view1','view2','view3']):
  im.paste(Image.open(d/f'{i}_{q}.jpg').resize((282,180)),(j*282,i*180))
im.save(d/'proof.jpg',quality=94)