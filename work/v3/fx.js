function storm(t,k,x,y){
let surge=win(k,-.03,.08,.46,1.74),wave=1-exp(-k*4)
if(k<0)return
seed=23
g.save();g.globalCompositeOperation='lighter'
glow(x,y,500,.47*surge,green)
for(let j=0;j<35;j++){
let a=TAU*j/35,r=(171+rand()*325)*wave,pts=[]
for(let i=0;i<=37;i++){
let u=i/37,b=a+(.22*sin(3.8*u+t*5+j)+.06*sin(u*14-j+t*8))*u
pts.push([x+r*u*cos(b)*1.4,y+r*u*sin(b)*.78-u*u*65*k])}
alpha(surge*(.2+rand()*.53));sash(pts,rand()*19+5,'#00d07652');sash(pts,rand()*5+1,'#50ff8b');line(pts,ice,.88)
let u=pts[37];star(...u,rand()*6+2,lime)}
alpha(1)
for(let i=0;i<3;i++){let a=cl((k-.09*i)*1.94);alpha((1-a)**1.6);if(a>0){ring(x,y,625*a,ice,3,366*a);ring(x,y,635*a,green,11,365*a);ring(x,494,716*a,green,3,125*a)}}
alpha(1)
seed=28
for(let i=0;i<405;i++){
let a=rand()*TAU,r=(40+rand()*631)*(1-exp(-k*3.6)),l=cl(1-k/(.42+rand()*2.34)),h=rand(),u=x+cos(a)*r,v=y+sin(a)*r*.6+k*k*(rand()-.62)*149
alpha(l);let col=i%6?ice:gold
line([[u,v],[u-cos(a)*h*l*l*66,v-sin(a)*h*l*l*45]],col,1+h*2);glow(u,v,5+h*13,.62,green);if(i%11===0)star(u,v,2+h*7,col)}
alpha(1)
let flash=exp(-k*7.7)
glow(x,y,838,flash*.97);glow(x,y,212,flash*2.1,ice);glow(x,y,830,flash,ice,19)
g.restore()
let a=win(k,.13,.53,1.19,1.94)
skull(t,k,x,y-22*E(k,.1,.6)-52*k,a)
g.save();g.globalCompositeOperation='lighter';alpha(win(k,.42,1.14,1.76,2.38));seed=572
for(let i=0;i<174;i++){let u=rand()*2-1,b=rand(),v=cl((k-.5-b*.7)/1.3),w=x+(117+v*333)*u+23*sin(6*v+i),z=y-95-b*200-v*277
glow(w,z,12,.58,green);if(i%4==0)star(w,z,2+rand()*4)}
g.restore()}
function fx(t){
let k=t-2.08,q=win(t,.12,1.47,1.8,2.31),burst=k<0?0:exp(-k*2.3)+.28*win(k,.26,.58,1.12,1.82),F=cl((t-1.79)/.29),power=q+burst
let [x,y,hx,hy]=pose(t),X=mix(x,ax,F),Y=mix(y,ay,F)
g.save()
let zoom=1+.048*q+.063*burst+.046*win(t,2.04,2.56,3.26,4.35)
g.translate(640+burst*8*sin(127*t),360+burst*6*sin(150*t));g.scale(zoom,zoom);g.translate(-640,-360)
room(t,X,Y,q,burst);actors(t,X,Y,power)
g.save();g.globalCompositeOperation='lighter'
seed=219
if(q>0){
glow(x,y,255,q*.68);glow(hx,hy,173,q*.22)
for(let j=0;j<24;j++){let pts=[]
for(let i=0;i<=42;i++){let u=i/42,a=u*11-t*8+j*.43,w=sin(pi*u)*q*(39+j*3)
pts.push([mix(hx,x,.18+.82*u)+w*cos(a),mix(hy,y,.18+.82*u)+w*.66*sin(a)])}
alpha(q*.64);sash(pts,j%4?1.3:6,j%4?'#92ff918c':'#00ae5540')}
for(let i=0;i<136;i++){
let a=rand()*TAU+t*2.5,w=(rand()+t*.76)%1,r=365*(1-w)*q,pts=[]
for(let j=0;j<=9;j++){let u=r*(1+j*.02);pts.push([x+cos(a-j*.028)*u,y+sin(a-j*.028)*u*.72])}
alpha(w*q);line(pts,i%5?ice:gold,rand()*2);glow(...pts[0],9,.6);if(i%9===0)star(...pts[0],5)}
alpha(1);glow(x,y,82,q*1.4);glow(x,y,274,q,ice,7);glow(x,y,37,q,white);star(x,y,q*16)}
if(t>1.6&&t<2.26){
let pts=Array.from({length:48},(_,i)=>pose(t-i*.0062))
alpha(win(t,1.6,1.8,1.88,2.26))
for(let j=0;j<24;j++){let a=pts.map(([u,v],i)=>[mix(u,hx,.016*j)+sin(i*.29+j)*5,mix(v,hy,.016*j)+cos(j)*3]);sash(a,6,'#1adb5c36');line(a,j%7?'#0dce6760':'#d6ff9db0',1)}
pose(t)}
g.restore()
if(F>0&&k<.37){
g.save();g.globalCompositeOperation='lighter';let fade=1-E(k,.01,.36);alpha(fade)
for(let j=0;j<28;j++){
let pts=[]
for(let i=0;i<=58;i++){
let u=i/58,a=u*13+j+t*23,w=sin(pi*u)*F*(j?(10+j*1.8):6)
pts.push([mix(x,X,u)+w*(cos(a)+sin(2*a)*.16),mix(y,Y,u)+w*(sin(a)+.17*cos(a*3)+rand()*.15)])}
if(!j){for(let [w,col] of [[116,'#04ac4938'],[50,'#00ba4688'],[19,'#2bff77'],[7,white]])line(pts,col,w)}
else {sash(pts,j%5?1:6,j%5?'#91ffcd84':'#17cb5363');line(pts,'#68ff6554',1.3)}}
glow(X,Y,128,.73);g.restore()}
snake(t,x,y,hx,hy,F,win(t,.38,.91,1.98,2.1))
storm(t,k,ax,ay)
g.restore()
rect(0,0,1280,720,'rgba(2,4,10,'+E(t,4.32,4.76)+')')}
function frame(t){g.setTransform(c.width/1280,0,0,c.height/720,0,0);fx(t)}


