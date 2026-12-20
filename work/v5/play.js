let start=0,speed=1,playing=false,loop=false,audio=document.querySelector('audio'),mute=false
function cast(){start=performance.now();playing=true;audio.pause();audio.currentTime=0;if(!mute&&speed===1)audio.play().catch(()=>{})}
c.onpointerdown=e=>{let a=c.getBoundingClientRect();ax=cl((e.clientX-a.left)/a.width)*1280;ay=cl((e.clientY-a.top)/a.height)*720;cast()}
go.onclick=()=>{ax=640;ay=337;cast()};onkeydown=e=>{if(e.code=='Space'){e.preventDefault();cast()}}
slow.onclick=()=>{speed=speed===1?.25:1;slow.textContent=speed===1?'慢放':'恢复原速';cast()}
looping.onclick=()=>{loop=!loop;looping.textContent='循环 · '+(loop?'开':'关');if(loop)cast()}
music.onclick=()=>{mute=!mute;audio.muted=mute;music.textContent='音效 · '+(mute?'关':'开')}
track.oninput=()=>{audio.pause();playing=false;frame(track.value/1000)}
function tick(now){if(playing){let t=Math.max(0,now-start)*speed/1000;if(t>=duration){if(loop)cast();else{playing=false;frame(0);track.value=0}}else{frame(t);track.value=t*1000}}requestAnimationFrame(tick)}
ready.then(()=>{if(!playing){frame(2.38);track.value=2380}requestAnimationFrame(tick)})
