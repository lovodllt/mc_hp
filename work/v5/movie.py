from pathlib import Path
import subprocess
w=Path('work/v5'); ff=str(next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe')))
out=Path('outputs/spells/combat/avada')
def run(*args):
 subprocess.run([ff,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
src=out/'Avada_V.mp4'
video=['-c:v','libx264','-threads','6','-pix_fmt','yuv420p','-crf','16','-preset','fast','-movflags','+faststart']
assert all((w/f'frames/{k}.jpg').exists() for k in range(348))
run('-framerate','60','-i',w/'frames/%d.jpg','-i',w/'curse.wav',*video,'-c:a','aac','-b:a','192k',src)
run('-i',src,'-an','-vf','trim=start_frame=158:end_frame=238,setpts=4*(PTS-STARTPTS),fps=30',*video,out/'Avada_V_slow.mp4')
for name in [src,out/'Avada_V_slow.mp4']:
 run('-i',name,'-f','null','-')
run('-i',src,'-vf','fps=24,scale=704:396:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',out/'Avada_V.gif')
