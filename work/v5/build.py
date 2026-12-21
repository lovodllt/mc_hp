from pathlib import Path
import base64,json
p=Path('work/v5')
v=Path('work/v3')
prev=Path('work/v4')
def read(x):return x.read_text(encoding='utf-8-sig')
def enc(x):return base64.b64encode(x.read_bytes()).decode()
hall=read(v/'hall.js').split('function star')[0].replace('#0bff88','#16f69b')
rig=read(v/'rig.js').replace('RIG',read(Path('work/curse.js')).split('let ease=')[0]).replace('let amp=o.lit?1:.54','let amp=o.lit?1:.29').replace('dy*.64+dz*.36','dy*.43+dz*.16').replace('0xc09656','0x745a34').replace('0xe6b975','0xb28f5c').replace('0x625064','0x343344').replace('[14,149,79]','[16,111,81]')
rig=rig.replace("fall*(i?.22:.08)","fall*(i?.22:-.44)").replace("0x343044","0x282630").replace("0x795449","0x41282b").replace("0x54d8cc","0x4d8278").replace("0x4bd8b3","0x4d8278")
rig=rig[:rig.index('const poses=')]+read(p/'motion.js')+'\n'+rig[rig.index('function actors'):]
rig=rig.replace('E(t,2.12,2.88)*(abs(ax-640)<79&&ay>241&&ay<529?1:0)','E(t,hitTime+.035,hitTime+.69)*(onTarget()?1:0)')
sash=read(v/'spirits.js').split('function snake')[0]
smoke=read(prev/'effects.js').split('function launch')[0].replace('SPRITES',json.dumps([enc(x) for x in sorted((prev/'fog').glob('s*.webp'))]))
play=read(p/'play.js')
html=read(v/'template.html').replace('蛇影','蛇形闪电').replace(' III',' V').replace('4800','5800').replace('/*THREE*/',read(Path('work/three.js'))).replace('/*SCRIPT*/','\n'.join([hall,read(prev/'forest.js'),rig,sash,smoke,read(p/'cast.js'),play])).replace('SOUND','data:audio/wav;base64,'+enc(p/'curse.wav'))
Path('outputs/spells/combat/avada').mkdir(parents=True,exist_ok=True)
Path('outputs/spells/combat/avada/Avada_V.html').write_text(html+'<!--'+read(Path('work/node_modules/three/LICENSE'))+'-->',encoding='utf-8')
