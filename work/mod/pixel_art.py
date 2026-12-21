"""Pixel atlas for the spells and the wand interfaces. All shapes use native GUI pixels."""
from PIL import Image,ImageDraw
from pathlib import Path
from math import *
from random import Random
from itertools import product
root=Path(__file__).resolve().parents[2]/'outputs'
ui=root/'ui/wand'
ui.mkdir(exist_ok=True,parents=True)
keys=['combat/disarm','combat/stun','patronus','combat/avada','utility/lumos','combat/incendio','utility/accio']
P=[s.split() for s in [
 '421c2a 833144 b94751 ee7974 ffc2a3 ffe3c7',
 '312142 583877 8a59ab be8bdd eac5ff f7eaff',
 '172e48 365788 5c8abb 95c4e8 cfeafa f4ffff',
 '102f30 1a5144 33856b 6cc197 b0ebc1 eaffda',
 '162d47 2c537e 468acc 79c0f6 bce8ff f2ffff',
 '391923 803431 b75b38 eb8f4d ffcc80 fff2ce',
 '12373c 1e5860 308882 6bbfb0 b7eadb ebfff2']]
def make(w,h):
 global I,D
 I=Image.new('RGBA',(w,h));D=ImageDraw.Draw(I)
def cc(k):return '#'+(pal[k] if type(k)==int else k)
def rect(x,y,w,h,k):D.rectangle((x,y,x+w-1,y+h-1),cc(k))
def line(k,*xy,w=1):D.line(xy,cc(k),w)
def dot(x,y,k):D.point((x,y),cc(k))
def poly(k,*xy):D.polygon(xy,cc(k))
def disc(x,y,r,k):D.ellipse((x-r,y-r,x+r,y+r),cc(k))
def spark(x,y,k=6,r=2):
 line(k,x-r+1,y,x+r-1,y);line(k,x,y-r,x,y+r)
 if r>2:rect(x-1,y-1,3,3,k)
 dot(x,y,7)
def border(k):
 pixels=[(x,y) for x,y in product(range(32),repeat=2) if I.getpixel((x,y))[3]]
 for x,y in pixels:
  for u,v in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
   if 0<=u<32 and 0<=v<32 and not I.getpixel((u,v))[3]:dot(u,v,k)
def build(i):
 global pal
 pal=P[i];make(32,32)
 def rays(x,y,inner,outer,n,k):
  for j in range(n):
   a=2*pi*j/n
   line(k,round(x+inner*cos(a)),round(y+inner*sin(a)),round(x+outer*cos(a)),round(y+outer*sin(a)))
 def arc(k,box,a,b):D.arc(box,a,b,cc(k))
 def glint(x,y,l):
  poly(3,x,y-l,x+1,y-1,x+l-1,y,x+1,y+1,x,y+l,x-1,y+1,x-l+1,y,x-1,y-1)
  line(5,x,y-l+2,x,y+l-2);line(5,x-l+3,y,x+l-3,y)
 if i==0:
  # Broken grip, a wand escaping the two red arcs.
  arc(2,(4,4,27,27),130,238);arc(3,(4,4,27,27),316,390)
  line(4,5,19,4,16,4,14,5,11);line(3,1,16,4,20,8,17)
  line(2,23,12,27,10,29,14)
  line(2,6,25,13,18,w=3);line(4,5,25,12,18)
  line(3,4,23,8,27);line(5,8,18,13,23)
  poly(2,15,15,25,4,28,3,27,7,18,17)
  line(5,15,15,26,4,27,4);line(3,19,14,26,7)
  line(4,10,11,14,14,13,7);line(4,18,24,17,18,22,21)
  line(3,6,9,8,10);line(3,22,24,24,25)
 elif i==1:
  # Three expanding concussion fronts. A single dense point of impact.
  for s in [-1,1]:
   for r,k in [(12,2),(9,3),(6,4)]:
    x=15 if s==-1 else 16
    pts=[(x+s*round(r*cos(a*pi/30)),round(15.5+r*sin(a*pi/30))) for a in range(-9,10)]
    D.line(pts,cc(k))
    line(k-1,x+s*(r+1),13,x+s*(r+1),18)
  poly(4,15,6,17,13,21,15,17,17,16,25,14,18,10,16,14,14)
  line(5,15,12,16,19);line(5,12,16,19,15)
  line(2,15,2,15,4);line(2,16,27,16,29)
 elif i==2:
  # A silver ward enclosing a guiding star.
  for side in [-1,1]:
   def branch(k,*xy,w=1):line(k,*[31-v if j%2==0 and side<0 else v for j,v in enumerate(xy)],w=w)
   branch(3,16,3,9,6,4,6,5,16,7,21,11,25,15,28)
   branch(5,15,3,9,6,4,6,5,12)
   branch(2,15,6,10,8,7,8,8,16,10,21,15,25)
   branch(4,5,16,7,21,11,25,15,28)
   branch(3,11,10,13,12);branch(3,11,19,13,17)
  glint(15,15,6);line(5,16,11,16,18)
 elif i==3:
  # Narrow orbital sockets, jaw and a serpent winding under the skull.
  arc(2,(5,3,25,23),178,360)
  line(3,5,13,6,17,10,19,11,22,18,22,20,18,24,16,25,13)
  poly(2,7,11,8,8,12,5,18,5,22,8,23,11,16,14,14,14)
  line(4,7,11,8,8,12,5,18,5,21,7)
  line(4,7,11,13,14,12,16,9,16,7,14)
  line(3,23,11,17,14,18,16,21,16,23,14)
  line(3,13,19,15,16,17,19)
  for x in (11,13,15,17,19):line(4,x,20,x,22)
  line(3,15,23,19,26,24,26,27,22,27,18)
  line(4,26,23,23,25,19,25,12,24,7,25,4,23)
  line(2,21,27,15,28,9,27)
 elif i==4:
  rays(13,13,9,12,12,2)
  arc(2,(6,6,20,20),0,360)
  glint(13,13,10)
  line(3,8,8,10,10);line(4,16,10,19,7);line(4,8,18,10,16)
  line(3,16,16,26,27,w=2);line(5,16,16,27,26)
  for j in (22,24,27):line(4,j-1,j+1,j+1,j-1)
 elif i==5:
  # Split outer flame with a negative-space centre.
  poly(2,14,28,8,25,5,20,5,15,8,18,10,14,10,10,16,3,17,8,21,13,22,17,25,12,26,20,22,26,18,28)
  poly(0,15,27,9,24,8,21,12,16,13,11,16,7,16,11,20,15,21,20,24,18,22,24,19,27)
  line(4,12,26,7,23,5,19,5,16);line(3,10,14,10,10,16,3,17,8,21,13)
  line(3,18,27,22,25,25,20,25,16)
  poly(4,15,27,11,22,15,16,15,13,18,18,18,22,20,21,18,25)
  line(5,15,27,14,23,16,19)
  line(2,21,5,22,8);line(3,5,12,6,9)
 else:
  # A drawn-in crystal and a hooked, tapering return stroke.
  line(2,5,17,7,12,11,8,15,7)
  line(3,8,16,11,12,15,10)
  poly(2,17,8,23,2,29,8,23,15)
  line(4,17,8,23,2,29,8,23,15,17,8)
  line(5,18,8,28,8);line(4,23,4,21,8,23,13)
  line(2,26,15,26,19,23,24,19,26,14,27,10,26)
  line(3,23,16,22,19,19,22,13,23,8,22,5,20,w=2)
  line(5,22,18,19,21,13,22,8,21,5,20)
  line(4,12,17,4,20,8,27);line(3,4,20,6,24)
 # Shade the outer edge in the hue of the ink.
 border(0)
 return I
icons=[build(i) for i in range(len(keys))]
pal='0a0d1b 382437 794234 b36d3c e49748 f5bc62 ffdd8a fff4c1'.split()
def ring(x,y,r,k):
 D.ellipse((x-r,y-r,x+r,y+r),outline=cc(k))
def band(x,y,r):
 for j,k in enumerate([0,2,5,3,0]):ring(x,y,r-j,k)
 D.arc((x-r+2,y-r+2,x+r-2,y+r-2),192,286,cc(7))
def jewel(x,y):
 for r,k in [(5,0),(4,5),(3,2),(2,'36a9bd'),(1,'80faff')]:poly(k,x-r,y,x,y-r,x+r,y,x,y+r)
 dot(x-1,y-1,7)
def sky(w,h,r=None):
 rng=Random(w)
 for y in range(h):
  for x in range(w):
   d=hypot(x-w//2,y-h//2)
   if r and d>r:continue
   t=sin(x/17+y/13)+.35*sin(y/6)+cos(x/23-y/33)
   k=max(0,min(4,int(2+t*.62+rng.random()*.41)))
   dot(x,y,['0e1324','121a30','16213a','1b2943','20334e'][k])
   if rng.random()<.011:dot(x,y,rng.choice(['465e7b','756055','44678c']))
def slot(x,y,hot):
 for r,k in [(22,'0b101beb'),(21,'f5d99c' if hot else '77634e'),(20,'866346' if hot else '342d2d'),(19,'0e131e'),(18,'534237' if hot else '343037'),(17,'162031' if hot else '111925')]:
  disc(x,y,r,k)
 for a in range(0,360,90):
  D.arc((x-21,y-21,x+21,y+21),a+12,a+53,cc('fff2c8' if hot else 'ba9970'))
  sx,sy=round(cos(a*pi/180)),round(sin(a*pi/180))
  u,v=x+sx*21,y+sy*21
  poly('e4bf86' if hot else '957950',u-2,v,u,v-2,u+2,v,u,v+2)
  dot(u,v,'fff3cb' if hot else 'e0c699')
 if hot:
  for a in range(45,360,90):
   sx,sy=round(cos(a*pi/180)),round(sin(a*pi/180))
   line('f2d597',x+15*sx,y+15*sy,x+18*sx,y+18*sy)
def wheel():
 make(176,176)
 for r,k in [(64,'161521ba'),(63,'bda074be'),(60,'4c3b2bb8'),(52,'b59b726c')]:ring(88,88,r,k)
 for i in range(80):
  a=2*pi*i/80
  def xy(d):return round(88+sin(a)*d),round(88-cos(a)*d)
  line('c0a47a9c',*xy(60),*xy(55 if i%5==0 else 59))
 return I
def pointer(hot=True):
 make(48,48);slot(24,24,hot)
 return I
def panel(w,h):
 make(w,h);sky(w,h)
 for i,k in enumerate([0,2,5,3,0,'32425a',0]):
  D.rectangle((i,i,w-i-1,h-i-1),outline=cc(k))
 for x in [6,w-7]:
  for y in [6,h-7]:
   sx=1 if x==6 else -1;sy=1 if y==6 else -1
   for j in range(2):
    line(4,x+sx*4,y,x+sx*18,y);line(4,x,y+sy*4,x,y+sy*18)
    line(3,x+sx*4,y+sy*10,x+sx*10,y+sy*4)
   jewel(x,y);spark(x+sx*7,y+sy*7,5,2)
def panels():
 panel(288,218)
 for i in range(len(keys)+1):
  y=58+i*20;line('434155',16,y,271,y);dot(16,y,5);dot(271,y,5)
 for x in [28,259]:
  line(3,x,20,68 if x<144 else 219,20);spark(x,20,5,4)
 I.save(ui/'folio.png')
 panel(202,218)
 line(5,25,50,177,50)
 for x in [38,84,130,171]:
  rect(x-12,38,25,24,0);rect(x-11,39,23,22,3);rect(x-10,40,21,20,5);rect(x-9,41,19,18,'202d42')
  for xx in [x-11,x+11]:
   for yy in [39,60]:rect(xx-1,yy-1,3,3,2);dot(xx,yy,7)
 for x in [61,107,151]:spark(x,50,5,4)
 for x in [32,170]:line(4,x,16,68 if x<101 else 134,16);spark(x,16,6,4)
 line(4,13,113,189,113);spark(101,113,6,3)
 for i in range(36):
  x=19+i%9*18;y=131+i//9*18 if i<27 else 189
  rect(x,y,18,18,'42556a' if i<27 else 3);rect(x,y,17,17,0);rect(x+1,y+1,16,16,'202b42' if i<27 else '2b3853')
 I.save(ui/'atelier.png')
 make(107,32)
 for i,k in enumerate([0,4,1,'111932']):rect(14,5+i,92-i,22-2*i,k)
 disc(16,16,15,'101c38');band(16,16,15);spark(31,16,5,3)
 I.save(ui/'meter.png')
if __name__=='__main__':
 for key,p in zip(keys,icons):
  folder=root/'spells'/key;folder.mkdir(parents=True,exist_ok=True);p.save(folder/'icon.png')
 base=wheel();base.save(ui/'wheel.png');cold=pointer(False);cold.save(ui/'socket.png');hot=pointer();hot.save(ui/'pointer.png');panels()
 view=Image.new('RGBA',(176,176),'#303849');view.alpha_composite(base);view.alpha_composite(hot,(64,0))
 for j,p in enumerate(icons):
  x,y=round(88+sin(j*2*pi/len(keys))*64),round(88-cos(j*2*pi/len(keys))*64);view.alpha_composite(hot if j==0 else cold,(x-24,y-24));view.alpha_composite(p,(x-16,y-16))
 view.resize((528,528),Image.Resampling.NEAREST).save(Path(__file__).parent/'cache/pixel.png')
