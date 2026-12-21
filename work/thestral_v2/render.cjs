require('fs').mkdirSync('work/thestral_v2/frames/clean',{recursive:true})
const p=require('puppeteer-core'),fs=require('fs'),dir='work/thestral_v2/frames/clean/',out='outputs/entities/mounts/thestral/'
;fs.mkdirSync(dir,{recursive:true});(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});try{let t=await b.newPage();t.on('pageerror',e=>console.log(e));t.on('console',e=>console.log(e.text().slice(0,350)));let full=process.argv.includes('full')
await t.setViewport({width:full?960:1024,height:full?600:640});await t.goto(require('url').pathToFileURL(process.cwd()+'/'+out+'preview.html').href);await t.waitForFunction('window.studio!==undefined',{timeout:12000})
console.log(await t.evaluate(()=>window.verified))
async function frame(n,k,time,y,mode,e=.228,z=1){let s=await t.evaluate(a=>window.studio(...a),[k,time,y,mode,e,z]);fs.writeFileSync(dir+n+'.jpg',Buffer.from(s,'base64'))}
if(!full){
 await frame("hero","idle",.1,-1.2,false,.101,1.12)
 fs.copyFileSync(dir+"hero.jpg",out+"portrait.jpg")
 for(let [n,...a] of [['pose','idle',.1,-1.05,false,.167],['face','idle',0,0,2,.08],['side','idle',0,-1.57,false,.01],['ride','walk',.7,-1.13,2,.22],['flight','flight',.07,-.58,true,.4],['down','flight',.54,-.6,true,.3],['glide','glide',1,-.21,2,.79],['mid','threat',1.25,-1.14,false,.14]])await frame(n,...a)
}else for(let i=0;i<216;i++){let a=i/24-1
 if(a<2)await frame(i,'threat',a+1,-1.37+.61*((a+1)/3)**2,false,.12+.017*(a+1),1.04-.01333*(a+1))
 else if(a<4)await frame(i,'deploy',a-2,-.76+.2*(a-2),false,.17+.086*(a-2),1)
 else if(a<6)await frame(i,'flight',a-4,-.36-.33*(a-4),false,.342+.039*(a-4),1)
 else await frame(i,'deploy',a-4,-1.02-.175*(a-6),false,.42-.15*(a-6),1+.02*(a-6))}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})




