from pathlib import Path
import base64,json,re,subprocess,struct,zipfile
here=Path(__file__).resolve().parent
root=here.parents[1]
source=root/'outputs'
out=source/'collections/share'
out.mkdir(exist_ok=True)
ff=next((root/'work/v3/deps/imageio_ffmpeg/binaries').glob('*.exe'))
def film(folder):
 fn=here/(folder.name+'.mp4')
 subprocess.run([str(ff),'-hide_banner','-loglevel','error','-y','-i',str(folder/'preview.mp4'),'-vf','scale=768:480:flags=lanczos','-c:v','libx264','-crf','22','-preset','medium','-an','-pix_fmt','yuv420p','-movflags','+faststart',str(fn)],check=True)
 return base64.b64encode(fn.read_bytes()).decode()
def assemble(folder,title,model):
 page=(folder/'preview.html').read_text('utf-8')
 # Validate the full glTF, including embedded textures/animation data.
 glb=base64.b64decode(re.search(r"atob\('([A-Za-z0-9+/=]+)'\)",page)[1],validate=True)
 assert glb==(folder/model).read_bytes()
 doc=json.loads(glb[20:20+struct.unpack_from('<I',glb,12)[0]])
 assert all('uri' not in src for src in doc['images']+doc['buffers'])
 assert set(re.findall(r'data-k="(\w+)"',page))=={a['name'] for a in doc['animations']}
 page=re.sub('<title>[^<]+</title>','<title>'+title+'</title><link rel="icon" href="data:,">',page)
 page=page.replace('<b>星鹿</b>','<b>守护神 · 星鹿</b>')
 page=page.replace('</header>','<button id="film">视频</button></header>')
 page=page.replace('</style>',"""
 header{z-index:3}button{white-space:nowrap}
 #cinema{position:fixed;inset:0;background:#060e1b;z-index:2;display:none}
 #cinema video{height:100%;width:100%;object-fit:contain}
 #status{position:absolute;bottom:12%;text-align:center;width:100%;font-size:13px;color:#e7f4ff;text-shadow:0 1px 4px black;pointer-events:none}
 .film #cinema{display:block}.film header>:not(b):not(small):not(#film),.film footer,.film canvas{display:none}
 .film header{pointer-events:none;text-shadow:0 1px 4px #07152b}.film #film{pointer-events:auto;margin-left:auto}
 @media(max-width:940px){aside{display:none}}
 @media(max-width:550px){header,footer{gap:6px;left:3%;right:3%}header{top:3%}footer{bottom:4%}header b{font-size:20px}
 header button,footer button{font-size:13px;padding:8px 9px}input{width:31vw}}
 @media(max-height:500px){header,footer{gap:5px}header{top:2%}footer{bottom:2%}header b{font-size:19px}button{padding:4px 9px;font-size:12px}input{width:16vw}}
 </style>""")
 fallback="""<div id="cinema"><video loop muted controls playsinline preload="none" aria-label="动画演示" src="data:video/mp4;base64,VIDEO"></video><div id="status"></div></div>
 <noscript><style>header,footer,canvas{display:none}#cinema{display:block}</style></noscript>
 <script>
 (function(){
 const toggle=document.getElementById('film'),v=document.querySelector('video'),msg=document.getElementById('status');
 let failed=false,resume=false;
 const show=(on)=>{
   document.body.classList.toggle('film',on);
   toggle.textContent=on?'返回 3D':'视频';
   const play=document.getElementById('play');
   if(on){
     resume=play.textContent==='暂停' && !!play.onclick;
     if(resume)play.click();
     v.play().catch(()=>{msg.textContent='请点击播放按钮观看动画'});
   }else{
     v.pause();
     if(resume&&play.textContent==='播放')play.click();
   }
 };
 toggle.onclick=()=>show(!document.body.classList.contains('film'));
 v.onplaying=()=>{msg.textContent=failed?'当前环境无法显示 3D，已切换至内嵌视频':''};
 window.videoFallback=()=>{
   if(failed)return;
   failed=true;show(true);toggle.style.display='none';
   msg.textContent='当前环境无法显示 3D，已切换至内嵌视频';
 };
 window.addEventListener('error',e=>{if(!window.verified&&e.target===window)window.videoFallback()});
 window.addEventListener('unhandledrejection',()=>{if(!window.verified)window.videoFallback()});
 if(!HTMLScriptElement.supports || !HTMLScriptElement.supports('importmap'))window.videoFallback();
 else setTimeout(()=>{if(!window.verified)window.videoFallback()},15000);
 })()
 </script>
 """.replace('VIDEO',film(folder))
 page=page.replace('<script type="importmap">',fallback+'<script type="importmap">')
 page=page.replace('const model=await','r.domElement.addEventListener("webglcontextlost",window.videoFallback)\nconst model=await')
 # Remove internal capture helpers from shared pages.
 page=re.sub(r'window\.studio=.*?\n','',page)
 assert not re.search(r'(?:[a-zA-Z]:[\\/]|file:///|https?://)[^\s]{0,10}(?:Users|Game|localhost)',page)
 return page
pages=[
 assemble(source/'entities/mounts/thestral','夜骐 · Thestral V2','thestral.glb'),
 assemble(source/'spells/patronus/astral_stag','守护神 · 星鹿 V3','astral_stag_moon.glb')]
names=['夜骐-V2.html','守护神-星鹿-V3.html']
for n,s in zip(names,pages):(out/n).write_text(s,encoding='utf-8',newline='\n')
mapping=re.search(r'<script type="importmap">(.*?)</script>',pages[0],re.S)[1]
assert all(s.count(mapping)==1 for s in pages)
assert all(x.startswith('data:text/javascript;base64,') for x in json.loads(mapping)['imports'].values())
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>夜骐与守护神 · 互动图鉴</title><link rel="icon" href="data:,">
<style>
*{box-sizing:border-box}body{background:#070f1c;color:#b6cada;font:14px system-ui;margin:0;display:flex;height:100vh;height:100dvh;flex-direction:column}
nav{display:flex;justify-content:center;gap:6px;background:linear-gradient(125deg,#111e30,#07101d);padding:8px;border-bottom:1px solid #324155}
button{cursor:pointer;color:#b9c9d9;font:inherit;letter-spacing:.06em;padding:7px 20px;border:1px solid transparent;background:transparent;border-radius:6px}
button:hover{background:#213149}button[aria-pressed=true]{background:#ecd1a4;color:#121c2a}
button+button[aria-pressed=true]{background:#a9ddfc}
iframe{width:100%;border:0;flex:1;min-height:0}
@media(max-height:500px){nav{padding:3px}button{font-size:13px;padding:4px 18px}}
</style>
<nav aria-label="切换模型"><button aria-pressed="true">夜骐</button><button aria-pressed="false">守护神 · 星鹿</button></nav>
<noscript>请将 HTML 文件保存到本地，再用支持 JavaScript 的浏览器打开。</noscript>
<iframe title="模型预览" allow="autoplay; fullscreen"></iframe>
<script>
const data=DATAHERE,frame=document.querySelector('iframe'),buttons=[...document.querySelectorAll('button')];
let current=-1;
function select(i){
 if(i===current)return;
 current=i;
 buttons.forEach((el,j)=>el.setAttribute('aria-pressed',String(i===j)));
 frame.title=buttons[i].textContent;
 frame.srcdoc=data.views[i].replace('SHARED_IMPORT_MAP',()=>data.imports);
}
buttons.forEach((el,i)=>el.onclick=()=>select(i));
select(0);
</script></html>"""
bundle=dict(imports=mapping,views=[s.replace(mapping,'SHARED_IMPORT_MAP') for s in pages])
assert all(s.replace('SHARED_IMPORT_MAP',mapping)==p for s,p in zip(bundle['views'],pages))
combined=html.replace('DATAHERE',json.dumps(bundle,ensure_ascii=False).replace('<','\\u003c'))
(out/'夜骐与守护神-互动合集.html').write_text(combined,encoding='utf-8',newline='\n')
archive=out/'夜骐与守护神-独立版.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for n in names:z.write(out/n,n)
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None and all(z.read(n)==(out/n).read_bytes() for n in names)
for f in out.iterdir():print(f.name,f.stat().st_size)
