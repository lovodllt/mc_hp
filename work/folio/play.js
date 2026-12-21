let start=0,speed=1,playing=false,loop=false,audio=document.querySelector('audio'),mute=false
const go=pick('go'),slow=pick('slow'),looping=pick('looping'),music=pick('music'),track=pick('track')
function cast(reuse=false){
 if(!reuse)prepare()
 start=performance.now();playing=true;audio.pause();audio.currentTime=0
 if(!mute&&speed===1)audio.play().catch(()=>{})
}
c.onpointerdown=e=>{let a=c.getBoundingClientRect();ax=cl((e.clientX-a.left)/a.width)*1280;ay=cl((e.clientY-a.top)/a.height)*720;cast()}
go.onclick=()=>{ax=640;ay=337;cast()}
window.onkeydown=e=>{if(e.code=='Space'&&e.target===document.body){e.preventDefault();cast(true)}}
slow.onclick=()=>{speed=speed===1?.25:1;slow.textContent=speed===1?'慢放':'恢复原速';cast(true)}
looping.onclick=()=>{loop=!loop;looping.textContent='循环 · '+(loop?'开':'关');if(loop)cast()}
music.onclick=()=>{mute=!mute;audio.muted=mute;music.textContent='音效 · '+(mute?'关':'开')}
track.oninput=()=>{audio.pause();playing=false;frame(track.value/1000)}
function resetCase(){
 playing=false;audio.pause();ax=640;ay=337
 if(disarm){pick('odds').textContent=pick('chance').value+'%';pick('chance').disabled=!pick('armed').checked}
 prepare();frame(0);track.value=0
}
document.querySelectorAll('section input,section select').forEach(e=>e.oninput=resetCase)
function tick(now){
 if(playing){
  let t=Math.max(0,now-start)*speed/1000
  if(t>=duration){if(loop)cast();else{playing=false;frame(duration-.37);track.value=(duration-.37)*1000}}
  else{frame(t);track.value=t*1000}
 }
 requestAnimationFrame(tick)
}
prepare();frame(0);requestAnimationFrame(tick)
