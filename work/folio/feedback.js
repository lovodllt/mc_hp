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
