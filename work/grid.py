from PIL import Image
from pathlib import Path
a=Image.new('RGB',(960,810))
for j,i in enumerate([0,23,28,31,34,55]):
 p=Path('work/v2_%d.png'%i)
 if p.exists():a.paste(Image.open(p).resize((480,180+90)),(j%2*480,j//2*270))
a.save('work/grid.jpg')

