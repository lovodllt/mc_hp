from pathlib import Path
import subprocess,zipfile
from PIL import Image
d=Path('work/moonlit/frames');out=Path('outputs/collections/moonlit')
ff=next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe'))
def run(*args):subprocess.run([str(ff),'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
layout='[0:v][1:v]hstack=inputs=2[a];[2:v][3:v]hstack=inputs=2[b];[a][b]vstack=inputs=2'
for i in range(4):
 for j in range(72):
  with Image.open(d/f'{i}_{j}.jpg') as pic: assert pic.size==(640,405)
run(*[x for i in range(4) for x in ('-framerate','18','-i',d/f'{i}_%d.jpg')],'-filter_complex',layout,'-frames:v',72,'-pix_fmt','yuv420p','-threads',6,'-c:v','libx264','-crf',15,'-movflags','+faststart',out/'preview.mp4')
run('-xerror','-i',out/'preview.mp4','-f','null','-')
run(*[x for i,q in enumerate(['view2','view0','view0','view3']) for x in ('-i',d/f'{i}_{q}.jpg')],'-filter_complex',layout,'-frames:v',1,'-q:v',2,out/'group.jpg')
run('-i',out/'preview.mp4','-vf',r'select=eq(n\,3)+eq(n\,21)+eq(n\,36)+eq(n\,51)+eq(n\,63)+eq(n\,71),scale=448:284,tile=3x2','-frames:v',1,'-q:v',2,d/'check.jpg')
archive=out/'moonlit.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for name in ['mooncalf','puffskein','werewolf','dark_wizard']:
  folder=next(Path('outputs/entities').glob('*/'+name))
  for p in sorted(folder.iterdir()):
   if p.suffix in ['.bbmodel','.png','.glb','.md','.json']:z.write(p,p.relative_to('outputs'))
 for p in ['preview.html','preview.mp4','group.jpg']:z.write(out/p,p)
with zipfile.ZipFile(archive) as z:assert len(z.namelist())==27 and z.testzip() is None
print(archive,archive.stat().st_size)