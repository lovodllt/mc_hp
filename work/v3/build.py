from pathlib import Path
import base64
w=Path("work/v3")
def read(p):return p.read_text(encoding="utf-8-sig")
r=read(Path("work/curse.js"))
source=read(w/'template.html').replace('/*THREE*/',read(Path('work/three.js')))
js='\n'.join(read(w/(x+'.js')) for x in ['hall','rig','spirits','fx','play'])
js=js.replace('RIG',r[:r.index('let ease=')])
source=source.replace('/*SCRIPT*/',js)
if (w/'curse.wav').exists():source=source.replace('SOUND','data:audio/wav;base64,'+base64.b64encode((w/'curse.wav').read_bytes()).decode())
Path('outputs/spells/Avada_III.html').write_text(source+'<!--'+read(Path('work/node_modules/three/LICENSE'))+'-->',encoding='utf8')
