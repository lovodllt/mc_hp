require('fs').mkdirSync('work/v5/frames',{recursive:true})
const p=require('puppeteer-core'),fs=require('fs')
;(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-gpu']});try{let t=await b.newPage();t.on('pageerror',e=>console.log(e));await t.goto(require('url').pathToFileURL(process.cwd()+'/outputs/spells/combat/avada/Avada_V.html').href);await t.evaluate(()=>ready)
let full=process.argv.includes('full')
for(let i of full?Array.from({length:348},(_,j)=>j):[0,28,58,74,94,128,151,167,172,174,178,181,182,185,190,200,218,235,256,301]){
let s=await t.evaluate(i=>{playing=false;frame(i/60);return c.toDataURL('image/jpeg',.966).split(',')[1]},i)
fs.writeFileSync('work/v5/frames/'+i+'.jpg',Buffer.from(s,'base64'))}
await t.click('#go');await t.click('#slow');await t.click('canvas')
console.log(await t.evaluate(()=>[playing,audio.duration,ax,ay,speed,profile]))
console.log(await t.evaluate(()=>{playing=false;ax=257;ay=221;frame(3.6);return [onTarget(),hip.rotation.z]}))
}finally{await b.close()}})()
