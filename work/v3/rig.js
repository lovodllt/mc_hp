const T=THREE
function box(x,y,z,a,b,d,col,lit){let o=new T.Object3D();o.position.set(x,y,z);o.dims=[a,b,d];o.col=col;o.lit=lit;return o}
RIG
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
part(stick,0,73,30,15,15,5,0x43d998).rotation.z=pi/4
let ax=640,ay=337
const poses=[[0,1100,640,.78,.58],[.35,1150,675,1.22,.76],[.97,1125,596,.52,.48],[1.48,1114,558,.31,.52],[1.61,1162,533,.19,.46],[1.84,1045,575,1.12,.99],[2.08,1128,603,.83,.64],[2.64,1136,606,.88,.62],[3.87,1154,682,1.07,.69],[4.8,1100,640,.78,.58]]
function pose(t){
let j=1;while(j<poses.length-1&&poses[j][0]<t)j++
let a=poses[j-1],b=poses[j],u=E(t,a[0],b[0]),[,x,y,z,l]=a.map((v,i)=>mix(v,b[i],u))
z+=(atan2(x-ax,y-ay)-1.04)*.61*win(t,1.62,1.83,2.38,3.36)
wrist.position.set(x,720-y,300);wrist.rotation.set(0,-.22,z,'ZXY');stick.rotation.x=-l
sleeve.position.set(x,720-y,300);sleeve.rotation.set(-.39,.14,.47+(z-.8)*.38,'ZXY')
let p=stick.localToWorld(new T.Vector3(0,450,10));return [p.x,720-p.y,x,y]}
function actors(t,x,y,power){
let fall=E(t,2.12,2.88)*(abs(ax-640)<79&&ay>241&&ay<529?1:0)
hip.position.y=73-44*fall;hip.rotation.z=-1.54*fall+.13*sin(fall*pi);head.rotation.z=-.32*sin(fall*pi)-.048*sin(t*5)
arms.forEach((a,i)=>{a.rotation.z=(i?1:-1)*(.15+.52*sin(fall*pi))-fall*(i?.22:.08);legs[i].rotation.z=-fall*1.45;legs[i].position.y=74-54*fall;eyes[i].visible=fall<.01})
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
let C=[16,8,0].map((k,j)=>(o.col>>k&255)*amp+lit*[14,149,79][j])
faces.push([q.reduce((s,p)=>s+p[2],0)/4,q,'rgb('+C.join(',')+')'])
}})
for(let [,f,col] of faces.sort((a,b)=>a[0]-b[0]))poly(f,col)
if(!fall)for(let s of [-1,1])glow(640+s*11,316,14,.55,'#ff9429')
}
