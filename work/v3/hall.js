const c=document.querySelector('canvas'),pi=Math.PI,TAU=2*pi,{sin,cos,abs,sqrt,exp,pow,atan2}=Math
let g=c.getContext('2d',{alpha:false}),seed=17
const rand=()=> (seed=seed*16807%2147483647)/2147483647,cl=x=>Math.min(1,Math.max(0,x)),mix=(a,b,u)=>a+(b-a)*u,E=(x,a,b)=>{let q=cl((x-a)/(b-a));return q*q*(3-2*q)},win=(x,a,b,d,e)=>E(x,a,b)*(1-E(x,d,e)),sq=x=>x*x,ice='#bcfff2',lime='#baff5b',green='#0bff88',jade='#00b778',gold='#ffd38a',white='#ffffff'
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
function env(){
let original=g,hall=buf(1280,720,1.5);g=hall.getContext('2d');g.scale(1.5,1.5)
rect(0,0,1280,720,grad(0,0,0,496,'#060e22','#253863','#6594aa'))
function lancet(x,y,w,h){g.save();g.translate(x,y);g.scale(w/80,h/290);g.beginPath();g.moveTo(-40,0);g.lineTo(-40,-210);g.quadraticCurveTo(-40,-258,0,-290);g.quadraticCurveTo(40,-258,40,-210);g.lineTo(40,0);g.fillStyle=grad(0,0,0,-290,'#152039','#5691b3','#253561');g.fill();g.strokeStyle='#111728';g.lineWidth=9;g.stroke();g.clip()
for(let j=-9;j<4;j++){line([[-40,40*j],[40,40*j-110]],'#18263e',2);line([[40,40*j],[-40,40*j-110]],'#18263e',2)}
for(let i of [-23,0,23])rect(i-2,-290,4,290,'#0c1526')
ring(0,-216,24,'#dcb979',2);ring(0,-216,18,'#26304e',5);g.restore()}
for(let i=-1;i<2;i++)lancet(640+i*62,430,57,217-abs(i)*27)
for(let s of [-1,1])for(let i=0;i<5;i++)lancet(640+s*(165+116*i),413,90,372+i*24)
g.save();g.translate(640,118)
for(let i=0;i<24;i++){g.rotate(pi/12);let t=i%2?'#4496aa':'#648bcc'
poly([[0,0],[-14,-95],[0,-122],[14,-95]],t);poly([[0,-54],[-9,-79],[0,-97],[9,-79]],i%2?'#314571':'#35748e')
line([[-14,-95],[0,-122],[14,-95],[0,-42],[-14,-95]],'#111f37',4)
ring(0,-102,5,'#e5bc7a',2);star(0,-81,3,gold)}
for(let i=0;i<12;i++){g.rotate(pi/6);ring(0,-40,14,'#111a30',5,33);ring(0,-40,11,'#c5a97e',1.3,30)}
for(let r of [10,32,74,117,127,138]){ring(0,0,r,'#10172a',7);ring(0,0,r+3,'#bc9468',1)}
star(0,0,17);g.restore()
for(let s of [-1,1]){
g.save();g.translate(640,0);g.scale(s,1)
for(let j=0;j<4;j++){
let x=[123,236,398,601][j],w=[32,54,86,142][j],bot=[427,449,494,562][j]
for(let q=0;q<3;q++){let l=x-w*.5+q*w*.33;rect(l,0,w*.34,bot,grad(l,0,l+w*.34,0,'#42506a','#1a263e','#080b18'))}
for(let k=0;k<17;k++){let y=bot-k*w*.62;rect(x-w/2,y,w,2,'#080e1b');rect(x-w/2,y+2,w,.8,'#435073')}
for(let k of [0,.12,.25,1,1.09,3.8,3.95,4.15]){
let a=w*(.86+(k%1)*.54)
rect(x-a/2,bot-w*k-w*.1,a,w*.12,grad(x-a/2,0,x+a/2,0,'#41445b','#161729','#070915'))
rect(x-a/2,bot-w*k-w*.1,a,1.7,'#897054')}
if(j==1||j==3){let a=x+9,b=w*.51
poly([[a-b,-5],[a+b,-5],[a+b,175],[a,221],[a-b,175]],grad(a-b,0,a+b,0,'#180f25','#611e3c','#281329','#501830'))
for(let k of [.72,.87])line([[a-b*k,0],[a-b*k,169],[a,169+43*k],[a+b*k,169],[a+b*k,0]],'#ac8057',1.4)
star(a,115,b*.51,'#bd9761');ring(a,115,b*.5,'#c59562',1.4,b*.88)}
}
for(let j=0;j<3;j++){
let x=142+j*119;g.beginPath();g.moveTo(x,230);g.quadraticCurveTo(x,65,x+54,-10);g.strokeStyle='#12192e';g.lineWidth=14;g.stroke();g.strokeStyle='#5b5670';g.lineWidth=2;g.stroke()}
g.restore()}
g.globalCompositeOperation='lighter';glow(640,134,352,.52,'#678dcb')
for(let j=0;j<43;j++){let x=rand()*840+208,w=rand()*38+4;poly([[x,-10],[x+w,-10],[x-145+w*2,465],[x-145,465]],grad(0,0,0,475,'#b4efff00','#83ccff09','#b5dfff00'))}
g.globalCompositeOperation='source-over'
let reflection=buf();reflection.getContext('2d').drawImage(hall,0,0,1280,720)
rect(0,425,1280,300,grad(0,425,0,720,'#152333','#182338','#080d1a'))
for(let y=425;y<720;y+=2){alpha(.25*rand()+.09);g.drawImage(reflection,0,Math.max(0,424-(y-425)*1.38),1280,3,rand()*9-4,y,1280,2)}alpha(1)
for(let j=-14;j<=14;j++)line([[640+j*34,425],[640+j*212,720]],'#070e1d',2)
for(let i=0;i<10;i++){let y=409+16*1.405**i;rect(0,y,1280,2,'#070d18');rect(0,y+2,1280,1,'#39516b')}
for(let s of [-1,1]){
for(let j of [0,9,16])line([[640+s*(92+j*.26),425],[640+s*(439+j),720]],'#b78b59',1.6)
for(let i=0;i<5;i++){let x=[0,123,236,398,601][i],w=[0,32,54,86,142][i],bot=[0,427,449,494,562][i]
if(!i)continue;let a=640+s*x;rect(a-w*.72,bot-42,w*1.44,43,grad(a-w*.72,0,a+w*.72,0,'#202e46','#111728','#060918'));rect(a-w*.74,bot-44,w*1.48,3,'#65576a')
for(let y of [bot-38,bot-10])rect(a-w*.72,y,w*1.44,3,'#090f1c')}
}
for(let i=2;i>=0;i--){let r=162+i*27,y=501+i*15;poly([[640-r,y],[640+r,y],[640+r+17,y+14],[640-r-17,y+14]],'#0e1421');rect(640-r,y,r*2,2,'#b2895d')}
for(let i=0;i<17000;i++){let x=rand()*1280,y=rand()*720;rect(x,y,rand()*(y>425?18:3),1,rand()<.5?'#c0d8ff0d':'#0000001c')}
g=original;return hall}
const hall=env()
function room(t,x,y,q,burst){
g.drawImage(hall,0,0,1280,720)
rect(0,0,1280,720,'rgba(1,3,16,'+(.15+.38*q)+')')
seed=431
for(let j=0;j<36;j++){let k=j%2?1:-1,u=640+k*(116+rand()*508),v=rand()*376+9+sin(t*1.8+j)*6,w=1+rand()*3
rect(u-w,v,w*2,w*7,'#e7bb83');glow(u,v,13*w,.58,'#ff9230');glow(u,v-3,2*w,.98,'#ffed9d',4*w)}
g.globalCompositeOperation='lighter'
for(let s of [-1,1]){
for(let i=0;i<3;i++){let a=640+s*[204,348,530][i],b=[338,345,334][i];let p=1+i*.4
rect(a-5*p,b,10*p,22*p,'#773d17');glow(a,b,87*p,.62,'#ff7627');glow(a,b,15*p,1,'#ffad38',39*p);star(a,b,7*p,'#fff4bf');glow(a,575,40*p,.21,'#ff8d39',198)}
for(let a of [124,237,396,601]){let u=640+s*a;glow(u,274,42,(q*.38+.69*burst)*(1-abs(u-x)/1600),green,515)}
}
glow(640,423,329,.18,'#7bbdff',116)
for(let i=0;i<137;i++){let a=rand()*1280,b=(rand()*720+720-t*(8+rand()*14))%720;glow(a,b,rand()*5,.53,gold)}
let p=burst+q*.78;glow(x,565,376,p*.57,green,131)
for(let i=0;i<175;i++){let u=rand()*2-1,v=rand(),a=x+u*(74+v*258);glow(a,492+v*237,rand()*98,p*.44*(1-abs(u)),green,1+rand()*4)}
g.globalCompositeOperation='source-over'
let vig=g.createRadialGradient(640,345,215,640,345,758);vig.addColorStop(0,'#01031300');vig.addColorStop(1,'#010310d8');rect(0,0,1280,720,vig)}

