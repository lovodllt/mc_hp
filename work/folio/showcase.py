from pathlib import Path
import subprocess
w=Path('work/folio/frames/show');out=Path('outputs/collections/folio')
ff=next(Path('work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe'))
def run(*args):subprocess.run([str(ff),'-loglevel','error','-y',*map(str,args)],check=True)
for ids,title in [(['apothecary','librarian','watch'],'村庄巫师'),(['butterbeer','fireworks'],'啤酒与烟花')]:
 dest=out/(title+'.mp4')
 inputs=[]
 for k in ids:inputs+=['-framerate',20,'-i',w/(k+'%d.jpg')]
 run(*inputs,'-filter_complex','hstack=inputs='+str(len(ids)),'-c:v','libx264','-threads',6,'-pix_fmt','yuv420p','-crf',16,'-movflags','+faststart',dest)
 run('-i',dest,'-f','null','-')
