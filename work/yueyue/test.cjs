const p=require('puppeteer-core'),fs=require('fs'),assert=require('assert/strict')
const dir='outputs/entities/creatures/yueyue/',w='work/yueyue/frames/'
fs.mkdirSync(w,{recursive:true})
;(async()=>{
 const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
  let page=await b.newPage(),errs=[];page.on('pageerror',e=>{console.log(e.message.slice(0,180));errs.push(e.message)})
  await page.setViewport({width:1152,height:720})
  await page.setOfflineMode(true)
  await page.setContent(fs.readFileSync(dir+'preview.html','utf8'),{waitUntil:'load'})
  await page.waitForFunction('!!window.snap')
  const frame=async(f,...a)=>fs.writeFileSync(f,Buffer.from(await page.evaluate(a=>snap(...a),a),'base64'))
  await frame(dir+'portrait.jpg','idle',.11,.15,.32,1.065)
  await frame(w+'front.jpg','idle',0,0,0,1,true)
  assert.equal(await page.evaluate(()=>wakeTest()),false)
  assert.equal(await page.evaluate(()=>measureSlime(.93)),50)
  await frame(w+'wriggle.jpg','wriggle',.375,.22,.49,1.0)
  await frame(w+'over.jpg','wriggle',.375,0,Math.PI/2,1,true)
  assert.deepEqual(await page.evaluate(()=>[0,.29,1.8,2.8,3.95].map(t=>wakeCount(t)>0)),[false,false,true,true,false])
  assert.ok(await page.evaluate(()=>wakeTest()))
  const [expand,full,shrink,closed,next,stop]=await page.evaluate(()=>[.47,2/3,.91,1.085,1.45,3.98].map(t=>motionProbe(t)))
  assert.equal(expand[2],0);assert.equal(full[2],0)
  assert.ok(shrink[2]>0 && shrink[1]>0 && shrink[1]<.64)
  assert.equal(closed[3],next[3]);assert.equal(stop[2],0)
  assert.ok(Math.abs(full[0]-.48)<.001 && Math.abs(closed[0]-.64)<.001)
  await frame(w+'first.jpg','wriggle',1/6,.22,.49)
  await frame(w+'gather.jpg','wriggle',.245,.22,.49)
  await frame(w+'rest.jpg','wriggle',.025,.22,.49)
  await frame(w+'fading.jpg','wriggle',.79,.22,.49)
  await frame(w+'stop.jpg','wriggle',.995)
  assert.equal(await page.evaluate(()=>wakeTest()),false)
  await frame(w+'back.jpg','idle',.36,2.58,.33)
  await frame(w+'hop.jpg','bounce',.51,.1,.15)
  await frame(w+'side.jpg','idle',0,Math.PI/2,0,1,true)
  await frame(w+'look.jpg','look',.174,.12,.24,1.03)
  await frame(w+'right.jpg','look',.46,.12,.24,1.03)
  await frame(w+'top.jpg','idle',0,0,Math.PI/2,1,true)
  for(let key of ['look','wriggle','bounce','idle']){
   await page.click('[data-a="'+key+'"]')
   assert.equal(await page.$eval('[data-a="'+key+'"]',b=>b.getAttribute('aria-pressed')),'true')
  }
  for(let id of ['fx','bg','slow','reset','fx','bg','slow'])await page.click('#'+id)
  for(let key of ['top','front','side','free'])await page.select('#angle',key)
  await page.mouse.move(55,220)
  await page.waitForFunction(()=>eyeTest().every(q=>q[1]<-.042),{timeout:6000})
  await page.mouse.move(1070,400)
  await page.waitForFunction(()=>eyeTest().every(q=>q[1]>.042),{timeout:6000})
  if(process.argv.includes('movie')){
   await page.setViewport({width:864,height:540})
   await page.evaluate(()=>window.onresize())
   let j=0
   for(let [k,d] of [['wriggle',4],['idle',3],['look',3],['bounce',1.5]]){
    console.log(k)
    for(let i=0;i<20*d;i++){
     if(k!=='wriggle'&&process.argv.includes('reuse')&&fs.existsSync(w+'sequence'+j+'.jpg')){j++;continue}
     let f=i/(20*d)

     await frame(w+'sequence'+(j++)+'.jpg',k,f,k==='wriggle'?.22:k==='idle'?.16+Math.PI*2*(f-Math.sin(f*Math.PI*2)/Math.PI/2):.16+.17*Math.sin(f*Math.PI*2),k==='wriggle'?.49:.32+.075*Math.sin(f*Math.PI*2),1)
    }
   }
  }
  assert.equal(errs.length,0)
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,190));process.exitCode=1})