from pack import *
import numpy as np,wave
v=Path('work/v3')
def audio(out,duration,release,hit,disarm):
 exec(read(v/'score.py').split('for j,f')[0].replace('4.8*fs',str(duration)+'*fs').replace('n=int(','n=round('),g:={})
 exec("""
for i,freq in enumerate([294,441,588,882] if disarm else [98,147,196,392]):
 add(wavelet(freq*(1+.56*(t/release)**2))*env(.012,release,.051)*.091/(i+1)**.6,.22*i)
add(noise(924,620)*env(.025,release-.05,.046,2)*.124,.53)
for i in range(5):add(noise(270+i*500,300)*env(release-.076+i*.022,.06,.061)*.114,.47-.17*i)
add(wavelet(48+254*np.exp(-np.maximum(t-hit,0)*23))*env(hit,.006,.14)*.61)
add(noise(154,115)*env(hit,.005,.21)*.31)
add(noise(2709,1434)*env(hit,.003,.047)*.16)
if disarm:
 for j in range(10):
  add(wavelet([880,1320,1568,1760,2349][j%5]+t*5)*env(hit+j*.023,.005,.23)*.045,-.09*j)
 add(noise(1050,901)*env(hit,.37,.135)*.082,-.83)
else:
 add(wavelet(67+31*np.sin(t*11))*env(hit+.01,.018,.31)*.26)
 add(noise(118,80)*env(hit+.54,.041,.135)*.29,.38)
 add(wavelet(2350+t*4)*env(hit+.03,.05,.54)*.013)
dry=mix.copy()
for i in range(22):
 j=int(fs*R.uniform(.059,.81))
 mix[j:]+=dry[:-j,::-1]*R.choice([-1,1])*.089*np.exp(-j/fs*2.9)
mix=np.tanh(mix*1.29)*np.clip((duration-t)/.39,0,1)[:,None]*.9
""",g|dict(disarm=disarm,release=release,hit=hit,duration=duration))
 with wave.open(str(out/'cast.wav'),'wb') as f:
  f.setparams((2,2,g['fs'],g['n'],'NONE',''))
  f.writeframes((np.tanh(g['mix'])*np.clip((duration-g['t'])/.45,0,1)[:,None]*29000).astype('<i2').tobytes())
for id,title,en,release,travel,length in [('disarm','除你武器','EXPELLIARMUS',.76,.17,2.8),('stun','昏昏倒地','STUPEFY',1.18,.145,3.8)]:
 out=assetdir(id);out.mkdir(exist_ok=True,parents=True);disarm=id=='disarm'
 audio(out,length,release,release+travel,disarm)
 data=dict(id=id,release=release,travel=travel,impact=round(release+travel,4),duration=length,tint='#ff0014' if disarm else '#831aff',target='weapon' if disarm else 'torso')
 data.update(dict(chance=.5) if disarm else dict(pushBlocks=4,pushTime=.64,stunSeconds=1.5))
 (out/'timing.json').write_text(json.dumps(data,indent=2))
 hall=read(v/'hall.js').split('function env')[0].replace("green='#0bff88'","green='"+data['tint']+"'")
 rig=read(v/'rig.js').replace('RIG',read(Path('work/curse.js')).split('let ease=')[0])
 motion=read(Path('work/v5/motion.js'));part=motion[motion.index('function sampleKeys'):motion.index('function coords')]+motion[motion.index('const offhand='):]
 part=part.replace('t*2.9/release','t*2.9/release').replace(')*profile.reach',')*(disarm?.09:.8)')
 rig=rig[:rig.index('const poses=')]+part+read(w/'aim.js')+rig[rig.index('stage.updateMatrixWorld(true)'):]
 rig=rig.replace('[14,149,79]','(disarm?[215,4,11]:[119,33,241])').replace("if(!fall)for(let s of [-1,1])glow(640+s*11,316,14,.55,'#ff9429')","").replace('0x75efad','0xffffff').replace('0x43d998','0xffffff')
 play=read(w/'play.js').replace('ready.then','Promise.resolve().then').replace('frame(2.38);track.value=2380','frame(release*.81);track.value=release*810')
 js='const cfg='+json.dumps(data)+",disarm=cfg.id==='disarm',release=cfg.release,hitTime=cfg.impact,duration=cfg.duration;\n"+'\n'.join([hall,read(Path('work/v4/forest.js')).replace('glow(640,508,154,.84','glow(640-76*knockState(cfg,result,t-hitTime).blocks,508-20*knockState(cfg,result,t-hitTime).blocks,154,.84'),read(w/'rules.js'),rig,read(w/'effects.js'),play])
 html=read(v/'template.html').replace('阿瓦达索命',title).replace('蛇影','决斗练习').replace('AVADA KEDAVRA　 /　 III',en).replace('4800',str(round(length*1000))).replace('/*THREE*/',read(Path('work/three.js'))).replace('/*SCRIPT*/',js).replace('SOUND','data:audio/wav;base64,'+enc((out/'cast.wav').read_bytes()))
 config=('<label><input id="armed" type="checkbox" checked> 持有魔杖</label><label>缴械几率　<input id="chance" type="range" min="0" max="100" step="5" value="'+str(round(100*data['chance']))+'"> <output id="odds">50%</output></label>' if disarm else '<label>击退路径　<select id="gap"><option value="2">前方 2 格有墙</option><option value="Infinity">空地</option><option value="5">前方 5 格有墙</option></select></label>')
 html=html.replace('</header>','</header><section>'+config+'</section>').replace('</style>','section{display:flex;gap:20px;align-items:center;padding:0 2% 10px;flex-wrap:wrap;color:#eee}section input{vertical-align:middle}select{background:#181d2e;color:white;border:1px solid #697185;padding:6px}main{width:min(100vw,136vh,1560px)}input{accent-color:'+data['tint']+'}section input[type=checkbox]{min-width:auto}section input[type=range]{width:115px}button{background:#1b2135;border-color:#576484}button:hover{background:#323857}</style>')
 (out/'preview.html').write_text(html+license,'utf8')
 (out/'effect.js').write_text(js,'utf8')

