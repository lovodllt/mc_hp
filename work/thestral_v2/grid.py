from PIL import Image
from pathlib import Path
p=Path('work/thestral_v2/frames')
im=Image.new('RGB',(1200,1500))
for j,key in enumerate('pose face side ride flight down glide mid'.split()):
 im.paste(Image.open(p/'clean'/(key+'.jpg')).resize((600,375)),(j%2*600,j//2*375))
im.save(p/'grid.jpg',quality=92)
