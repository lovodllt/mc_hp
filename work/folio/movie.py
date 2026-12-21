from pathlib import Path
import json
paths=json.loads(Path('work/folio/paths.json').read_text('utf8'))
def assetdir(key):return Path('outputs')/paths[key]
import subprocess,wave
w=Path('work/folio/frames/movie');out=Path('outputs/collections/folio')
ff=next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe'))
with wave.open(str(w/'audio.wav'),'wb') as m:
 m.setparams((2,2,44100,0,'NONE','not compressed'))
 for key in ['disarm']*3+['stun']*2:
  with wave.open(str(Path('outputs')/paths[key]/'cast.wav')) as snd:m.writeframes(snd.readframes(snd.getnframes()))
def run(*args):subprocess.run([str(ff),'-loglevel','error','-y',*map(str,args)],check=True)
dest=out/'法术实测.mp4'
run('-framerate','30','-i',w/'%d.jpg','-i',w/'audio.wav','-c:a','aac','-c:v','libx264','-threads','6','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',dest)
run('-i',dest,'-f','null','-')
run('-i',dest,'-vf','select=lt(t\\,2.8)+gte(t\\,12.2),setpts=N/30/TB,fps=16,scale=608:342:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',out/'两道咒语.gif')
