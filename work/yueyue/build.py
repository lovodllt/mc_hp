"""Original yueyue creature. Run in the project root."""
from pathlib import Path
import math,io,base64,json,uuid,struct
from math import sin,cos,exp,pi,tau
from PIL import Image
name='yueyue'
w=Path('work/yueyue')
out=Path('outputs/entities/creatures')/name
out.mkdir(parents=True,exist_ok=True)
lib=Path('work/thestral_v2')
read=lambda p:p.read_text('utf-8-sig')
def shared(k):return read(lib/(k+'.py'))
exec('def write'+shared('setup').split('def write',1)[1])
bone('root',None,[0,0,0])
bone('jelly','root',[-3,0,0])
bone('face','jelly',[-3,5,9])
for side,x in [('left',-7),('right',1)]:
 bone(side,'face',[x,5.72,8.54])
 bone('pupil_'+side,side,[x,5.72,5.425])
bone('smile','face',[-3,3.78,10])
bone('pearls','jelly',[-3,0,0])
def slab(group,label,xyz,span,rgba,shine='000000',only=None):
 box(group,label,xyz,span,rgba,em=shine)
 boxes[-1][1]['visibleFaces']=only or sides
exec(read(w/'volume.py'))
# Partition the existing contact lobe. Its last voxel has a stepped contour.
# All three regions share the same surface as the rest of the dome.
segments=[('skirt',6,.105),('fold',7,.255),('rim',8,.64)]
for group,x,_ in segments:bone(group,'jelly',[x,0,0])
surface={}
for (x,y,z),key in cells.items():
 if x<8:
  surface[x,y,z]=key if x<6 else ('skirt' if x==6 else 'fold')
 else:
  for j in range(4):
   if j and (z<j-1 or z>6-j or (j==3 and y>0) or (j>=2 and y>1)):continue
   surface[x+j,y,z]='rim'
def world_x(x):return x if x<=8 else 8+(x-8)*.25
# Greedy boundary quads. Omit internal faces so the jelly does not turn opaque.
planes={}
for (x,y,z),key in surface.items():
 for j,face in enumerate(sides):
  axis=j//2;sgn=1-2*(j%2);p=[x,y,z];p[axis]+=sgn
  other=surface.get(tuple(p))
  if other:continue
  p=[x,y,z];level=p[axis]+int(sgn>0);del p[axis]
  tone=0 if y<2 else 1 if y<4 else 2 if y<7 else 3 if y<10 else 4
  if face=='up':tone=6 if y>=10 else 5
  if face=='down':tone=0
  if axis==0:tone=7 if x<0 and y>=7 else 1
  planes.setdefault((key,j,level,tone),set()).add(tuple(p))
colors=['ffb5188c','ffce1f84','ffdf2582','ffe53584','fff0668e','ffdf2b93','fff582a1','ffe95188','ffda3650']
lights=['ff860b','ffaa11','ffb812','ffcb23','ffe348','ffe12b','fff081','ffe24d','ffca31']
for (key,j,level,tone),pts in planes.items():
 while pts:
  a,b=min(pts);u=v=1
  while (a+u,b) in pts:u+=1
  while all((i,b+v) in pts for i in range(a,a+u)):v+=1
  pts.difference_update((i,k) for i in range(a,a+u) for k in range(b,b+v))
  xyz=[a+u*.5,b+v*.5];dims=[u,v]
  xyz.insert(j//2,level);dims.insert(j//2,0)
  lo,hi=world_x(xyz[0]-.5*dims[0]),world_x(xyz[0]+.5*dims[0])
  xyz[0]=(lo+hi)*.5;dims[0]=hi-lo
  xyz[2]*=.5;dims[2]*=.5;xyz[1]*=.75;dims[1]*=.75
  slab(key,'gel',xyz,dims,colors[tone],lights[tone],[sides[j]])
def pixel(group,x,y,z,a,b,c,e='000000',tag='mark'):
 slab(group,tag,[x,y,z],[a,b,0],c,e,['south'])
exec(read(w/'eyes.py'))
# small suspended pearls inside the shell, with a few marks on the skin
for x,y,z,d in [(-10.1,3,3,.68),(-9.1,2.1,4,.29),(-5.8,2.5,4.2,.34),(-1,8.8,2,.69),(2.4,6.9,4,.46),(-6,7.5,4,.28),(-9,4.2,5,.49),(-10,5,-3,.67),(-4,6,-4,.44),(-2,2,-6,.7)]:
 slab('pearls','bubble',[x,y,z],[d]*3,'fff5a8ba','fff190')
for x,y,z,a,b in [(-6.6,11.47,6.08,2.25,.48),(-7.97,11,6.08,.5,.52),(-8.48,10.5,6.56,.51,.5),(-4.83,11.56,6.12,.57,.5),(1.8,10.38,7.04,.46,.46),(-10,5.15,6.04,.4,.4),(-2.2,12.5,5.1,1,.3)]:
 for i in range(math.floor(x-a/2),math.ceil(x+a/2)):
  for j in range(math.floor(y-b/2),math.ceil(y+b/2)):
   l=max(i,x-a/2);r=min(i+1,x+a/2);bottom=max(j,y-b/2);top=min(j+1,y+b/2)
   if r-l<.01 or top-bottom<.01 or (i,j,0) not in cells:continue
   z=max(k+1 for ix,iy,k in cells if ix==i and iy==j)*.5+.016
   pixel('jelly',(l+r)/2,(bottom+top)*.375,z,r-l,(top-bottom)*.75,'ffffe4f7','fffada','glint')
# Material swatches use padded UVs with nearest sampling.
S=64;atlas=Image.new('RGBA',(S,S));emission=Image.new('RGB',(S,S));palette={}
for key,cube,dims,color,e in boxes:
 idx=palette.setdefault((color,e),len(palette));x=idx%8*8;y=idx//8*8;assert y<S
 atlas.paste('#'+color,(x,y,x+8,y+8));emission.paste('#'+e,(x,y,x+8,y+8))
 visible=cube.pop('visibleFaces')
 for f in sides:cube['faces'][f]=dict(texture=0 if f in visible else None,uv=[x+1,y+1,x+7,y+7])
Y=H=0
exec(read(w/'gaze.py'))
exec(read(w/'motions.py'))
s=shared('clips')
exec(s[:s.index('for kind,duration')]+ 'for kind,duration in actions.items():\n'+s[s.index(' samples='):s.index("print('max")])
exec(shared('save_bb').replace('thestral','yueyue'))
s=shared('glb').replace('thestral','yueyue').replace('if cube["name"]=="wing membrane" and face not in ("up","down"):continue','if cube["faces"][face]["texture"] is None:continue')
s=s.replace("alphaMode='MASK',alphaCutoff=.48,doubleSided=True","alphaMode='BLEND',doubleSided=True").replace('roughnessFactor=.77','roughnessFactor=.37').replace('[.87,.96,1.]','[.24,.24,.24]')
s=s.replace('for key,(b,parent) in bones.items():',"""import copy
ink=copy.deepcopy(gl['materials'][0]);ink.update(name='expression',alphaMode='MASK',alphaCutoff=.4,doubleSided=False)
gl['materials'].append(ink)
for key,(b,parent) in bones.items():""").replace('material=0,attributes','material=int(key in ("left","right","smile","face","pupil_left","pupil_right")),attributes')
exec(s)
# Stamp the real contact area on a 32-texel/block horizontal grid.
ground={(2*x+i,z) for x,y,z in cells if y==0 for i in (0,1)}
x0=min(x for x,z in ground);z0=min(z for x,z in ground)
nx=max(x for x,z in ground)-x0+1;nz=max(z for x,z in ground)-z0+1
mask=Image.new('RGBA',(nx,nz))
for x,z in ground:mask.putpixel((x-x0,z-z0),(255,255,255,255))
mask.save(out/'slime_footprint.png')
write('asset.json',dict(id=name,display='yueyue怪',category='creature',unit=16,clips=actions,motion=dict(mode='wriggle',cycles=cycles,start=start,cycle=period,distance=step_units/16,advance_fraction=.75,regions=[n for n,_,_ in segments]),
 source='yueyue.bbmodel',exchange='yueyue.glb',texture='yueyue.png',gaze=['pupil_left','pupil_right'],emissive='yueyue_emissive.png',
 trail=dict(kind='ground_decal',deposit='contraction_only',mask='slime_footprint.png',texels_per_block=32,origin_px=[-x0,-z0],
 size_blocks=[nx/32,nz/32],lifetime=1.22,color='#ffcf2d',space='world',grounded_only=True,min_distance=.001)))
