from pathlib import Path
import subprocess,zipfile,json,hashlib
out=Path('outputs/spells/patronus/astral_stag')
w=Path('work/astral_stag_v3')
ff=str(next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe')))
def run(*args):subprocess.run([ff,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
run('-framerate','24','-i',w/'frames/clean/%d.jpg','-frames:v',192,'-c:v','libx264','-threads',6,'-crf',15,'-pix_fmt','yuv420p','-movflags','+faststart',out/'preview.mp4')
run('-i',out/'preview.mp4','-f','null','-')
run('-i',out/'preview.mp4','-vf','fps=20,scale=672:420:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',out/'preview.gif')
(out/'README.md').write_text((w/'import.md').read_text(encoding='utf-8-sig'),encoding='utf8')
archive=out.parent/'astral_stag_v3.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for src in ('spirit.js','veils.js','viewer.html'):z.write(w/src,'astral_stag/shaders/'+src)
 for f in sorted(out.iterdir()):
  if f.name!='preview.gif':z.write(f,'astral_stag/'+f.name)
with zipfile.ZipFile(archive) as z:
 assert z.testzip()==None
 for filename,sha in json.loads((out/'asset.json').read_bytes())['sha256'].items():
  assert hashlib.sha256(z.read('astral_stag/'+filename)).hexdigest()==sha
 print(z.namelist())





