import subprocess
from pathlib import Path
w=Path('work/v3')
ff=str(next((w/'deps/imageio_ffmpeg/binaries').glob('*.exe')))
p=Path('outputs/spells')
def run(*args):subprocess.run([ff,'-hide_banner','-loglevel','error','-y',*args],check=True)
run('-framerate','30','-i',str('work/v4/frames/%d.jpg'),'-i',str(w/'curse.wav'),'-c:v','libx264','-threads','6','-pix_fmt','yuv420p','-crf','15','-preset','fast','-c:a','aac','-b:a','192k','-movflags','+faststart',str(p/'Avada_IV.mp4'))
run('-i',str(p/'Avada_IV.mp4'),'-f','null','-')
run('-i',str(p/'Avada_IV.mp4'),'-vf','fps=15,scale=720:-2:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',str(p/'Avada_IV.gif'))
