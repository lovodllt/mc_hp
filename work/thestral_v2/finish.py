from pathlib import Path
import subprocess,zipfile,json,hashlib
out=Path('outputs/entities/mounts/thestral')
w=Path('work/thestral_v2')
ff=str(next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe')))
def run(*args):subprocess.run([ff,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
run('-framerate','24','-i',w/'frames/clean/%d.jpg','-frames:v',216,'-c:v','libx264','-threads',6,'-crf',15,'-pix_fmt','yuv420p','-movflags','+faststart',out/'preview.mp4')
run('-i',out/'preview.mp4','-f','null','-')
run('-i',out/'preview.mp4','-vf','fps=20,scale=672:420:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',out/'preview.gif')
(out/'README.md').write_text((w/'import.md').read_text(encoding='utf-8-sig'),encoding='utf8')
archive=out.parent/'thestral_v2.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(out.iterdir()):
  if f.name!='preview.gif':z.write(f,'thestral/'+f.name)
with zipfile.ZipFile(archive) as z:
 assert z.testzip()==None
 for filename,sha in json.loads((out/'asset.json').read_bytes())['sha256'].items():
  assert hashlib.sha256(z.read('thestral/'+filename)).hexdigest()==sha
 print(z.namelist())





