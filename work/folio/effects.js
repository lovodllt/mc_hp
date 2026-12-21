const hot=disarm?'#fb0014':'#7617ff',edge=disarm?'#ff1c29':'#b656ff',core=disarm?'#ffb1a7':'#efd6ff'
function burst(x,y,r,energy){
 g.save();alpha(energy);glow(x,y,r*3,.6,hot);glow(x,y,r*1.12,.92,edge);glow(x,y,r*.49,1,white)
 glow(x,y,r*3.4,.82,edge,r*.067);glow(x,y,r*.12,.61,core,r*1.73)
 g.translate(x,y);g.rotate(.36);star(0,0,r*.26,core);g.restore()
}
function trace(points,w,a,col=hot){
 g.save();g.lineCap='round';g.lineJoin='round'
 for(let [c,s,q] of [[col,5,.057],[col,2.55,.21],[col,1,.86],[core,.31,.92]]){
  alpha(q*a);line(points,c,s*w)
 }g.restore()
}
function charge(t,x,y,q){
 if(q<=0)return
 seed=914
 for(let i=0;i<58;i++){
  let v=(t*1.58+rand())%1,a=rand()*TAU+t*1.81,r=(1-v)**1.5*(61+rand()*143)
  let p=x+cos(a)*r,b=y+sin(a)*r*.8
  alpha(q*sin(pi*v));line([[p,b],[p+cos(a)*9,b+sin(a)*8]],i%3?edge:core,rand()*2+.56)
  glow(p,b,4+rand()*9,.75,hot)
 }
 alpha(1)
 for(let i=0;i<(disarm?2:3);i++){
  let P=[]
  for(let j=0;j<=38;j++){
   let v=j/38,a=t*10+TAU*i/(disarm?2:3)+v*3.58,r=11+v*71*q
   P.push([x+r*cos(a)+v*58,y+r*sin(a)*.69+v*49])
  }
  trace(P,1+i*.38,q*.76)
 }
 for(let i=0;i<7;i++){
  let P=[]
  for(let j=0;j<=20;j++){
   let [a,b]=coords(Math.max(0,t-.164*(1-j/20)));P.push([a+sin(i*4+j*.1)*i,b+cos(i+j*.1)*i])
  }trace(P,1.31,q*.32)
 }
 burst(x,y,28+44*q,q)
}
function shotPath(a,b,x,y,u){
 let d=sin(pi*u)
 return [mix(a,x,u)+d*(disarm?-61:9),mix(b,y,u)+d*(disarm?-88:14)]
}
function jet(t,x,y){
 let u=(t-release)/cfg.travel
 if(u<=0||u>2.08)return
 let [a,b]=coords(release),front=cl(u),rear=cl((u-.47)/1.61)
 const at=v=>shotPath(a,b,x,y,v)
 for(let i=-2;i<=2;i++){
  let P=[]
  for(let j=0;j<56;j++){
   let v=mix(rear,front,j/55),[p,h]=at(v),r=(i===0?0:(disarm?13:19))*sin(pi*j/55)
   let theta=v*(disarm?9:16)-t*21+i*1.39
   P.push([p+r*cos(theta),h+r*sin(theta)])
  }
  trace(P,i===0?9:2.31,(i===0?1:.77)*(1-rear),i%2?edge:hot)
 }
 if(u<1){
  let [p,h]=at(front);burst(p,h,69,.99)
  if(disarm){
   let P=[]
   for(let j=-22;j<=22;j++)P.push([p+j*j*.168,h+j*3])
   trace(P,4,.95,edge)
  }else for(let i=0;i<3;i++){alpha(.6);ring(p+i*29,h,16+8*i,edge,3,40+10*i)}
  alpha(1)
 }
}
function strike(k,x,y){
 if(k<0)return
 let flash=exp(-9.5*k),a=1-E(k,.15,.89)
 if(a>0){
  seed=421
  for(let i=0;i<114;i++){
   let b=rand()*TAU,r=36+rand()**2*427,h=rand()*2+.36
   let point=v=>[x+r*cos(b)*(1-exp(-4.81*v)),y+.81*r*sin(b)*(1-exp(-4.81*v))+v*v*195]
   let B=point(k),A=point(Math.max(0,k-.056*h))
   alpha(a*(.46+.54*rand()));line([A,B],i%4?edge:core,h)
   glow(...B,h*6,.83,hot)
  }
  alpha(1)
  for(let i=0;i<3;i++){
   let u=cl((k-.049*i)/.54),r=(1-(1-u)**3)*(disarm?191:314)
   if(u<=0||u>=1)continue
   g.save();g.translate(x,y);g.rotate(disarm?-.58+i*.69:0)
   for(let w of [13,2.2]){
    alpha((1-u)*(w>3?.09:.9));ring(0,0,r,i?hot:edge,w,disarm?r*.48:r*.89)
   }g.restore()
  }
  burst(x,y,173*flash+29,a)
 }
 if(result.ejected&&k<.98){
  for(let i=0;i<3;i++){
   let P=[]
   for(let j=0;j<=34;j++){
    let f=Math.max(0,k-(34-j)*.006)
    P.push([546-678*f+i*7*sin(f*30),433-894*f+1060*f*f+i*7*cos(f*30)])
   }
   trace(P,i?1.41:3.82,.67,i?edge:hot)
  }
  let X=546-678*k,Y=433-894*k+1060*k*k
  glow(X,Y,86,.39,edge);star(X,Y,12,core)
 }else if(!disarm&&result.hit){
  let {elapsed:j,stunned,d}=lastState,X=640-76*d,Y=509-20*d
  let r=E(k,0,.56)
  alpha(win(k,0,.04,.22,.6));ring(X,Y,202*r,edge,2,37*r);glow(X,Y,193,.65,hot,35)
  if(j>=0&&j<.58){
   seed=918;let a=1-E(j,.09,.58)
   alpha(a);glow(X-57,Y-102,113,.65*a,hot)
   for(let i=0;i<34;i++){
    let v=rand(),f=rand()*110
    let px=X-63+j*f*2,py=Y-183+147*v+j*j*322-j*f*2
    alpha(a);rect(px,py,4,5,i%4?'#ced2df':edge)
   }
  }
  if(stunned){
   alpha(win(j,0,.08,cfg.stunSeconds-.11,cfg.stunSeconds))
   let y=Y-242*(1-.054*d)
   ring(X,y,47,edge,1.5,12)
   for(let i=0;i<4;i++){let a=j*5+i*1.57;star(X+47*cos(a),y+12*sin(a),7.5+2*sin(a),core)}
  }
 }
 alpha(1)
}
function info(t){
 const k=t-hitTime
 let label=k<0?(t<release?'蓄力':'施放'):!result.hit?'未命中':
 disarm?(!result.armed?'空手 · 不判定缴械':result.ejected?'缴械成功 · 魔杖飞出':'抵抗缴械 · 保留武器'):
 lastState.stunned?'撞墙眩晕  '+Math.max(0,cfg.stunSeconds-lastState.elapsed).toFixed(1)+' s':
 lastState.elapsed>=0?'恢复行动':k<cfg.pushTime?'击退中':'击退结束 · 未眩晕'
 g.save()
 g.fillStyle='rgba(6,9,20,.83)';g.fillRect(34,34,336,60)
 rect(34,34,5,60,edge);g.font='bold 23px "Microsoft YaHei",sans-serif';g.fillStyle=core;g.fillText(label,54,73)
 if(window.caption){rect(34,97,336,41,'#0b111dc9');g.font='18px "Microsoft YaHei"';g.fillStyle='#efe2ce';g.fillText(window.caption,53,125)}
 g.restore()
}

function frame(t){
 g.setTransform(c.width/1280,0,0,c.height/720,0,0)
 let k=t-hitTime,p=t/release,q=(.29+.71*E(p,.04,1))*win(t,0,.19,release,release+.105),b=k<0?0:exp(-5.47*k)
 let [x,y]=pose(t),X=disarm&&result.hit&&result.armed?546:ax,Y=disarm&&result.hit&&result.armed?433:ay
 let [u,v]=shotPath(x,y,X,Y,cl((t-release)/cfg.travel)),z=1+.026*q+.042*b
 g.save();g.translate(640+sin(k*121)*6*b,360+cos(k*85)*5*b);g.scale(z,z);g.translate(-640,-360)
 room(t,u,v,q,b);blocks();actors(t,u,v,q*.82+b*1.11)
 g.globalCompositeOperation='lighter'
 charge(t,x,y,q);jet(t,X,Y);strike(k,X,Y)
 g.restore();info(t)
 rect(0,0,1280,720,'rgba(4,7,13,'+E(t,duration-.36,duration)+')')
}
window.shot=factor=>{playing=false;frame(release*factor);return c.toDataURL('image/jpeg',.94).split(',')[1]}
