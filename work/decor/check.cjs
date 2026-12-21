const p=require('puppeteer-core'),path=require('path'),url=require('url'),dir=path.resolve("outputs/collections/decor")
;(async()=>{
let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
try{
let page=await b.newPage(),errs=[]
page.on("pageerror",err=>{errs.push(err);console.error(String(err).slice(0,240))})
await page.setOfflineMode(true);await page.setViewport({width:1550,height:1100})
await page.goto(url.pathToFileURL(dir+'/preview.html').href);await page.waitForFunction('!!window.display',{timeout:8000})
async function shot(k){
 await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))))
 await page.screenshot({path:dir+'/preview_'+k+'.png'})
}
await shot('all')
await page.setViewport({width:1240,height:890})
for(let i=1;i<4;i++){await page.click('#tabs button:nth-child('+(i+1)+')');await shot(['all','study','herbs','lounge'][i])}
await page.click('#labels button');await page.click('#next');await page.keyboard.press('Escape');
await page.click('#tabs button');for(let i=0;i<12;i++){
 await page.click('#labels div:nth-child('+(i+1)+') button')
 await page.waitForSelector('#labels small',{timeout:1300});await page.keyboard.press('Escape')
}
await page.setViewport({width:390,height:840});await page.click('#spin');await page.click('#reset');await page.click('#motion');await page.click('#tabs button');await page.click('#labels button');await page.click('#next');await page.click('#back')
if(errs.length)throw Error('preview failure')
console.log('All 12 models, offline, mobile OK')
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})