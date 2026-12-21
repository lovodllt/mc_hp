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

