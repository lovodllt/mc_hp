const mist=SPRITES.map(str=>{let s=new Image();s.src='data:image/webp;base64,'+str;return s}),ready=Promise.all(mist.map(s=>s.decode()))
function apparition(name,u,x,y,w,v,roll){
if(v<=.001)return
g.save();g.translate(x,y);g.rotate(roll);let f=cl(u)*(name?49:35),i=Math.floor(f)+(name?0:50)
g.globalCompositeOperation='source-over';glow(0,-18,w*.7,v*.99,'#010e0c',w*.51)
if(name)glow(0,0,w*.58,v*.96,"#000508");g.globalCompositeOperation='lighter';alpha(v*(1-(f%1)));g.drawImage(mist[i],-w/2,-w/2,w,w)
if(f%1>.001){alpha(v*(f%1));g.drawImage(mist[i+1],-w/2,-w/2,w,w)}
g.restore()}
function trail(a,b,r,t,v,steps=28){
let dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)+.01
for(let i=0;i<steps;i++){
let s=i/steps,z=s*10+t*6,pts=[]
for(let j=0;j<=53;j++){
let u=j/53,f=sin(u*pi),w=(.73*sin(9*u+z)+.32*sin(16*u-z*1.5)+.14*sin(29*u+z+.38*sin(t*9+i))+.044*cos(61*u+i*3))*r*f*(.2+s)
pts.push([a[0]+dx*u+w*dy/L,a[1]+dy*u-w*dx/L])}
alpha(v*(i%8?.16:.49));line(pts,i%8?'#20e786':'#cafbcc',i%8?.96:1.15)
if(i%3===0){alpha(v*.045);sash(pts,r*.21,green)}
}
alpha(1)}
function launch(t,q,x,y,hx,hy,F){
g.save();g.globalCompositeOperation='lighter'
let s=win(t,.6,1.17,1.6,1.86),m=win(t,1.57,1.81,1.87,2.08)
if(q>.01){
let a=[mix(hx,x,.2),mix(hy,y,.2)]
glow(x,y,172,.62*q);glow(x,y,57,.6*q)
trail(a,[x,y],41*q,t,q,18)
for(let i=0;i<116;i++){
let u=(i*.38197+t*.81)%1,b=i*4.38+t*2.5,d=u*u*254,px=x+d*cos(b),py=y+d*sin(b)*.87
glow(px,py,2+sq(sin(i))*6,q*(1-u),i%5?ice:gold)}
glow(x,y,22,q,ice);glow(x,y,129,.59*q,green,3)}
if(m){
let pts=Array.from({length:44},(_,i)=>pose(t-i*.0048))
for(let j=0;j<27;j++){
let p=pts.map(([a,b],i)=>[mix(a,hx,j*.006)+sin(i*.19+j)*9,mix(b,hy,j*.005)+cos(j+i*.15)*9])
alpha(m*(j%7?.10:.27));sash(p,1+j%5,j%7?green:ice)}
alpha(1);pose(t)}
g.restore()
let a=win(t,.55,1.2,1.62,1.84)
let w=(227+142*s)*(.73+.27*a),xx=x-w*.135,yy=y+w*.015
apparition(0,(t-.55)/1.3,xx,yy,w,a*.94,-.24+.21*sin(5*t))
if(F>0&&t<2.32){
let amp=1-E(t,2.06,2.32),P=[x,y],Q=[mix(x,ax,F),mix(y,ay,F)]
g.save();g.globalCompositeOperation='lighter'
for(let [w,col,o] of [[84,green,.037],[46,green,.076],[19,green,.2],[8,ice,.64],[3,white,1]]){
alpha(o*amp);line([P,[(x+Q[0])/2+6*sin(43*t),(y+Q[1])/2-6],Q],col,w)}
trail(P,Q,36,t*1.9,amp,28);glow(...Q,123,amp*.93);glow(...Q,38,amp,ice)
g.restore()}}
function impact(k){
if(k<0)return
let t=k+2.08,p=exp(-k*9),q=win(k,.04,.21,.4,1.38),v=win(k,.07,.31,.57,1.34)
g.save();g.globalCompositeOperation='lighter';seed=163
glow(ax,ay,860,p*.95);glow(ax,ay,630,p*.86,ice,21);glow(ax,ay,176,p*2,ice)
glow(ax,ay,362,.29*q);glow(ax,504,433,p,green,65)
for(let j=0;j<14;j++){
let d=rand()*TAU,b=(130+rand()*382)*(1-exp(-k*5))
let x=ax+b*cos(d),y=ay+sin(d)*b*.61-102*k
trail([ax,ay],[x,y],b*.13,t+j,exp(-k*4.6),6)}
for(let j=0;j<445;j++){
let a=rand()*TAU,l=rand(),u=k*(1.48+rand()),r=(l*566+33)*(1-exp(-u*2.35))
let X=ax+r*cos(a),Y=ay+r*sin(a)*.66-k*(48+rand()*91)+k*k*rand()*79,h=rand()
let opacity=cl(1-k/(.25+rand()*1.98))
alpha(opacity);line([[X,Y],[X-cos(a)*p*96*h,Y-sin(a)*p*51*h+2]],j%8?ice:gold,.36+h*1.8)
glow(X,Y,2+9*h,opacity*.63,j%8?green:gold)}
g.restore()
let z=E(k,.02,.5)
apparition(1,(k-.08)/1.33,ax-13-31*k,ay-42*z-83*k,158+154*z+k*58,v*.96,-.052+k*.094)}
function frame(t){
g.setTransform(c.width/1280,0,0,c.height/720,0,0)
let k=t-2.08,q=win(t,.06,1.45,1.72,2.18),b=k<0?0:Math.exp(-k*3.6)+.36*win(k,0,.19,.68,1.4),F=cl((t-1.8)/.28)
let [x,y,hx,hy]=pose(t),u=mix(x,ax,F),v=mix(y,ay,F),zoom=1+q*.032+b*.038+.046*win(t,2,2.63,3,4.1)
g.save();let j=exp(-abs(k)*10)
g.translate(640+sin(132*t)*j*5,360+cos(161*t)*j*6);g.scale(zoom,zoom);g.translate(-640,-360)
room(t,u,v,q,b);actors(t,u,v,q*.57+b*.94);launch(t,q,x,y,hx,hy,F);impact(k)
g.restore();rect(0,0,1280,720,'rgba(1,4,8,'+E(t,4.24,4.78)+')')}


