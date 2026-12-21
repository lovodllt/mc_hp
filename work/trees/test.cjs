const p=require('puppeteer-core'),fs=require('fs'),assert=require('assert/strict')
;(async()=>{
 const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
  const page=await b.newPage(),dir='outputs/collections/trees/',errs=[]
  page.on('pageerror',e=>{console.log(e.message.slice(0,190));errs.push(e.message)})
  await page.setOfflineMode(true)
  await page.setViewport({width:1500,height:900})
  await page.setContent(fs.readFileSync(dir+'杖木图鉴.html','utf8'),{waitUntil:'load'})
  const sync=()=>page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))))
  await sync()
  await page.screenshot({path:dir+'trees.jpg',quality:95,fullPage:true})
  for(let i=0;i<3;i++){
    for(let bare of [false,true]){
     if(bare)await page.click('#bare')
     await sync()
     const stats=await page.evaluate(()=>[n,...Array.from(document.querySelectorAll('.size'),el=>el.textContent)])
     console.log(stats);assert.equal(stats[0],i);assert.equal(stats.length,4)
     if(bare)await page.click('#bare')
    }
    await page.click('#variant')
  }
  await page.click('#spin');await sync();await page.click('#reset');await sync()
  assert.equal(await page.evaluate(()=>!spin&&!bare&&n===0&&Array.from(document.images).every(x=>x.naturalWidth===16)),true)
  assert.equal(errs.length,0)
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,300));process.exitCode=1})