const $=id=>document.getElementById(id),canvas=$('view'),g=canvas.getContext('2d')
const scene=new T.Scene(),camera=new T.OrthographicCamera(-1,1,1,-1,.01,50),renderer=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true})
const stand=new T.Group(),holder=new T.Group();scene.add(stand);stand.add(holder)
scene.add(new T.HemisphereLight(0xfff1e2,0xaccce2,1.36))
for(let [x,y,z,color,power] of [[-3,6,5,0xffe4c4,2.44],[4,4,-3,0xc2f3ff,3.1],[1,-3,4,0xffc189,.66]]){
 let light=new T.DirectionalLight(color,power);light.position.set(x,y,z);scene.add(light)
}
let current,config,drag,W,H,dpr,yaw=0,roll=-.37,zoom=1,spin=false,fx=true,secs=0,last=performance.now(),castStart=null
const bg=document.createElement('canvas')
function chart(){
 const p=bg.getContext('2d');bg.width=W;bg.height=H;p.translate(W*.5,H*.442)
 const radius=Math.min(W*.315,H*.298)
 let s=7;const rnd=()=>{s=(s*16807)%2147483647;return s/2147483647}
 for(let j=0;j<280;j++){
  let x=(rnd()-.5)*W,y=(rnd()-.46)*H,q=rnd()
  p.fillStyle='rgba(242,219,174,'+(.06+.35*q)+')';p.fillRect(x,y,(.6+q)*dpr,(.6+q)*dpr)
  if(q>.96){p.fillRect(x-2*dpr,y,5*dpr,.63*dpr);p.fillRect(x,y-2*dpr,.63*dpr,5*dpr)}
 }
 p.lineWidth=.78*dpr;p.strokeStyle='#d5b37033'
 for(let r of [1,.965,.772,.48]){
  p.beginPath();p.arc(0,0,radius*r,0,Math.PI*2);p.stroke()
 }
 for(let j=0;j<120;j++){
  p.beginPath();p.moveTo(radius*.965,0);p.lineTo(radius*(j%10?j%5?.95:.92:.88),0);p.stroke()
  if(j%30===0){
   p.beginPath();p.moveTo(radius*.83,0);p.lineTo(radius*.98,-5*dpr);p.lineTo(radius*1.05,0);p.lineTo(radius*.98,5*dpr);p.closePath();p.fillStyle='#dcb47175';p.fill()
  }
  p.rotate(Math.PI/60)
 }
 p.strokeStyle='#d5b37025';p.beginPath()
 for(let j=0;j<=8;j++){
  let a=j*Math.PI*.25,r=j%2?.36:.87
  p.lineTo(radius*r*Math.cos(a),radius*r*Math.sin(a))
 }
 p.stroke()
}
function resize(){
 let rect=canvas.getBoundingClientRect();dpr=Math.min(2,devicePixelRatio,2200/rect.width)
 W=canvas.width=Math.round(rect.width*dpr);H=canvas.height=Math.round(rect.height*dpr)
 renderer.setSize(W,H,false);chart()
}
function reset(){yaw=0;roll=-.37;zoom=1;spin=false;$('rotate').setAttribute('aria-pressed','false')}
const choices=[['wood',catalog.woods],['core',catalog.cores],['ring',catalog.rings]]
for(let [key,dict] of choices){
 for(const [id,o] of Object.entries(dict)){
  const b=document.createElement('button');b.dataset[key]=id
  if(key==='wood')b.innerHTML='<i class="swatch" style="--wood:'+o.color+'"></i>'+o.label
  if(key==='core')b.innerHTML='<i class="gem" style="--light:'+o.light+'">'+({unicorn:'✧',dragon:'♦',phoenix:'✹'}[id])+'</i><span><b>'+o.label+'</b><em>'+o.description+'</em></span>'
  if(key==='ring')b.textContent=o.label
  b.onclick=()=>select({...config,[key]:id})
  $(key+'s').appendChild(b)
 }
}
function select(input){
 const next=assemble(input)
 if(current){holder.remove(current.rig);current.dispose()}
 current=next;config=params(input);holder.add(current.rig);holder.position.x=-(current.meta.tip[0]-3.55)/32
 castStart=null;$('cast').disabled=false
 let serial=0,count=1
 for(let [key,dict] of choices){
  const ids=Object.keys(dict)
  serial=serial*ids.length+ids.indexOf(config[key]);count*=ids.length
  document.querySelectorAll('[data-'+key+']').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset[key]===config[key])))
 }
 const wood=catalog.woods[config.wood],core=catalog.cores[config.core],ring=catalog.rings[config.ring]
 $('name').textContent=wood.label+'魔杖'
 $('detail').textContent=core.label+'　✦　'+(config.ring==='none'?'素木握柄':'黄铜'+ring.label)
 $('edition').textContent='Nº '+String(serial+1).padStart(3,'0')+'  /  '+count
 $('profile').textContent=wood.bend===0?'直杖身':(wood.bend>0?'上弯 ':'下弯 ')+Math.abs(wood.bend)+'°'
 $('status').textContent='已选 '+wood.label+' · '+core.label+' · '+ring.label
}
function project(n){
 const p=n.getWorldPosition(new T.Vector3()).project(camera);return [(p.x+1)*W/2,(1-p.y)*H/2]
}
function halo(x,y,r,color,strength){
 if(r<.1||strength<=0)return
 const grad=g.createRadialGradient(x,y,0,x,y,r);grad.addColorStop(0,color);grad.addColorStop(.36,color+'68');grad.addColorStop(1,color+'00')
 g.globalAlpha=clamp(strength);g.fillStyle=grad;g.fillRect(x-r,y-r,r*2,r*2)
}
function render(t,castTime){
 const casting=castTime!==null,ct=casting?castTime:0,duration=catalog.cast.duration,meta=current.meta
 const ar=W/H,focus=casting?smooth(ct/.46)*(1-smooth((ct-1.05)/.45)):0
 let h=Math.max(1.74/ar,1.09)*(1+.31*focus)/zoom
 Object.assign(camera,{left:-h*ar/2,right:h*ar/2,top:h/2,bottom:-h/2})
 const raised=casting?smooth(ct/.72)*(1-smooth((ct-.75)/.125)):0
 camera.position.set(0,h*(-.058+.115*raised),6);camera.updateProjectionMatrix();camera.updateMatrixWorld()
 stand.rotation.set(roll,yaw,.27,'ZYX')
 current.apply(casting?'cast':'idle',casting?ct:fx?t%meta.period:0)
 for(let j=0;j<8;j++)current.nodes['inlay_'+j].visible=fx||casting
 renderer.render(scene,camera)
 g.clearRect(0,0,W,H);g.drawImage(bg,0,0)
 const color=meta.glow,[tx,ty]=project(current.nodes.tip),[gx,gy]=project(current.nodes.grip)
 const power=smooth(ct/.75)*(1-smooth((ct-.875)/.25)),flash=casting?Math.exp(-((ct-.875)**2)/.003):0
 const unit=H/h
 g.save();g.globalCompositeOperation='lighter'
 for(let j=0;j<18;j++){
  let x=(.48+.42*Math.cos(j*6.534+.097*t))*W,y=(.47+.34*Math.sin(3.91*j+.21*t))*H
  halo(x,y,dpr*(2+j%5),'#ffd797',.104+.085*Math.sin(t*1.4+3*j))
 }
 if(fx)halo(tx,ty,unit*(.069+.14*power),color,.18+.36*power)
 g.restore();g.drawImage(renderer.domElement,0,0)
 if(fx||casting){
  g.save();g.globalCompositeOperation='lighter'
  let peak=0
  for(let j=0;j<8;j++){
   let q=current.nodes['inlay_'+j],[x,y]=project(q),m=(q.scale.x-.55)/.63
   peak=m;halo(x,y,unit*(.045+.023*m),color,m*.47)
  }
  halo(tx,ty,unit*(.05+.05*peak+.23*flash),color,.22+.36*peak+.54*power)
  if(casting&&ct<.875){
   for(let j=0;j<23;j++){
    const k=(ct*1.5+j*.618)%1,a=j*2.4+ct*3.1,d=.26*(1-k)**1.5*unit
    const x=tx+Math.cos(a)*d,y=ty+Math.sin(a)*d,s=(1+.7*(j%3))*dpr
    halo(x,y,4*s,color,power*.72);g.fillStyle='#fff6dd';g.globalAlpha=power;g.fillRect(x,y,s,s)
   }
  }
  if(casting&&ct>=.875){
   const f=(ct-.875)/.5,a=Math.atan2(ty-gy,tx-gx)
   for(let j=0;j<36;j++){
    const a0=a+Math.sin(2.4*j)*.74,d=unit*f*(.23+.57*(j%11)/10)
    const x=tx+d*Math.cos(a0),y=ty+d*Math.sin(a0)+unit*.21*f*f
    halo(x,y,unit*.023,color,1-f);g.fillStyle=color;g.globalAlpha=clamp(1-f);g.fillRect(x,y,dpr*2,dpr*2)
   }
  }
  g.globalAlpha=clamp(.25+.57*peak+power);g.fillStyle='#fff3cd'
  const s=unit*(.005+.009*power+.02*flash)
  g.fillRect(tx-s*2,ty-s*.45,s*4,s*.9);g.fillRect(tx-s*.45,ty-s*2,s*.9,s*4)
  g.restore()
 }
}
function tick(now){
 if(window.pauseForExport){requestAnimationFrame(tick);return}
 const dt=Math.min(.06,(now-last)/1000);last=now;secs+=dt
 if(spin&&castStart===null)yaw+=dt*.56
 if(castStart!==null&&secs-castStart>=catalog.cast.duration){castStart=null;$('cast').disabled=false}
 render(secs,castStart===null?null:secs-castStart);requestAnimationFrame(tick)
}
$('restore').onclick=()=>{reset();fx=true;$('glow').setAttribute('aria-pressed','true');select(catalog.default)}
$('shuffle').onclick=()=>select(Object.fromEntries(choices.map(([k,dict])=>{let keys=Object.keys(dict);return [k,keys[Math.floor(Math.random()*keys.length)]]})))
$('glow').onclick=()=>{fx=!fx;$('glow').setAttribute('aria-pressed',String(fx))}
$('cast').onclick=()=>{castStart=secs;$('cast').disabled=true}
$('reset').onclick=reset
$('rotate').onclick=()=>{spin=!spin;$('rotate').setAttribute('aria-pressed',String(spin))}
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY]}
canvas.onlostpointercapture=()=>drag=null
canvas.onpointermove=e=>{if(!drag)return;yaw+=(e.clientX-drag[0])*.009;roll+=(e.clientY-drag[1])*.011;drag=[e.clientX,e.clientY]}
canvas.onwheel=e=>{e.preventDefault();zoom=Math.max(.52,Math.min(3.5,zoom*Math.exp(-e.deltaY*.001)))}
async function output(o,type){
 let body,ext=type
 if(type==='glb')body=await o.glb()
 else if(type==='bbmodel')body=JSON.stringify(o.bb)
 else if(type==='json')body=JSON.stringify(o.meta,null,2)
 else{ext=type==='png'?'png':'emissive.png';body=await new Promise(resolve=>o.canvases[+(type==='emissive')].toBlob(resolve))}
 return {blob:new Blob([body],{type:'application/octet-stream'}),name:o.meta.id+(type==='emissive'?'_':'.')+ext}
}
$('load').onclick=()=>$('file').click()
$('file').onchange=async e=>{
 const file=e.target.files[0];if(!file)return
 const fail=()=>{$('status').textContent='请选择由工坊导出的魔杖配置 JSON'}
 try{
  if(file.size>65536)return fail()
  const data=JSON.parse(await file.text())
  if(data.schema!==catalog.schema)return fail()
  select(params(data));reset()
 }catch{fail()}finally{e.target.value=''}
}
$('save').onclick=async()=>{
 $('save').disabled=true
 try{
  const {blob,name}=await output(current,$('format').value)
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;a.click()
  setTimeout(()=>URL.revokeObjectURL(a.href),15000);$('status').textContent='已生成 '+name
 }catch(err){$('status').textContent='导出失败，请重试';console.error(err)}finally{$('save').disabled=false}
}
select(catalog.default);resize();new ResizeObserver(resize).observe(canvas)
requestAnimationFrame(tick)
window.wandWorkshop={catalog,assemble,select,output,get active(){return current},render}
