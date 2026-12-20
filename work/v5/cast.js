function coils(t,q,x,y,hx,hy){
 if(q<.002)return
 g.save();g.globalCompositeOperation='lighter';seed=73
 const phase=t/release,w=E(phase,.21,.9),focus=win(phase,.72,.94,.98,1.01)
 // Finite streams follow the tip rather than spawning in place.
 const prev=Array.from({length:22},(_,i)=>coords(t-i*.014))
 for(let j=0;j<8;j++){
 let pts=prev.map(([a,b],i)=>[a+sin(i*.36+j*.8+t*6)*i*.78,b+cos(i*.4+j*.8)*i*.78])
 alpha(q*(j===0?.55:.14));sash(pts,j?1.7:4,j?green:ice)}
 alpha(1)
 for(let j=0;j<11;j++){
 let pts=[]
 for(let i=0;i<=49;i++){
 let v=i/49,z=TAU*j/11+v*2.3+t*1.4,r=(1-v)*(258+123*sin(1.7*j)-focus*95)
 pts.push([x+r*cos(z)+14*sin(8*v+t*4+j)*(1-v),y+r*.73*sin(z)])}
 let a=((j*.382+t*.86+.24*w)%1),sub=pts.slice(Math.max(0,Math.floor(a*49)-18),Math.ceil(a*49)+1)
 alpha(q*.14);sash(pts,2.1,'#16c679')
 if(sub.length>2){alpha(q*sin(a*pi)*.82);sash(sub,1.2,'#81ffac');glow(...sub.at(-1),14,.93,green)}}
 alpha(1)
 for(let j=0;j<206;j++){
 let speed=.55+rand()*.63,u=(rand()+t*speed+.42*w)%1,phi=rand()*TAU,rad=110+rand()*410
 let bend=rand()*2.86-1.43,sz=rand()**2
 function point(a){
 let s=cl(a),angle=phi+s*bend,rr=rad*(1-s**1.35)
 return [x+rr*cos(angle),y+rr*.8*sin(angle)]}
 let [a,b]=point(u),end=point(u-(.009+.059*sz)),pow=q*win(u,0,.22,.96,1)*(.24+.76*sz)
 alpha(pow);line([end,[a,b]],'#4bfa8c',.5+sz*1.1)
 glow(a,b,5+sz*11,.77,green);glow(a,b,1.3+sz*2.3,.96,ice)}
 alpha(1)
 if(phase<1){
 let from=[mix(hx,x,.19),mix(hy,y,.19)]
 trail(from,[x,y],(12+15*w)*q,t,q*.86,12)
 for(let i=0;i<15;i++){
 let u=(i*.618+t*1.48)%1,z=u*15-t*7,r=sin(u*pi)*19
 glow(mix(from[0],x,u)+r*cos(z),mix(from[1],y,u)+r*sin(z),6,q*.92,ice)}
 }
 let grip=win(phase,.21,.37,.81,.93)
if(grip>.002){
 let m=palm.localToWorld(new T.Vector3(0,31,25)),X=m.x,Y=720-m.y
 glow(X,Y,96,grip*.44);glow(X,Y,23,grip*.41,ice)
 for(let j=0;j<10;j++){
  let stream=(j*.618+t*.83)%1,points=[]
  for(let i=0;i<=20;i++){
   let v=cl(stream-.018*i),a=j*2.5+v*6.83+t*3,d=(1-v)*24+sin(v*pi)*55
   points.push([mix(X,x,v)+cos(a)*d,mix(Y,y,v)+sin(a)*d-42*sin(pi*v)])}
  alpha(grip*sin(pi*stream)*.84);sash(points,1.13,j%2?green:ice);glow(...points[0],11,.8)
 }
 alpha(1)}
let flicker=.95+.05*sin(33*t),r=9+10*w+8*focus
 glow(x,y,165+q*124,q*.68,green);glow(x,y,60+44*w,q*.82*flicker,green)
 glow(x,y,214,.59*q,ice,3+focus*2);glow(x,y,11,q*.42,green,136)
 glow(x,y,r*1.5,q,ice);glow(x,y,r*.6,q,white)
 g.restore()}
function whip(t){
 let u=t-release,a=win(u,-.14,-.008,.024,.235)
 if(a<.001)return
 g.save();g.globalCompositeOperation='lighter'
 let hist=Array.from({length:33},(_,i)=>coords(t-i*.0055))
 for(let j=0;j<21;j++){
 let pts=hist.map(([x,y,hx,hy],i)=>[mix(x,hx,j*.011)+i*.32*cos(j+i*.26),mix(y,hy,j*.011)+i*.32*sin(j+i*.26)])
 alpha(a*(1-j/21)*.45);sash(pts,j?2:4,j%7?green:ice)}
 g.restore()}
function fingers(p,t,amount){
 let n=p.length;seed=103
 for(let i=0;i<14;i++){
 let idx=Math.floor(n*(.1+rand()*.78)),[x,y]=p[idx]
 let s=(i%2?-1:1),len=18+rand()*98,b=(rand()-.5)*1.5
 let pts=[[x,y]]
 for(let j=1;j<12;j++){let u=j/11
 pts.push([x+len*(u*b+sin(9*u+i)*.09+rand()*.13),y+len*s*(u*.74+rand()*.12)])}
 alpha(amount*.32);sash(pts,3.8,green);alpha(amount*.88);sash(pts,1.2,ice)
 if(i%3===0)line([pts[6],[pts[6][0]+9,pts[6][1]+s*9],[pts[6][0]+5,pts[6][1]+s*22],[pts[6][0]+15,pts[6][1]+s*32]],green,1.2)}
}
function bolt(t,x,y){
 let f=cl((t-release)/profile.flight),k=t-hitTime
 if(f<=0||k>.23)return
 let p=[],a=1-E(k,.009,.139),[sx,sy]=[x,y],dx=ax-sx,dy=ay-sy,L=Math.hypot(dx,dy)||1
 let bend=Math.min(61,L*.207)
 for(let i=0;i<=Math.ceil(f*96);i++){
 let u=Math.min(f,i/96),env=sin(pi*u)**.37,z=sin(2.22*pi*u-.17)+.087*sin(9*pi*u+.68)
 let dis=bend*env*(z+.067*sin(71*u+19*t)+.048*sin(135*u+31*t)+.036*sin(264*u-t*31))
 p.push([sx+dx*u-dy/L*dis,sy+dy*u+dx/L*dis])}
 g.save();g.globalCompositeOperation='lighter';g.lineJoin='round';g.lineCap='round'
 for(let i=0;i<p.length;i+=4)glow(...p[i],61,a*.26,green);for(let [w,col,o] of [[50,green,.039],[28,'#01fb62',.11],[14,green,.42],[7,'#66ff92',.88],[3.2,'#eeffeb',1]]){
 alpha(a*o);line(p,col,w)}
 fingers(p,t,a)
 for(let i=0;i<5;i++){
 let branch=p.map(([x,y],j)=>[x+sin(j*.39+i*2+9*t)*13*sin(j/96*pi),y+sin(j*.23+i*4+t*14)*17*sin(j/96*pi)])
 alpha(.54*a);line(branch,i%2?green:ice,1.1)}
 alpha(1);let tip=p.at(-1)
 glow(...tip,144,a*.85,green);glow(...tip,33,a,ice)
 glow(sx,sy,107,a*.71);g.restore()}
function explosion(k){
 if(k<0)return
 let s=Math.exp(-k*9),blast=win(k,-.01,.022,.049,.325),shock=1-Math.exp(-k*10),t=k+hitTime
 g.save();g.globalCompositeOperation='lighter'
 glow(ax,ay,1043,blast*.88,'#35ff93');glow(ax,ay,447,blast,green)
 glow(ax,ay,246,.94*s+blast*.89,'#ecfff6')
 glow(ax,ay,949,.96*blast,ice,15);glow(ax,ay,25,.8*blast,green,399)
 glow(ax,506,455,.99*blast,green,94)
 seed=271
 for(let i=0;i<63;i++){
 let a=rand()*TAU,d=shock*(70+rand()*375),b=rand()
 let p=[[ax,ay],[ax+cos(a)*d*.35,ay+sin(a)*d*.289],[ax+d*cos(a),ay+d*.83*sin(a)]]
 alpha((.21+.69*b)*(1-E(k,.041,.345)));sash(p,1+7*b**3,i%4?green:ice)}
 alpha(1)
 seed=697
 for(let i=0;i<507;i++){
 let a=rand()*TAU,h=rand(),sp=4+rand()*7,l=rand()**1.6*531+48
 function spark(v){let r=l*(1-exp(-v*sp));return [ax+cos(a)*r,ay+.77*sin(a)*r+v*v*(i%5?81:-157)]}
 let A=spark(k),B=spark(Math.max(0,k-.015-h*.034))
 let opacity=cl(1-k/(.18+rand()*1.86))
 alpha(opacity);line([A,B],i%8?ice:gold,.5+1.8*h)
 glow(...A,3+h*10,.79,i%9?green:gold)}
 if(k<.47){
 alpha((1-E(k,.03,.44))*.61);ring(ax,ay,Math.max(.2,547*shock),green,2,Math.max(.1,341*shock))
 alpha((1-E(k,.03,.44))*.26);ring(ax,502,Math.max(.1,646*shock),ice,3,Math.max(.1,101*shock))}
 g.restore()}
function soul(k){
 if(k<.127||k>1.75||!onTarget())return
 let u=cl((k-.127)/1.62),a=win(k,.127,.345,.87,1.64)
 let x=mix(ax,625,E(k,.13,.45))-174*u**1.54-67*sin(pi*u),y=ay-158*(1-exp(-u*4.2))-77*u*u
 let w=56+261*E(k,.132,.728)+89*u
 g.save();g.globalCompositeOperation='lighter'
 for(let i=0;i<24;i++){
 let pts=[]
 for(let j=0;j<=24;j++){
 let v=j/24,dx=sin(5*v+k*5+i)*31*sin(pi*v)
 pts.push([mix(ax,x,v)+dx+sin(i)*43*v,mix(ay,y,v)+18*sin(v*7+i)*sin(v*pi)])}
 alpha(a*.066*(1-E(k,.45,.97)));sash(pts,4,green)}
 g.restore()
 apparition(1,u,x,y,w,a,-.17+.18*sin(k*4))}
function onTarget(){return abs(ax-640)<79&&ay>241&&ay<516}
function frame(t){
 g.setTransform(c.width/1280,0,0,c.height/720,0,0)
 let k=t-hitTime,p=t/release,q=(.26+.74*E(p,0,.96))*win(t,.015,.36,release-.02,release+.055)
 let b=k<0?0:Math.exp(-k*4.9)+.26*win(k,0,.19,.61,1.42),F=cl((t-release)/profile.flight)
 let [x,y,hx,hy]=pose(t),u=mix(x,ax,F),v=mix(y,ay,F),zoom=1+q*.038+.047*b+.035*win(t,release-.18,release,hitTime+.43,hitTime+1.62)
 g.save();let j=(k>=0?exp(-k*10):0)
 g.translate(640+sin(123*k)*j*7,360+cos(138*k)*j*6);g.scale(zoom,zoom);g.translate(-640,-360)
 room(t,u,v,q,b);actors(t,u,v,q*.72+b*1.18);coils(t,q,x,y,hx,hy);whip(t);bolt(t,x,y);explosion(k);soul(k)
 g.restore();rect(0,0,1280,720,'rgba(1,4,8,'+E(t,duration-.54,duration-.03)+')')}

