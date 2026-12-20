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
glow(640,508,154,.84,'#020508',21)}

