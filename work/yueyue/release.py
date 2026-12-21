from pathlib import Path
from PIL import Image
import subprocess,zipfile
out=Path('outputs/entities/creatures/yueyue')
w=Path('work/yueyue/frames')
ff=next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe'))
def run(*args):subprocess.run([str(ff),'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
run('-i',w/'front.jpg','-i',w/'side.jpg','-i',w/'top.jpg','-filter_complex',
    '[0:v]crop=840:670:156:24[a];[1:v]crop=840:670:156:24[b];[2:v]crop=840:670:156:24[c];[a][b][c]hstack=inputs=3,scale=1512:402:flags=lanczos','-frames:v',1,'-q:v',2,out/'views.jpg')
if not all((w/f'sequence{i}.jpg').is_file() for i in range(230)):
 raise SystemExit('Run node work/yueyue/test.cjs movie first.')
for first in ['sequence0.jpg','sequence80.jpg']:
 with Image.open(w/first) as im:resize=im.size!=(864,540)
 if resize:
  run('-i',w/first,'-vf','scale=864:540:flags=lanczos','-frames:v',1,'-q:v',1,w/'normalized.jpg')
  (w/first).write_bytes((w/'normalized.jpg').read_bytes())
for start,n,file in [(0,80,'trail.gif'),(140,60,'look.gif')]:
 run('-framerate',20,'-start_number',start,'-i',w/'sequence%d.jpg','-vf',f'trim=end_frame={n},scale=672:420:flags=lanczos,fps=16,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=4','-loop',0,out/file)
 with Image.open(out/file) as img:assert img.n_frames==n*4//5
run('-framerate',20,'-i',w/'sequence%d.jpg','-frames:v',230,'-c:v','libx264','-threads',6,'-preset','fast','-crf',15,'-pix_fmt','yuv420p','-movflags','+faststart',out/'preview.mp4')
run('-xerror','-i',out/'preview.mp4','-f','null','-')
run('-i',out/'preview.mp4','-vf',r'select=eq(n\,0)+eq(n\,36)+eq(n\,79)+eq(n\,110)+eq(n\,165)+eq(n\,215),scale=384:240,tile=3x2','-frames:v',1,'-q:v',2,w/'check.jpg')
archive=out/'yueyue.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(out.iterdir()):
  if p.is_file() and p.suffix!='.zip':z.write(p,'yueyue/'+p.name)
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None and len(z.namelist())==13
print(archive,archive.stat().st_size)
