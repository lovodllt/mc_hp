const fs=require('fs'),p=require('puppeteer-core'),assert=require('assert/strict')
const dir='outputs/entities/creatures/pygmy_puff/',tmp='work/moonlit/frames/'
fs.mkdirSync(tmp,{recursive:true})
;(async()=>{
 const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
  const page=await b.newPage(),errs=[]
  page.on('pageerror',e=>{errs.push(e.message);console.error(e.message.slice(0,180))})
  await page.setOfflineMode(true);await page.setViewport({width:1024,height:570})
  await page.goto(require('url').pathToFileURL(require('path').resolve(dir+'preview.html')).href)
  await page.waitForFunction('!!window.inspectFrame')
  for(let id of ['pair','pink','purple','size']){
   await page.click('[data-id="'+id+'"]')
   for(let k of ['idle','hum','leap','lick']){
    await page.click('[data-k="'+k+'"]')
    const jpg=await page.evaluate(t=>window.inspectFrame(t),k==='idle'?.02:k==='leap'?.43:.86)
    assert.equal(await page.$eval('[data-k="'+k+'"]',e=>e.getAttribute('aria-pressed')),'true')
    fs.writeFileSync((k==='idle'&&['pair','size'].includes(id)?dir+id:tmp+id+k)+'.jpg',Buffer.from(jpg,'base64'))
   }
  }
  assert.deepEqual(errs,[]);console.log('4 views x 4 actions, offline OK')
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,200));process.exitCode=1})