const p=require('puppeteer-core'),fs=require('fs')
;(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-gpu']});try{let t=await b.newPage();t.on('pageerror',e=>console.log(e));await t.goto(require('url').pathToFileURL(process.cwd()+'/outputs/spells/Avada_IV.html').href)
await t.evaluate(()=>ready);let full=process.argv.includes('full')
for(let i of full?Array.from({length:144},(_,j)=>j):[0,36,45,54,58,66,73,82,92,103]){
let s=await t.evaluate(i=>{playing=false;frame(i/30);return c.toDataURL('image/jpeg',.96).split(',')[1]},i)
fs.writeFileSync('work/v4/frames/'+i+'.jpg',Buffer.from(s,'base64'))}await t.click('#go');await t.click('#slow');await t.click('canvas');console.log(await t.evaluate(()=>[playing,audio.duration,ax,ay]))}finally{await b.close()}})()
