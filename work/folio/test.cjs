require('fs').mkdirSync('work/folio/frames',{recursive:true})
const p=require('puppeteer-core'),fs=require('fs'),out='outputs/collections/folio/',w='work/folio/frames/'
const cfg={butterbeer:[['fizz',.13],['toast',.5]],fireworks:[['closed',.1],['launch',.632,-.18,.19],['open',.51]],apothecary:[['idle',.12],['inspect',.5]],librarian:[['idle',.12],['offer',.5]],watch:[['idle',.12],['raise',.5]],mimic:[['prowl',.18],['bite',.42],['hop',.46]],broom:[['hover',.24],['bank',.73]],wraith:[['drift',.06],['drain',.5]],cauldron:[['brew',.28],['simmer',.45,-.05,.85]],hippogriff:[['idle',.15],['flight',.13],['bow',.5]]}
;(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});try{
for(let key of process.argv.length>2?process.argv.slice(2):Object.keys(cfg)){
 let page=await b.newPage(),errors=[]
 page.on('pageerror',e=>{errors.push(e.message);console.log(e.message.slice(0,200))})
 await page.setOfflineMode(true)
 await page.setViewport({width:960,height:600})
 await page.setContent(fs.readFileSync('outputs/'+require('./paths.json')[key]+'/preview.html','utf8'),{waitUntil:'domcontentloaded'})
 if(errors.length)throw new Error(errors[0].slice(0,120))
 if(cfg[key]){
 await page.waitForFunction(()=>window.ready3,{timeout:6000})
 for(let [j,a] of cfg[key].entries()){
  let s=await page.evaluate(a=>{window.snap(...a);return document.querySelector('canvas').toDataURL('image/jpeg',.96).split(',')[1]},a)
  fs.writeFileSync(w+key+j+'.jpg',Buffer.from(s,'base64'))
 }
 }else{
 await page.waitForFunction(()=>window.shot,{timeout:6000})
 for(let [i,t] of [.64,.95,1.075,1.23,1.53,2.05].entries()){
  let s=await page.evaluate(t=>window.shot(t),t)
  fs.writeFileSync(w+key+i+'.jpg',Buffer.from(s,'base64'))
 }}
 if(errors.length)throw new Error(errors[0].slice(0,120))
 console.log(key,'ok');await page.close()
}
}finally{await b.close()}})().catch(e=>{console.error(e.message.slice(0,200));process.exitCode=1})



