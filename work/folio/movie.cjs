const p=require('puppeteer-core'),fs=require('fs'),assert=require('assert/strict')
const w='work/folio/frames/movie/',base='outputs/collections/folio/'
fs.mkdirSync(w,{recursive:true})
;(async()=>{const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-gpu','--disable-background-timer-throttling']})
try{
 let index=0
 for(const key of ['disarm','stun']){
  const page=await b.newPage()
  page.on('pageerror',e=>console.log(e.message.slice(0,140)))
  await page.setOfflineMode(true)
  await page.setContent(fs.readFileSync('outputs/'+require('./paths.json')[key]+'/preview.html','utf8').replace('width="1536" height="864"','width="1280" height="720"'))
  const cases=key==='disarm'?[[true,.14,'01   除你武器    /    持械 · 成功'],[true,.76,'02   除你武器    /    持械 · 未触发'],[false,.14,'03   除你武器    /    空手']]:[['Infinity',0,'04   昏昏倒地    /    空地'],['2',0,'05   昏昏倒地    /    两格外有墙']]
  for(const args of cases){
   let N=await page.evaluate(([setting,r,label])=>{if(disarm)pick('armed').checked=setting;else pick('gap').value=setting
    window.caption=label;prepare(r);return Math.round(duration*30)
   },args)
   for(let i=0;i<N;i++){
    let s=await page.evaluate(t=>{frame(t);return c.toDataURL('image/jpeg',.934).split(',')[1]},i/30)
    fs.writeFileSync(w+(index++)+'.jpg',Buffer.from(s,'base64'))
   }
   console.log(args[2],index)
  }
  await page.close()
 }
 assert.equal(index,480)
}finally{await b.close()}})().catch(e=>{console.error(e.message.slice(0,180));process.exitCode=1})
