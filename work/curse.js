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
for(let i=0;i<3;i++)part(stick,0,115+i*13,21,4,8,2,0x75efad,true)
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
let ease=x=>(x=cl(x),x*x*(3-2*x)),E=(t,a,b)=>ease((t-a)/(b-a))
let poses=[[0,1122,654,.81,.54],[.32,1170,705,1.05,.65],[.78,1135,547,.25,.29],[.98,1129,531,.19,.26],[1.16,998,567,1.05,.84],[1.29,1070,593,.83,.58],[1.78,1081,596,.87,.57],[2.72,1147,697,1,.63],[3.2,1122,654,.81,.54]]
function pose(t){
let j=1;while(j<poses.length-1&&poses[j][0]<t)j++
let a=poses[j-1],b=poses[j],u=E(t,a[0],b[0]),[,x,y,z,l]=a.map((v,i)=>v+(b[i]-v)*u)
let aim=E(t,.97,1.16)*(1-E(t,1.6,2.6))
z+=aim*(Math.atan2(x-ax,y-ay)-1.02)*.65
wrist.position.set(x,720-y,300);wrist.rotation.set(0,-.22,z,'ZXY');stick.rotation.x=-l
sleeve.position.set(x,720-y,300);sleeve.rotation.set(-.39,.14,.49+(z-.8)*.38,'ZXY')
let p=stick.localToWorld(new T.Vector3(0,450,10));return [p.x,720-p.y,p.z]}
function frame(t){
seed=42
let k=t-1.36,hit=k<0?0:Math.exp(-k*6),f=cl((t-1.13)/.23),charge=E(t,.17,1.08)*(1-E(t,1.14,1.49)),fade=1-E(t,1.36,1.56)
let fall=E(t,1.4,2.1)*(1-E(t,2.96,3.02))*(Math.abs(ax-640)<70&&ay>252&&ay<516?1:0)
hip.position.y=73-44*fall;hip.rotation.z=-1.54*fall+.13*sin(fall*3.14);head.rotation.z=-.32*sin(fall*3.14)-.045*sin(t*5)
arms.forEach((a,i)=>{a.rotation.z=(i?1:-1)*(.15+.52*sin(fall*3.14))-fall*(i?.22:.08);legs[i].rotation.z=-fall*1.45;legs[i].position.y=74-54*fall;eyes[i].visible=fall<.01})
let [x,y,z]=pose(t),X=x+(ax-x)*f,Y=y+(ay-y)*f
g.save()
let punch=E(t,1,1.16)*(1-E(t,1.19,1.53)),zoom=1+.052*charge+.036*punch+.025*hit
g.translate(640+hit*9*sin(121*t),360+hit*7*cos(t*181));g.scale(zoom,zoom);g.translate(-640,-360)
g.drawImage(bg,0,0);g.fillStyle='rgba(2,4,16,'+(.18+.43*charge+.24*fall)+')';g.fillRect(0,0,1280,720)
for(let s of [-1,1])for(let v of [9,14])glow(640+s*3250/v,360-690/v,750/v,.43,'255,123,38')
let vig=g.createRadialGradient(640,330,148,640,330,740);vig.addColorStop(0,'#00000000');vig.addColorStop(1,'#020310c9');g.fillStyle=vig;g.fillRect(0,0,1280,720)
gleam.position.set(X,720-Y,z*(1-f)-240*f);gleam.intensity=charge*87000+hit*285000
r.render(stage,lens);g.drawImage(r.domElement,0,0)
g.globalCompositeOperation='lighter'
for(let i=0;i<130;i++)glow(rand()*1280,(rand()*720+700-t*11)%720,rand()*2.8,.26,'255,205,130')
glow(x,y,178,charge*.72);glow(x,y,43,charge*1.6);glow(x,y,13,charge*3,'194,255,212')
for(let j=0;j<66;j++){
let u=(rand()+t*.94)%1,a=j*2.4+u*2.5+t,r0=(1-u)*(80+rand()*128)*charge
let pts=[]
for(let i=0;i<9;i++){let w=r0+i*.012*r0;pts.push([x+w*cos(a-i*.035),y+w*sin(a-i*.035)*.82])}
line(pts,'rgba(87,255,157,'+charge*u*.67+')',rand()*2);glow(...pts[0],4,charge*u)}
if(t>1.025&&t<1.39){
for(let j=0;j<12;j++){let pts=[];for(let i=0;i<=24;i++){let [u,v]=pose(t-i*.005);pts.push([u+j*sin(i*.33+j),v+j*cos(i*.25)])}
line(pts,'rgba(46,255,115,'+E(t,1.03,1.15)*fade*.10+')',j?3:10)}pose(t)}
if(f>0&&fade){
let start=E(t,1.32,1.53)
for(let j=0;j<19;j++){
let pts=[]
for(let i=0;i<=72;i++){
let u=i/72,v=start+(1-start)*u,ang=v*10+t*18+j*2.4,amp=sin(Math.PI*u)*(j?(8+j*1.63):5)*f
pts.push([x+(X-x)*v+amp*(cos(ang)+.24*sin(ang*3)),y+(Y-y)*v+amp*(sin(ang)+.22*cos(ang*2.4)+.12*rand())])}
if(!j)for(let [w,o] of [[109,.045],[65,.09],[37,.23],[19,.52],[9,1],[4,1]])line(pts,'rgba('+(w<=9?'193,255,203':'5,255,53')+','+o*fade+')',w)
else line(pts,'rgba(32,255,99,'+(.56-j*.023)*fade+')',1+rand()*3)}
glow(X,Y,214,fade*.82);glow(X,Y,66,fade*2)}
if(k>=0){
glow(ax,ay,640,hit*1.7);glow(ax,ay,135,hit*3,'189,255,210')
g.save();g.translate(ax,ay);g.scale(1,.055);glow(0,0,660,hit*1.8,'163,255,191');g.restore()
for(let i=0;i<165;i++){
let a=rand()*6.283,b=(1-Math.exp(-k*6))*(20+rand()*316),o=cl(1-k/(.24+rand()*1.12)),u=ax+b*cos(a),v=ay+b*sin(a)-k*k*96
line([[u,v],[u-cos(a)*hit*130,v-sin(a)*hit*130]],'rgba(83,255,114,'+o*.85+')',rand()*3);glow(u,v,6,o)}
for(let i=0;i<29;i++){let a=rand()*6.28,b=rand()*114;glow(ax+cos(a+k)*b,ay+sin(a)*b-k*125,72,.085*E(k,0,.2)*(1-E(k,.24,1.36)),'20,186,99')}}
g.restore()}
let ac,bus,enabled=false
function sound(){
if(bus)bus.disconnect()
if(!enabled||speed!==1)return
ac??=new AudioContext();ac.resume();bus=ac.createGain();bus.gain.value=.27;bus.connect(ac.destination)
function note(at,len,lo,hi,vol,noise=false){
let b=ac.currentTime+at,src=noise?ac.createBufferSource():ac.createOscillator(),gain=ac.createGain(),filter=ac.createBiquadFilter()
if(noise){let buf=ac.createBuffer(1,Math.ceil(ac.sampleRate*len),ac.sampleRate),data=buf.getChannelData(0);for(let i=0;i<data.length;i++)data[i]=Math.random()*2-1;src.buffer=buf;filter.type='bandpass';src.connect(filter);filter.connect(gain)}else src.connect(gain)
let hz=noise?filter.frequency:src.frequency;hz.setValueAtTime(lo,b);hz.exponentialRampToValueAtTime(hi,b+len)
gain.gain.setValueAtTime(.0001,b);gain.gain.exponentialRampToValueAtTime(vol,b+len*(at<1?.8:.06));gain.gain.exponentialRampToValueAtTime(.0001,b+len);gain.connect(bus);src.start(b);src.stop(b+len)}
note(.04,1.12,53,118,.36);note(.32,.86,170,1550,.48,true);note(1.09,.42,3500,210,.95,true);note(1.13,.34,790,96,.29);note(1.34,.64,116,29,.88);note(1.35,.31,4700,150,.94,true);note(1.41,1.09,706,270,.18,true)}
let renderPose=frame;frame=t=>{renderPose(t);g.fillStyle="rgba(3,5,10,"+(E(t,2.7,2.96)*(1-E(t,3.02,3.2)))+")";g.fillRect(0,0,1280,720)};let start=performance.now(),speed=1,playing=true,loop=false
function cast(){start=performance.now();playing=true;enabled=true;sound()}
c.onpointerdown=e=>{let a=c.getBoundingClientRect();ax=(e.clientX-a.left)*1280/a.width;ay=(e.clientY-a.top)*720/a.height;cast()}
go.onclick=cast;onkeydown=e=>{if(e.code=='Space'){e.preventDefault();cast()}}
slow.onclick=()=>{speed=speed==1?.25:1;slow.textContent=speed==1?'0.25× 慢放':'1× 原速';cast()}
repeat.onclick=()=>{loop=!loop;repeat.textContent=loop?'循环 开':'循环 关';if(loop)cast()}
track.oninput=()=>{bus?.disconnect();playing=false;frame(track.value/1000)}
function tick(now){if(playing){let t=cl((now-start)*speed/3200)*3.2;frame(t);track.value=t*1000;if(t>=3.2){if(loop)cast();else playing=false}}requestAnimationFrame(tick)}requestAnimationFrame(tick)


