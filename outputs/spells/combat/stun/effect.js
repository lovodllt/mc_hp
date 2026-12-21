const cfg={"id": "stun", "release": 1.18, "travel": 0.145, "impact": 1.325, "duration": 3.8, "tint": "#831aff", "target": "torso", "pushBlocks": 4, "pushTime": 0.64, "stunSeconds": 1.5},disarm=cfg.id==='disarm',release=cfg.release,hitTime=cfg.impact,duration=cfg.duration;
const c=document.querySelector('canvas'),pi=Math.PI,TAU=2*pi,{sin,cos,abs,sqrt,exp,pow,atan2}=Math
let g=c.getContext('2d',{alpha:false}),seed=17
const rand=()=> (seed=seed*16807%2147483647)/2147483647,cl=x=>Math.min(1,Math.max(0,x)),mix=(a,b,u)=>a+(b-a)*u,E=(x,a,b)=>{let q=cl((x-a)/(b-a));return q*q*(3-2*q)},win=(x,a,b,d,e)=>E(x,a,b)*(1-E(x,d,e)),sq=x=>x*x,ice='#bcfff2',lime='#baff5b',green='#831aff',jade='#00b778',gold='#ffd38a',white='#ffffff'
function buf(w=1280,h=720,k=1){let m=document.createElement('canvas');m.width=w*k;m.height=h*k;return m}
function alpha(v){g.globalAlpha=cl(v)}
function rect(x,y,w,h,col){g.fillStyle=col;g.fillRect(x,y,w,h)}
function path(p){g.beginPath();for(let [x,y] of p)g.lineTo(x,y)}
function poly(p,col){path(p);g.closePath();g.fillStyle=col;g.fill()}
function line(p,col,w=1){path(p);g.strokeStyle=col;g.lineWidth=w;g.stroke()}
function ring(x,y,r,col,w=1,b=r){g.beginPath();g.ellipse(x,y,r,b,0,0,TAU);g.strokeStyle=col;g.lineWidth=w;g.stroke()}
function grad(x,y,X,Y,...a){let h=g.createLinearGradient(x,y,X,Y);a.forEach((v,i)=>h.addColorStop(i/(a.length-1),v));return h}
let sprites={}
function glow(x,y,w,v,col=green,h=w){
if(v<=.001||w<.1)return
let s=sprites[col];if(!s){s=sprites[col]=buf(256,256);let z=s.getContext('2d'),l=z.createRadialGradient(128,128,0,128,128,128)
;['ff','c0','69','33','18','08','00'].forEach((k,i)=>l.addColorStop([0,.065,.18,.32,.51,.73,1][i],col+k));z.fillStyle=l;z.fillRect(0,0,256,256)}
let a=g.globalAlpha;alpha(a*v);g.drawImage(s,x-w,y-h,w*2,h*2);alpha(a)}
function star(x,y,r,col=ice){glow(x,y,r*3,.48,col);poly([[x-r,y],[x-r*.13,y-r*.14],[x,y-r*1.5],[x+r*.12,y-r*.13],[x+r,y],[x+r*.1,y+r*.14],[x,y+r*1.5],[x-r*.12,y+r*.12]],col)}

function forest(){
let base=buf(1280,720,1.5),old=g;g=base.getContext('2d');g.scale(1.5,1.5)
seed=165
rect(0,0,1280,720,grad(0,0,0,456,'#08111f','#214354','#547686','#8196a0'))
glow(513,112,470,.7,'#beebfc')
function leaf(x,y,r,col,d=55){for(let j=0;j<d;j++){let a=rand()*TAU,w=rand()*r,b=r*(.026+rand()*.12)
rect(x+cos(a)*w,y+sin(a)*w*.54,b,b,col)}}
function trunk(x,y,w,h,dx,col,side,close){
let p=[[x-w*.78,y],[x-w*.45,y-h*.28],[x+dx*.37-w*.48,y-h*.62],[x+dx-w*.29,y-h],[x+dx+w*.26,y-h],[x+dx*.37+w*.45,y-h*.62],[x+w*.44,y-h*.28],[x+w*.91,y]]
poly(p,col)
for(let j=0;j<8;j++){
let v=rand()*.57+.35,r=rand()>.5?1:-1,a=x+v*v*dx,b=y-h*v,d=Math.min(174,w*(1.4+rand()*3.5))*r,z=(.07+rand()*.24)*h
poly([[a,b],[a+d*.43,b-z*.28],[a+d,b-z],[a+d*.39,b-z*.41],[a,b-w*.39]],col)
if(rand()>.34)leaf(a+d,b-z,Math.min(w*1.33,74),col,98)}
g.save();path(p);g.clip()
for(let j=0;j<74;j++){
let u=rand(),b=y-u*h,a=x+dx*u*u,edge=x<530?1:-1
rect(a+edge*(.19+rand()*.37)*w,b,w*.052,h*.18,side);rect(a+(rand()-.5)*w,b,w*.126,h*.12,'#02030a30')}
g.restore()
if(close){for(let k=0;k<13;k++){let a=rand()*4,x0=x+w*(rand()-.5)*2;poly([[x,y-w],[x0-w*.1,y],[x0+w*.07,y]],col);leaf(x0,y-3,w*.56,'#0b191a',26)}}
}
for(let i=0;i<4;i++){
let col=['#375466','#253f4e','#122938','#0b1b25'][i]
for(let j=0;j<72-15*i;j++){
let x=rand()*1380-50,w=(4+rand()*8)*(1+i*.9),y=385+i*18+rand()*28
if(abs(x-620)<i*74)continue
trunk(x,y,w,y+60,(rand()-.5)*118,col,'#8da5bb2f',false)
for(let k=0;k<3;k++)leaf(x,rand()*181-36,53+i*38,col,74)}
rect(0,0,1280,480,grad(0,0,0,465,'#23323b00','#728ca107','#5f80959b'))
}
for(let i=0;i<40;i++){let a=rand()*404+310,b=rand()*42
poly([[a,0],[a+b,0],[a-218+b*2.9,472],[a-218,472]],grad(0,0,0,472,'#c4ebff09','#a0e3ff12','#95cce600'))}
glow(535,121,212,.46,'#b9ddfa');glow(598,365,376,.33,'#81b0b9',160)
rect(0,429,1280,295,grad(0,429,0,720,'#304a55','#111e28','#090d11'))
function stone(x,y,w,h,l){
rect(x,y-h,w,h,grad(x,y-h,x,y,l?'#22323a':'#19282d','#0a151d'))
poly([[x,y-h],[x+7,y-h-6],[x+w+5,y-h-6],[x+w,y-h]],l?'#597381':'#36474e')
rect(x+w-4,y-h,3,h,'#071420')
for(let j=0;j<40;j++)rect(x+w*rand(),y-h*rand(),rand()*6,rand()*5,rand()>.45?'#62777430':'#01030b44')}
for(let s of [-1,1]){
for(let i=0;i<7;i++){let x=640+s*(134+71*i)-35,h=Math.floor(rand()*2+1)
for(let j=0;j<h;j++)stone(x,462-j*31,69,31,true)
leaf(x+34,453-h*31,56,'#12282a',98)}
for(let j=0;j<2;j++){
let x=640+s*(224+j*247),y=481+j*51,w=72+23*j,h=j?7:4
for(let k=0;k<h;k++){stone(x-w/2,y-k*42,w,41,!j);leaf(x+s*w*.42,y-k*42-38,23,'#101e1d',36)}
stone(x-w*.64,y-h*42,w*1.28,15,true)
leaf(x-19,y-h*42-20,44,'#172e29',60)}
}
for(let j=0;j<7;j++){
let y=426+16*1.56**j,v=(y-426)*.56,w=v*3+31
for(let i=-6;i<=6;i++){
let u=640+i*w-w*.5,a=rand()*4
poly([[u+1,y+a],[u+w-2,y+a],[640+(u+w-640)*1.33-3,y+v-1],[640+(u-640)*1.33+2,y+v-1]],['#243441','#1c2b37','#1a2833','#152532','#293b45'][Math.floor(rand()*5)])
rect(u,y+a,w-1,1.2,'#5b6a6e')}}
for(let j=0;j<6400;j++){let y=rand()*290+430,x=rand()*1280
rect(x,y,rand()*22+2,rand()*3,rand()>.26?'#03071039':'#738f962b')}
glow(540,463,318,.38,'#758f96',101)
for(let s of [-1,1]){
for(let i=0;i<3;i++)trunk(640+s*(363+i*138),470+i*50,67+i*45,695,-s*(53+rand()*125),'#071018','#4c636333',true)
for(let j=0;j<2850;j++){
let y=rand()*266+456,x=640+s*(151+rand()*574+(y-456)*1.18),l=rand()*(y-358)*.16
line([[x,y],[x+l*.19,y-l*.7],[x+l*(rand()-.7),y-l]],rand()>.27?'#0b1a19':'#25372e',1+rand()*3)}
for(let i=0;i<34;i++)leaf(640+s*(214+rand()*496),rand()*140-20,99,'#05101a',93)}
for(let i=0;i<34;i++){let a=rand()*259+377,b=rand()*23;poly([[a,0],[a+b,0],[a-199+b*2.8,497],[a-199,497]],grad(0,0,0,497,"#7394bb00","#9acfff09","#699ae300"))}for(let j=0;j<3;j++)glow(640,428+j*24,410,.18,'#99b9ca',36)
for(let [x,y] of [[415,309],[863,309],[272,419],[997,404]]){
rect(x-9,y-30,18,30,'#0c0e15');rect(x-13,y-29,26,4,'#15151a')
rect(x-6,y-24,12,19,'#ffad55');rect(x-2,y-23,4,16,'#fff8bd');glow(x,y-18,105,.68,'#ff9237');glow(x,y-18,29,.91,'#ffca68')}
for(let i=0;i<48000;i++){let x=rand()*1280,y=rand()*720;rect(x,y,1.48,1.48,rand()>.5?'#d7e5f408':'#01070a16')}
g=old;return base}
let bg=forest()
function room(t,x,y,q,b){
g.drawImage(bg,0,0,1280,720);rect(0,0,1280,720,'rgba(0,6,12,'+(.12+.51*q+.28*b)+')')
let l=g.createRadialGradient(640,340,189,640,340,742);l.addColorStop(0,'#00041000');l.addColorStop(1,'#000409c9');rect(0,0,1280,720,l)
seed=38;g.globalCompositeOperation='lighter'
glow(600,453,390,.075,'#8ac6d9',57)
let h=q*.86+b
glow(x,511,396,.49*h,green,81);glow(x,584,191,.23*h,green,307)
for(let i=0;i<230;i++){
let a=rand(),u=rand()-.5
glow(x+u*(152+a*387),503+211*a,rand()*52,rand()*.58*h*(1-abs(u*2)),green,rand()*3)}
for(let u of [150,408,853,1010])glow(u,284,54,(.22*q+.45*b)*(1-abs(u-x)/1100),green,342)
for(let j=0;j<102;j++){
let a=rand()*1280+25*sin(t+j),v=rand()*540+70+14*cos(t*1.43+j)
glow(a,v,rand()*6+1,.62*sq(sin(j+1.6*t)),j%3?'#b0efe3':'#ffba6d')}
g.globalCompositeOperation='source-over'
glow(640-76*knockState(cfg,result,t-hitTime).blocks,508-20*knockState(cfg,result,t-hitTime).blocks,154,.84,'#020508',21)}


// Scalar sweep along the knockback direction. Gaps are measured from the target's back face in blocks.
function resolveCast(cfg, hit, armed, gap, roll, chance) {
 const disarm=cfg.id==='disarm'
 const eligible=disarm&&hit&&armed
 const travel=!disarm&&hit?cfg.pushBlocks:0
 const obstacle=travel>0&&Number.isFinite(gap)&&gap>=0&&gap<=travel
 const distance=obstacle?gap:travel
 const collision=obstacle?cfg.pushTime*(1-Math.sqrt(1-gap/travel)):Infinity
 return {hit,armed,eligible,ejected:eligible&&roll<chance,distance,collision,obstacle}
}
function knockState(cfg,outcome,dt) {
 const u=Math.min(1,Math.max(0,dt/(cfg.pushTime||1)))
 const elapsed=dt-outcome.collision
 return {blocks:Math.min(outcome.distance,(cfg.pushBlocks||0)*u*(2-u)),elapsed,
   stunned:outcome.obstacle&&elapsed>=0&&elapsed<cfg.stunSeconds}
}

const T=THREE
function box(x,y,z,a,b,d,col,lit){let o=new T.Object3D();o.position.set(x,y,z);o.dims=[a,b,d];o.col=col;o.lit=lit;return o}
const stage=new T.Scene(),lens=new T.OrthographicCamera(0,1280,720,0,1,4000);lens.position.z=2000
stage.add(new T.HemisphereLight(0xc9d9ff,0x766372,1.15))
let key=new T.DirectionalLight(0xffd5ac,1.75);key.position.set(-4,5,3);stage.add(key)
let gleam=new T.PointLight(0x43ff7f,0,660);stage.add(gleam)
function group(parent,x,y,z){let a=new T.Group();parent.add(a);a.position.set(x,y,z);return a}
function part(parent,x,y,z,w,h,d,col,lit=false){let o=box(x,y,z,w,h,d,col,lit);parent.add(o);return o}
let wrist=group(stage,0,0,0),stick=group(wrist,0,0,0),sleeve=group(stage,0,0,0)
for(let [y,w,h,col] of [[-165,120,260,0x161525],[-47,128,20,0x373041],[-34,130,6,0xba813e],[-23,111,16,0x282131],[-9,89,24,0xafa392]])part(sleeve,0,y,0,w,h,w,col)
part(wrist,0,-4,0,80,82,74,0x874f3a)
for(let i=0;i<4;i++)part(wrist,-14,27-i*18,39,58,17,28,i%2?0xb97451:0xc28159)
part(wrist,19,21,50,28,57,26,0xe1a575).rotation.z=.52
for(let [y,w,h,col] of [[0,28,148,0x45251c],[-74,36,14,0xb28248],[70,38,15,0xca9851],[86,29,16,0x492312],[98,31,8,0xe2aa57],[153,22,104,0x814728],[255,16,101,0x90532e],[351,11,94,0xa26539],[423,7,53,0x9a5830]])part(stick,0,y,10,w,h,w,col)
for(let i=0;i<3;i++)part(stick,0,115+i*13,21,4,8,2,0xffffff,true)
let victim=group(stage,640,211,-400),hip=group(victim,0,73,0),head=group(hip,0,90,0),arms=[],legs=[]
part(hip,0,41,0,77,93,49,0x343044);part(hip,0,7,0,82,16,55,0x594033)
part(hip,0,7,29,16,13,4,0xd7a451)
part(head,0,30,0,67,67,62,0x282437);part(head,0,28,32,48,42,4,0x100f19)
let eyes=[]
for(let s of [-1,1]){
eyes.push(part(head,s*11,31,35,11,4,3,0xfecd73,true))
let a=group(hip,s*51,77,0),l=group(victim,s*20,74,0);arms.push(a);legs.push(l)
part(a,0,-36,0,25,94,35,0x30293b);part(a,0,-65,0,28,8,38,0xbf8a45);part(a,0,-85,0,22,21,23,0x795449)
part(l,0,-36,0,34,74,38,0x191925)
part(hip,s*21,67,26,9,48,6,0xb78643).rotation.z=-s*.62
}

let easeOut=x=>1-(1-cl(x))**3
for(let s of [-1,1]){
part(hip,s*34,87,0,32,20,61,0x826035).rotation.z=-s*.19
part(hip,s*34,92,0,32,5,64,0xe6b975).rotation.z=-s*.19
part(head,s*29,29,33,7,62,6,0x625064)
part(head,s*22,36,35,5,43,4,0xae8751)
part(head,s*14,50,38,33,6,5,0xc09656).rotation.z=s*.35
part(head,s*20,66,0,12,14,46,0x302c44)
part(hip,s*17,43,27,5,39,5,0x856c44)
part(legs[s>0?1:0],0,-63,4,37,23,46,0x24222c)
}
part(head,0,60,36,12,12,7,0x54d8cc).rotation.z=pi/4
part(hip,0,51,30,14,14,6,0x4bd8b3).rotation.z=pi/4
for(let i=0;i<4;i++){part(sleeve,0,-77-i*27,59,16,16,5,0xc49357).rotation.z=pi/4;part(sleeve,0,-77-i*27,63,9,9,5,0x153438).rotation.z=pi/4}
for(let s of [-1,1])part(sleeve,45*s,-123,61,6,148,6,0x98703e)
for(let i=0;i<9;i++)part(stick,0,136+i*27,10,23-i,4,24-i,i%3===0?0xd6ad61:0x4d2d16)
part(stick,0,73,30,15,15,5,0xffffff).rotation.z=pi/4
let ax=640,ay=337
function sampleKeys(arr,t){
 let j=1;while(j<arr.length-1&&arr[j][0]<t)j++
 let A=arr[j-1],B=arr[j],P=arr[j-2]||A,C=arr[j+1]||B,h=B[0]-A[0],u=cl((t-A[0])/h)
 return A.slice(1).map((v,k)=>{
 let i=k+1,d=(B[i]-v)/h,l=(v-P[i])/(A[0]-P[0]||1),r=(C[i]-B[i])/(C[0]-B[0]||1)
 let m=l*d>0?2*l*d/(l+d):0,n=r*d>0?2*r*d/(r+d):0
 return mix(v,B[i],u*u*(3-2*u))+h*u*(1-u)*((1-u)*m-u*n)})}
const offhand=group(stage,0,0,0),palm=group(offhand,0,0,0),knuckles=[]
let cloth=0x1d2031,leather=0x493529,skin=0xcf8562,brass=0xc39550
part(offhand,0,-212,-8,105,330,96,cloth)
for(let [h,w,b,c] of [[-76,111,10,brass],[-58,114,24,0x272938],[-40,105,9,brass],[-31,79,18,leather]])part(offhand,0,h,0,w,b,w*.81,c)
part(palm,0,4,0,79,72,37,leather)
part(palm,0,2,20,58,48,5,0x352721)
part(palm,0,-2,25,23,23,4,brass).rotation.z=pi/4
part(palm,0,-2,28,15,15,3,0x197c69).rotation.z=pi/4
for(let i=0;i<4;i++){
 let a=group(palm,29-i*19,35,1),len=[32,37,33,25][i],b=group(a,0,len,0)
 part(a,0,len*.5,0,16,len+2,19,leather);part(a,0,len-6,0,16.4,5,20,i==1?brass:0x725038)
 part(b,0,len*.44,0,15,len*.88,16,skin)
 knuckles.push([a,b])}
let thumb=group(palm,31,-2,6);part(thumb,0,16,0,21,39,22,leather);part(thumb,0,47,-5,18,30,19,skin).rotation.x=-.32
// Lengthen the sleeve behind the cuff for the cross-body reach.
part(sleeve,0,-449,0,124,337,116,cloth)
function pose(t){
 let [x,y,hx,hy]=coords(t),a=atan2(hx-x,hy-y),b=Math.acos(cl(Math.hypot(hx-x,hy-y)/Math.hypot(450,10)))-atan2(10,450)
 wrist.position.set(hx,720-hy,300);wrist.rotation.set(0,0,a,'ZXY');stick.rotation.x=-b
 sleeve.position.set(hx,720-hy,300);sleeve.rotation.set(-.16,.12,atan2(1245-hx,885-hy),'ZXY')
 let u=t<release?t*2.9/release:t-release+2.9
 let rise=win(u,.17,.95,2.59,2.97)*(disarm?.09:.8),pull=win(u,.9,1.97,2.64,2.9),grip=E(u,2.39,2.76)
 offhand.visible=rise>.001;offhand.position.set(64+114*rise+115*pull,-218+435*rise-53*pull,245)
 offhand.rotation.set(.025,-.35,-.48-.24*pull,'ZXY')
 palm.rotation.set(-.11-.32*pull,.11+.25*pull,.14-.25*pull)
 thumb.rotation.set(-.39,-.28,-.88+grip*.7)
 knuckles.forEach(([f,d],i)=>{f.rotation.set(-.15-i*.07-grip*.9,0,(i-1.65)*(.205-.16*grip));d.rotation.x=-.16-.33*pull-.81*grip-.12*sin(u*5+i)})
 return [x,y,hx,hy]}

// Timing is in seconds. The first gesture hooks outward, the second drives straight ahead.
function coords(t){
 const A=disarm?[[0,864,389,1111,634],[.21,761,224,1116,465],[.45,957,168,1139,518],[.59,1075,234,1155,531],[.76,889,384,1055,555],[.86,760,419,1025,552],[1.19,866,355,1111,611],[1.95,900,413,1109,649],[2.8,864,389,1111,634]]:
 [[0,864,389,1111,634],[.31,711,464,1052,633],[.64,824,218,1081,513],[.92,961,135,1132,529],[1.05,1061,172,1167,538],[1.18,854,421,1002,529],[1.29,814,388,997,537],[1.54,894,326,1128,646],[2.2,918,459,1155,690],[3.2,864,389,1111,634]]
 let [x,y,hx,hy]=sampleKeys(A,t),u=win(t,release-.19,release,release+.07,release+.44)
 x+=(ax-640)*.24*u;y+=(ay-337)*.35*u
 let d=Math.min(1,443/Math.hypot(x-hx,y-hy))
 return [hx+(x-hx)*d,hy+(y-hy)*d,hx,hy]
}
const weapon=group(stage,0,0,0)
for(let [y,w,h,col] of [[0,8,37,0x533222],[13,10,4,0xffcc69],[47,5,65,0xbc7536],[82,4,17,0xf0c882]])part(weapon,0,y,0,w,h,w,col)
function onTarget(){return abs(ax-640)<85&&ay>229&&ay<524}
const pick=id=>document.getElementById(id)
let result,roll=0,lastState
function prepare(luck){
 roll=luck??(disarm&&onTarget()&&pick('armed').checked?Math.random():0)
 result=resolveCast(cfg,onTarget(),disarm?pick('armed').checked:true,disarm?Infinity:Number(pick('gap').value),roll,disarm?Number(pick('chance').value)/100:0)
}
function blocks(){
 if(disarm)return
 let gap=Number(pick('gap').value)
 if(!Number.isFinite(gap))return
 let R=640-76*gap-64,Y=509-gap*20,S=68
 g.save();seed=787
 for(let j=0;j<3;j++)for(let i=0;i<2;i++){
  let a=R-(i+1)*S,b=Y-(j+1)*S
  poly([[a,b],[a-21,b-12],[a+S-21,b-12],[a+S,b]],'#77818b')
  poly([[a,b],[a-21,b-12],[a-21,b-12+S],[a,b+S]],'#1f2a38')
  rect(a,b,S,S,'#182331');rect(a+2,b+2,S-4,S-4,grad(a,b,a,b+S,'#536272','#334152'))
  rect(a+2,b+2,S-4,3,'#81909c')
  for(let l=0;l<38;l++)rect(a+4+Math.floor(rand()*10)*5.8,b+5+Math.floor(rand()*10)*5.8,6,6,rand()>.5?'#8299aa46':'#1925384d')
 }
 g.restore()
}
function actors(t,x,y,power){
 let dt=t-hitTime
 let {blocks:d,elapsed:j,stunned}=knockState(cfg,result,dt)
 const h=+result.hit,kick=h*win(dt,0,.115,.18,.51),toss=result.ejected&&dt>=0,air=(!disarm&&d>0&&!stunned&&j<0)?Math.sin(pi*cl(dt/cfg.pushTime)):0
 const scale=1-.054*d,sway=stunned?sin(j*8)*.052:0
 victim.position.set(640-76*d,211+20*d+40*air,-400)
 victim.scale.setScalar(scale)
 let stun=stunned?win(j,-.02,.07,cfg.stunSeconds-.13,cfg.stunSeconds):0
 hip.position.set(disarm?20*kick:0,73-11*stun,0)
 hip.rotation.z=(disarm?-.14:.21)*kick+sway
 head.rotation.x=.29*stun;head.rotation.z=-.31*kick+.22*stun-.04*sin(t*4)
 arms.forEach((a,i)=>{
  a.rotation.z=(i?1:-1)*((i?.21:.51)+.78*kick-.1*stun)
  legs[i].rotation.z=(i?1:-1)*(.49*air+.25*stun)
  legs[i].position.y=74-5*stun;eyes[i].visible=!stunned
 })
 weapon.visible=result.armed
 let q=arms[0].localToWorld(new T.Vector3(0,-85,0))
 weapon.position.copy(q);weapon.rotation.z=.69-.49*stun
 if(toss){weapon.position.set(546-678*dt,287+894*dt-1060*dt*dt,330);weapon.rotation.z=.69+dt*17.8}
 weapon.scale.setScalar(toss?1+1.71*E(dt,0,.92):scale)
 lastState={...result,d,stunned,elapsed:j}

stage.updateMatrixWorld(true)
let faces=[]
stage.traverseVisible(o=>{
if(!o.dims)return
let [w,h,d]=o.dims.map(v=>v*.5),a=o.matrixWorld.elements
let P=Array.from({length:8},(_,i)=>{let X=i&1?w:-w,Y=i&2?h:-h,Z=i&4?d:-d;return [a[0]*X+a[4]*Y+a[8]*Z+a[12],720-a[1]*X-a[5]*Y-a[9]*Z-a[13],a[2]*X+a[6]*Y+a[10]*Z+a[14]]})
for(let i=0;i<3;i++){
let s=a[4*i+2]>0?1:-1,B=s>0?1<<i:0,H=1<<((i+1)%3),V=1<<((i+2)%3),q=[B,B+H,B+H+V,B+V].map(k=>P[k])
let dx=a[4*i]*s,dy=a[4*i+1]*s,dz=a[4*i+2]*s
if(dz<.001)continue
let lx=x-a[12],ly=720-y-a[13],l=sqrt(lx*lx+ly*ly+3600),lit=power*Math.max(.06,(lx*dx+ly*dy+60*dz)/l)*Math.min(1,160000/(l*l))
let amp=o.lit?1:.54+Math.max(0,-dx*.48+dy*.64+dz*.36)
let C=[16,8,0].map((k,j)=>(o.col>>k&255)*amp+lit*(disarm?[215,4,11]:[119,33,241])[j])
faces.push([q.reduce((s,p)=>s+p[2],0)/4,q,'rgb('+C.join(',')+')'])
}})
for(let [,f,col] of faces.sort((a,b)=>a[0]-b[0]))poly(f,col)

}

const hot=disarm?'#fb0014':'#7617ff',edge=disarm?'#ff1c29':'#b656ff',core=disarm?'#ffb1a7':'#efd6ff'
function burst(x,y,r,energy){
 g.save();alpha(energy);glow(x,y,r*3,.6,hot);glow(x,y,r*1.12,.92,edge);glow(x,y,r*.49,1,white)
 glow(x,y,r*3.4,.82,edge,r*.067);glow(x,y,r*.12,.61,core,r*1.73)
 g.translate(x,y);g.rotate(.36);star(0,0,r*.26,core);g.restore()
}
function trace(points,w,a,col=hot){
 g.save();g.lineCap='round';g.lineJoin='round'
 for(let [c,s,q] of [[col,5,.057],[col,2.55,.21],[col,1,.86],[core,.31,.92]]){
  alpha(q*a);line(points,c,s*w)
 }g.restore()
}
function charge(t,x,y,q){
 if(q<=0)return
 seed=914
 for(let i=0;i<58;i++){
  let v=(t*1.58+rand())%1,a=rand()*TAU+t*1.81,r=(1-v)**1.5*(61+rand()*143)
  let p=x+cos(a)*r,b=y+sin(a)*r*.8
  alpha(q*sin(pi*v));line([[p,b],[p+cos(a)*9,b+sin(a)*8]],i%3?edge:core,rand()*2+.56)
  glow(p,b,4+rand()*9,.75,hot)
 }
 alpha(1)
 for(let i=0;i<(disarm?2:3);i++){
  let P=[]
  for(let j=0;j<=38;j++){
   let v=j/38,a=t*10+TAU*i/(disarm?2:3)+v*3.58,r=11+v*71*q
   P.push([x+r*cos(a)+v*58,y+r*sin(a)*.69+v*49])
  }
  trace(P,1+i*.38,q*.76)
 }
 for(let i=0;i<7;i++){
  let P=[]
  for(let j=0;j<=20;j++){
   let [a,b]=coords(Math.max(0,t-.164*(1-j/20)));P.push([a+sin(i*4+j*.1)*i,b+cos(i+j*.1)*i])
  }trace(P,1.31,q*.32)
 }
 burst(x,y,28+44*q,q)
}
function shotPath(a,b,x,y,u){
 let d=sin(pi*u)
 return [mix(a,x,u)+d*(disarm?-61:9),mix(b,y,u)+d*(disarm?-88:14)]
}
function jet(t,x,y){
 let u=(t-release)/cfg.travel
 if(u<=0||u>2.08)return
 let [a,b]=coords(release),front=cl(u),rear=cl((u-.47)/1.61)
 const at=v=>shotPath(a,b,x,y,v)
 for(let i=-2;i<=2;i++){
  let P=[]
  for(let j=0;j<56;j++){
   let v=mix(rear,front,j/55),[p,h]=at(v),r=(i===0?0:(disarm?13:19))*sin(pi*j/55)
   let theta=v*(disarm?9:16)-t*21+i*1.39
   P.push([p+r*cos(theta),h+r*sin(theta)])
  }
  trace(P,i===0?9:2.31,(i===0?1:.77)*(1-rear),i%2?edge:hot)
 }
 if(u<1){
  let [p,h]=at(front);burst(p,h,69,.99)
  if(disarm){
   let P=[]
   for(let j=-22;j<=22;j++)P.push([p+j*j*.168,h+j*3])
   trace(P,4,.95,edge)
  }else for(let i=0;i<3;i++){alpha(.6);ring(p+i*29,h,16+8*i,edge,3,40+10*i)}
  alpha(1)
 }
}
function strike(k,x,y){
 if(k<0)return
 let flash=exp(-9.5*k),a=1-E(k,.15,.89)
 if(a>0){
  seed=421
  for(let i=0;i<114;i++){
   let b=rand()*TAU,r=36+rand()**2*427,h=rand()*2+.36
   let point=v=>[x+r*cos(b)*(1-exp(-4.81*v)),y+.81*r*sin(b)*(1-exp(-4.81*v))+v*v*195]
   let B=point(k),A=point(Math.max(0,k-.056*h))
   alpha(a*(.46+.54*rand()));line([A,B],i%4?edge:core,h)
   glow(...B,h*6,.83,hot)
  }
  alpha(1)
  for(let i=0;i<3;i++){
   let u=cl((k-.049*i)/.54),r=(1-(1-u)**3)*(disarm?191:314)
   if(u<=0||u>=1)continue
   g.save();g.translate(x,y);g.rotate(disarm?-.58+i*.69:0)
   for(let w of [13,2.2]){
    alpha((1-u)*(w>3?.09:.9));ring(0,0,r,i?hot:edge,w,disarm?r*.48:r*.89)
   }g.restore()
  }
  burst(x,y,173*flash+29,a)
 }
 if(result.ejected&&k<.98){
  for(let i=0;i<3;i++){
   let P=[]
   for(let j=0;j<=34;j++){
    let f=Math.max(0,k-(34-j)*.006)
    P.push([546-678*f+i*7*sin(f*30),433-894*f+1060*f*f+i*7*cos(f*30)])
   }
   trace(P,i?1.41:3.82,.67,i?edge:hot)
  }
  let X=546-678*k,Y=433-894*k+1060*k*k
  glow(X,Y,86,.39,edge);star(X,Y,12,core)
 }else if(!disarm&&result.hit){
  let {elapsed:j,stunned,d}=lastState,X=640-76*d,Y=509-20*d
  let r=E(k,0,.56)
  alpha(win(k,0,.04,.22,.6));ring(X,Y,202*r,edge,2,37*r);glow(X,Y,193,.65,hot,35)
  if(j>=0&&j<.58){
   seed=918;let a=1-E(j,.09,.58)
   alpha(a);glow(X-57,Y-102,113,.65*a,hot)
   for(let i=0;i<34;i++){
    let v=rand(),f=rand()*110
    let px=X-63+j*f*2,py=Y-183+147*v+j*j*322-j*f*2
    alpha(a);rect(px,py,4,5,i%4?'#ced2df':edge)
   }
  }
  if(stunned){
   alpha(win(j,0,.08,cfg.stunSeconds-.11,cfg.stunSeconds))
   let y=Y-242*(1-.054*d)
   ring(X,y,47,edge,1.5,12)
   for(let i=0;i<4;i++){let a=j*5+i*1.57;star(X+47*cos(a),y+12*sin(a),7.5+2*sin(a),core)}
  }
 }
 alpha(1)
}
function info(t){
 const k=t-hitTime
 let label=k<0?(t<release?'蓄力':'施放'):!result.hit?'未命中':
 disarm?(!result.armed?'空手 · 不判定缴械':result.ejected?'缴械成功 · 魔杖飞出':'抵抗缴械 · 保留武器'):
 lastState.stunned?'撞墙眩晕  '+Math.max(0,cfg.stunSeconds-lastState.elapsed).toFixed(1)+' s':
 lastState.elapsed>=0?'恢复行动':k<cfg.pushTime?'击退中':'击退结束 · 未眩晕'
 g.save()
 g.fillStyle='rgba(6,9,20,.83)';g.fillRect(34,34,336,60)
 rect(34,34,5,60,edge);g.font='bold 23px "Microsoft YaHei",sans-serif';g.fillStyle=core;g.fillText(label,54,73)
 if(window.caption){rect(34,97,336,41,'#0b111dc9');g.font='18px "Microsoft YaHei"';g.fillStyle='#efe2ce';g.fillText(window.caption,53,125)}
 g.restore()
}

function frame(t){
 g.setTransform(c.width/1280,0,0,c.height/720,0,0)
 let k=t-hitTime,p=t/release,q=(.29+.71*E(p,.04,1))*win(t,0,.19,release,release+.105),b=k<0?0:exp(-5.47*k)
 let [x,y]=pose(t),X=disarm&&result.hit&&result.armed?546:ax,Y=disarm&&result.hit&&result.armed?433:ay
 let [u,v]=shotPath(x,y,X,Y,cl((t-release)/cfg.travel)),z=1+.026*q+.042*b
 g.save();g.translate(640+sin(k*121)*6*b,360+cos(k*85)*5*b);g.scale(z,z);g.translate(-640,-360)
 room(t,u,v,q,b);blocks();actors(t,u,v,q*.82+b*1.11)
 g.globalCompositeOperation='lighter'
 charge(t,x,y,q);jet(t,X,Y);strike(k,X,Y)
 g.restore();info(t)
 rect(0,0,1280,720,'rgba(4,7,13,'+E(t,duration-.36,duration)+')')
}
window.shot=factor=>{playing=false;frame(release*factor);return c.toDataURL('image/jpeg',.94).split(',')[1]}

let start=0,speed=1,playing=false,loop=false,audio=document.querySelector('audio'),mute=false
const go=pick('go'),slow=pick('slow'),looping=pick('looping'),music=pick('music'),track=pick('track')
function cast(reuse=false){
 if(!reuse)prepare()
 start=performance.now();playing=true;audio.pause();audio.currentTime=0
 if(!mute&&speed===1)audio.play().catch(()=>{})
}
c.onpointerdown=e=>{let a=c.getBoundingClientRect();ax=cl((e.clientX-a.left)/a.width)*1280;ay=cl((e.clientY-a.top)/a.height)*720;cast()}
go.onclick=()=>{ax=640;ay=337;cast()}
window.onkeydown=e=>{if(e.code=='Space'&&e.target===document.body){e.preventDefault();cast(true)}}
slow.onclick=()=>{speed=speed===1?.25:1;slow.textContent=speed===1?'慢放':'恢复原速';cast(true)}
looping.onclick=()=>{loop=!loop;looping.textContent='循环 · '+(loop?'开':'关');if(loop)cast()}
music.onclick=()=>{mute=!mute;audio.muted=mute;music.textContent='音效 · '+(mute?'关':'开')}
track.oninput=()=>{audio.pause();playing=false;frame(track.value/1000)}
function resetCase(){
 playing=false;audio.pause();ax=640;ay=337
 if(disarm){pick('odds').textContent=pick('chance').value+'%';pick('chance').disabled=!pick('armed').checked}
 prepare();frame(0);track.value=0
}
document.querySelectorAll('section input,section select').forEach(e=>e.oninput=resetCase)
function tick(now){
 if(playing){
  let t=Math.max(0,now-start)*speed/1000
  if(t>=duration){if(loop)cast();else{playing=false;frame(duration-.37);track.value=(duration-.37)*1000}}
  else{frame(t);track.value=t*1000}
 }
 requestAnimationFrame(tick)
}
prepare();frame(0);requestAnimationFrame(tick)
