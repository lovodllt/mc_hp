// Network-isolated render regression for the self-contained distributions.
// Load only the bytes of each deliverable, with no base path to relative assets.
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),puppeteer=require('puppeteer-core')
const dir=path.resolve(__dirname,'../../outputs/collections/share')
const files=fs.readdirSync(dir).filter(x=>x.endsWith('.html'))
const pick=n=>fs.readFileSync(path.join(dir,n),'utf8')
const opts={executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking']}
async function run(){
 if(process.argv.includes("--video"))opts.args.push("--disable-webgl")
 const browser=await puppeteer.launch(opts)
 try{
 for(const filename of files){
  const pair=filename.includes('合集'),page=await browser.newPage(),errors=[],net=[]
  await page.setOfflineMode(true)
  await page.setRequestInterception(true)
  page.on('request',r=>{if(/^(blob:|data:|about:)/.test(r.url()))r.continue();else{net.push(r.url().slice(0,90));r.abort()}})
  page.on('pageerror',e=>errors.push(e.message.slice(0,200)))
  await page.setViewport({width:900,height:590})
  if(process.argv.includes('--video')){
   await page.setContent(pick(filename),{waitUntil:'domcontentloaded'})
   if(pair)await page.waitForFunction(()=>document.querySelector('iframe').contentWindow.document.querySelector('video'),{timeout:8000})
   const f=pair?page.frames()[1]:page.mainFrame()
   await f.waitForFunction(()=>document.body.classList.contains('film')&&document.querySelector('video').currentTime>0,{timeout:9000})
   console.log(filename,'auto fallback',await f.evaluate(()=>document.querySelector('video').duration))
   assert.deepEqual(net,[])
   await page.close();continue
  }
  await page.setContent(pick(filename),{waitUntil:'domcontentloaded'})
  const check=async(stag,idx)=>{
   if(pair){
    await page.waitForSelector('iframe')
    await page.waitForFunction(i=>document.querySelector('iframe').contentWindow.document.querySelector('button[data-k="'+(i?'bound':'threat')+'"]'),{timeout:12000},stag)
   }
   const f=pair?page.frames()[1]:page.mainFrame()
   await f.waitForFunction(()=>window.verified||document.body.classList.contains('film'),{timeout:18000})
   const result=await f.evaluate((stag)=>{
    if(!window.verified)return {fail:document.querySelector('#status').innerText}
    const $=sel=>document.querySelector(sel),press=sel=>$(sel).click()
    const clips=[]
    for(let btn of document.querySelectorAll('[data-k]')){
     btn.click()
     $('#time').value=.41;$('#time').dispatchEvent(new Event('input'))
     if(!btn.classList.contains('sel')||$('#play').textContent!=='播放') throw Error('clip '+btn.dataset.k)
     clips.push(btn.dataset.k)
    }
    press('#skin');press('#skin')
    if(!stag){press('#seat');press('#seat')}
    press('#reset')
    press(stag?'[data-k="bound"]':'[data-k="idle"]')
    $('#time').value=stag?.49:.1;$('#time').dispatchEvent(new Event('input'))
    const cv=$('canvas'),ctx=cv.getContext('2d')
    let px=ctx.getImageData(0,0,cv.width,cv.height).data
    let colors=new Set()
    for(let i=0;i<px.length;i+=416)colors.add((px[i]<<16)|(px[i+1]<<8)|px[i+2])
    return {clips,colors:colors.size,video:!!$('video'),ok:!document.body.classList.contains('film')}
   },stag)
   console.log(filename,JSON.stringify(result))
   assert.ok(result.ok&&result.colors>100&&result.clips.length===(stag?4:6),errors.join('\n'))
   if(pair)await page.screenshot({path:path.join(__dirname,'pair'+idx+'.jpg')})
   await f.evaluate(()=>document.querySelector('#film').click())
   await f.waitForFunction(()=>document.querySelector('video').currentTime>0,{timeout:8000})
   await f.evaluate(()=>document.querySelector('#film').click())
   assert.ok(await f.evaluate(()=>!document.body.classList.contains('film')))
  }
  await check(filename.startsWith('守护神'),0)
  if(pair){
   await page.evaluate(()=>document.querySelector('nav button:nth-child(2)').click())
   await check(true,1)
   await page.setViewport({width:390,height:844})
   await page.evaluate(()=>document.querySelector('nav button').click())
   await check(false,2)
  }
  assert.deepEqual(errors,[]);assert.deepEqual(net,[])
  console.log('offline, external requests = 0, no exceptions')
  await page.close()
 }
 } finally {await browser.close()}
}
run().catch(e=>{console.error(e.message.slice(0,500));process.exitCode=1})
