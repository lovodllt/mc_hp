from pathlib import Path
import json,base64
p=Path('work/v4')
v=Path('work/v3')
def read(x):return x.read_text(encoding='utf-8-sig')
def enc(x):return base64.b64encode(x.read_bytes()).decode()
hall=read(v/'hall.js').split('function star')[0].replace('#0bff88','#16f69b')
rig=read(v/'rig.js').replace('RIG',read(Path('work/curse.js')).split('let ease=')[0]).replace('let amp=o.lit?1:.54','let amp=o.lit?1:.29').replace('dy*.64+dz*.36','dy*.43+dz*.16').replace('0xc09656','0x745a34').replace('0xe6b975','0xb28f5c').replace('0x625064','0x343344').replace('[14,149,79]','[16,111,81]')
rig=rig.replace("fall*(i?.22:.08)","fall*(i?.22:-.44)").replace("0x343044","0x282630").replace("0x795449","0x41282b").replace("0x54d8cc","0x4d8278").replace("0x4bd8b3","0x4d8278")
sash=read(v/'spirits.js').split('function snake')[0]
fx=read(p/'effects.js').replace('SPRITES',json.dumps([enc(x) for x in sorted((p/'fog').glob('*.webp'))]))
play=read(v/'play.js').replace('frame(1.4);track.value=1400;requestAnimationFrame(tick)','ready.then(()=>{frame(1.32);track.value=1320;requestAnimationFrame(tick)})')
html=read(v/'template.html').replace('蛇影','幽林').replace(' III',' IV').replace('/*THREE*/',read(Path('work/three.js'))).replace('/*SCRIPT*/','\n'.join([hall,read(p/'forest.js'),rig,sash,fx,play])).replace('SOUND','data:audio/wav;base64,'+enc(v/'curse.wav'))
Path('outputs/spells/Avada_IV.html').write_text(html+'<!--'+read(Path('work/node_modules/three/LICENSE'))+'-->',encoding='utf-8')
(p/'render.cjs').write_text(read(v/'render.cjs').replace('Avada_III','Avada_IV').replace('work/v3','work/v4').replace('let full=',"await t.evaluate(()=>ready);let full=").replace('82,103','73,82,92,103'),encoding='utf-8')
(p/'movie.py').write_text(read(v/'movie.py').replace('Avada_III','Avada_IV').replace("w/'frames/%d.jpg'","'work/v4/frames/%d.jpg'"),encoding='utf-8')

