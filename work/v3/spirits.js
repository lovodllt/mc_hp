function sash(a,width,col){
let L=[],R=[]
for(let i=0;i<a.length;i++){let [x,y]=a[i],A=a[Math.max(i-1,0)],B=a[Math.min(i+1,a.length-1)],r=atan2(B[1]-A[1],B[0]-A[0])+pi/2,w=width*(.01+sin(pi*i/(a.length-1)))**.72;L.push([x+w*cos(r),y+w*sin(r)]);R.push([x-w*cos(r),y-w*sin(r)])}
poly(L.concat(R.reverse()),col)}
function snake(t,x,y,hx,hy,F,q){
if(q<.01)return
let a=E(t,.45,1.4),scale=(.39+.61*a)*(1-.44*F),s=mix(x,ax,F),b=mix(y,ay,F),headX=s-139*scale*(1-F),headY=b+(-10+sin(t*7)*13)*scale*(1-F)
let spine=[]
for(let i=0;i<=160;i++){
let u=i/160,U=cl(u/.7),ang=U*13.9-t*5.4,z=U*pi
let px=mix(hx,x,.23+U*.77)+cos(ang)*sin(z)*(.6+.4*U)*107*a,py=mix(hy,y,.23+U*.77)-sin(ang)*sin(z)*45*a
if(u>.7){let v=(u-.7)/.3;px=mix(x,headX,v)+sin(v*pi*2)*37*scale*(1-F);py=mix(y,headY,v)-sin(pi*v)*81*scale*(1-F)}
px=mix(px,mix(x,ax,u)+sin(10*u-t*6)*46*sin(pi*u),F);py=mix(py,mix(y,ay,u)-sin(pi*u)*75+sin(14*u+t*7)*16*sin(pi*u),F)
spine.push([px,py])}
g.save();alpha(q);g.globalCompositeOperation='lighter'
for(let j=0;j<4;j++){let arr=spine.map(([x,y],i)=>[x+sin(i*.14+j*2+t*6)*22,y+cos(i*.1+j+t*6)*13]);sash(arr,5,'#008c573d');line(arr,'#53ffa878',1)}
line(spine,'#0bca5c3d',43*scale);line(spine,'#12ea782b',65*scale)
g.globalCompositeOperation='source-over'
for(let i=1;i<160;i++){
let [u,v]=spine[i],p=spine[i+1],a=atan2(p[1]-v,p[0]-u),w=(3+15*(i/160)**.75)*scale,l=Math.hypot(p[1]-v,p[0]-u)+2
g.save();g.translate(u,v);g.rotate(a)
rect(-1,-w,l,w*2,grad(0,-w,0,w,'#c5ff83','#14d188','#004535','#008760','#61ffcd'))
if(i%2==0){line([[-3,-w*.94],[3,0],[-3,w*.92]],'#afff9c94',1.35);poly([[1,0],[-4,w*.27],[-8,0],[-4,-w*.29]],'#082e27')}
g.restore()}
g.translate(...spine[160]);g.rotate(-.07+sin(t*8)*.09+.4*F);g.scale(scale,scale)
glow(-27,-13,75,.35,green);let open=E(t,1,1.81)*.38+.08
g.save();g.rotate(-open);poly([[12,4],[-71,24],[-92,19],[-34,3]],'#138961');line([[-90,20],[-68,24],[-5,11]],ice,3);poly([[-77,17],[-75,6],[-68,16]],white);g.restore()
poly([[-100,0],[-83,-16],[-49,-36],[-16,-40],[22,-20],[31,3],[-20,15],[-54,4],[-96,10]],grad(-62,-36,-49,12,'#a1fd61','#0dc872','#024430','#119667'))
line([[-98,0],[-81,-17],[-43,-35],[-17,-40],[10,-29]],lime,3)
poly([[-79,6],[-68,30],[-65,4]],ice);poly([[-92,8],[-84,22],[-82,6]],ice)
poly([[-73,-20],[-35,-26],[-48,-7],[-61,-9]],'#00271d')
poly([[-69,-18],[-43,-22],[-52,-11],[-61,-12]],'#fff660');poly([[-60,-18],[-54,-20],[-57,-10]],'#142a13')
glow(-56,-17,25,.65,'#f4ff43');line([[-89,-4],[-82,-8]],'#062c21',4)
for(let j=0;j<4;j++){let x=-31+13*j;line([[x,-26+j*3],[x-10,-12],[x+2,5]],'#a1ff9570',1.6)}
g.restore()}
function skull(t,k,x,y,opacity){
if(opacity<.002)return
g.save();g.translate(x,y);g.scale(.55+.5*E(k,.04,.57)+.11*k,.58+.48*E(k,.04,.57)+.11*k)
g.rotate(.06*sin(k*3.3));alpha(opacity);g.globalCompositeOperation='source-over'
let o=E(k,.35,.95)*(1-E(k,1.25,1.86)),jaw=37*o
glow(0,0,258,.71,'#014b37');glow(0,-19,233,.64,'#05ec71')
function shape(str,fill,stroke,w){let d=new Path2D(str);if(fill){g.fillStyle=fill;g.fill(d)}if(stroke){g.strokeStyle=stroke;g.lineWidth=w;g.stroke(d)}}
shape('M-75 14 L-61 95 Q0 155 61 95 L75 14Z','#021914d9')
for(let s of [-1,1]){g.save();g.scale(s,1)
g.save();g.translate(0,jaw)
shape('M0 132 Q30 135 53 109 L72 62 L79 11 L68 14 L41 84 L0 98 Z',grad(0,56,0,134,'#07412acc','#69ffc1e6','#028260a4'),'#64ffc9',2)
for(let i=0;i<5;i++){let l=i*9,h=93-i*i*.85;poly([[l,h+9],[l+2,h-10],[l+5,h-14-(i==4?10:0)],[l+9,h+7]],'#a1ffe3')}
g.restore()
shape('M-1 -149 C75 -153 118 -101 108 -39 L96 2 L103 19 L85 43 L62 49 L46 67 L0 60 Z',grad(24,-147,67,69,'#90ffb9a8','#1ddb828a','#0a926493','#53ffaea8','#017650d9'))
shape('M0 -149 C75 -153 118 -101 108 -39 L93 3 L101 20 L85 39 L60 44 L46 59',null,'#86ffb8',3)
shape('M15 -1 L25 -17 L79 -39 Q99 -12 72 13 Q53 23 27 16 Z','#001616ed','#04b67d',2)
shape('M6 -31 L41 -23 L91 -55 L80 -34 L19 -8 Z','#abffd0bb')
shape('M38 30 L83 16 L93 2 L93 22 L68 37 L48 38 Z','#9cffb0cb')
shape('M36 53 L55 38 L50 60 L39 71 Z','#00643a')
shape('M40 -106 L50 -80 L39 -75 L59 -53 L46 -74 L54 -80 Z','#065a47')
for(let j=0;j<5;j++){let a=j*9,b=56-j*j*.52;poly([[a,b],[a+8,b-2],[a+7,b+14+(j==4?11:0)],[a+1,b+17]],grad(a,b,a,b+20,'#29e88c','#dbffca'))}
g.globalCompositeOperation='lighter';glow(50,-5,38,.68,green);glow(50,-5,23,.95,lime,6);star(50,-5,5)
g.restore()}
shape('M0 8 L-16 40 L-9 45 L0 39 L9 45 L16 40Z','#00251c')
g.globalCompositeOperation='lighter';seed=71
for(let i=0;i<115;i++){
let w=rand()*pi*2,l=rand()*140+25,tx=cos(w)*108,ty=sin(w)*133-8
let pts=[];for(let j=0;j<=19;j++){let u=j/19;pts.push([tx*(1+.36*u)+u*26*sin(u*7+t*6+w*11),ty-u*l*(.6+k*.48)+sin(u*pi)*14*sin(t*8+i)])}
sash(pts,2+rand()*7,'#14ec801b');if(i%3==0)line(pts,'#9affc15a',.95)}
g.restore()}


