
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

