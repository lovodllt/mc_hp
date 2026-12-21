require('fs').mkdirSync('work/astral_stag_v3/frames/clean',{recursive:true})
const p=require('puppeteer-core'),fs=require('fs'),dir='work/astral_stag_v3/frames/clean/',out='outputs/spells/patronus/astral_stag/'
;fs.mkdirSync(dir,{recursive:true});(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});try{let t=await b.newPage();t.on('pageerror',e=>console.log(e));t.on('console',e=>console.log(e.text().slice(0,350)));let full=process.argv.includes('full')
await t.setViewport({width:full?960:1024,height:full?600:640});await t.goto(require('url').pathToFileURL(process.cwd()+'/'+out+'preview.html').href);await t.waitForFunction('window.studio!==undefined',{timeout:12000})
console.log(await t.evaluate(()=>window.verified))
async function frame(n,k,time,y,mode,e=.228,z=1){let s=await t.evaluate(a=>window.studio(...a),[k,time,y,mode,e,z]);fs.writeFileSync(dir+n+'.jpg',Buffer.from(s,'base64'))}
if(process.argv.includes('quick')){for(let [n,t,y] of [['a',.16,-1.25],['b',.66,-.96],['c',.85,-1.24]])await frame(n,'bound',t,y,true,.25);await frame('face','idle',.3,-.45,true,.125,1.2);await frame('raw','idle',0,-.97,false)}else if(process.argv.includes('gait')){for(let i=0;i<12;i++) await frame('g'+i,'bound',i/12,-.99,true,.26)}else if(!full){for(let [n,a] of [['pose',['idle',.2,-1.04,true]],['face',['idle',0,0,false]],['side',['idle',0,-1.57,false,0]],['run',['bound',.53,-1.23,true]],['bow',['bow',1.5,-1.21,true]],['walk',['walk',.83,-1.4,true]]])await frame(n,...a)}
else for(let i=0;i<192;i++){let a=i/24
if(a<4)await frame(i,'bound',a,-1.12+.11*Math.sin(a*1.57),true,.27)
else if(a<6)await frame(i,'bound',(a-4)*.5,-1.23+.14*(a-4),true,.23+.03*(a-4))
else await frame(i,'idle',a-6,-.59-.29*(a-6),true,.2)}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})






