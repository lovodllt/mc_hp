const p=require('puppeteer-core'),path=require('path'),url=require('url'),dir=path.resolve("outputs/collections/minerals")
;(async()=>{
let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
try{
let page=await b.newPage(),errs=[]
page.on("pageerror",err=>{errs.push(err);console.error(String(err).slice(0,240))})
await page.setOfflineMode(true);await page.setViewport({width:1440,height:810})
await page.goto(url.pathToFileURL(dir+'/preview.html').href);await page.waitForFunction('!!window.show',{timeout:7000})
for(let [t,m,k] of [[0,0,'ores'],[1,1,'green'],[1,0,'fire'],[0,1,'deep'],[0,2,'blocks'],[1,2,'cold'],[0,3,'meteor']]){
 await page.evaluate(([t,m])=>window.show(t,m),[t,m]);await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r()))))
 if(k==='meteor'&&(await page.$$('section')).length!==1)throw Error('meteor count');if(k!='cold')await page.screenshot({path:dir+'/preview_'+k+'.png'})
}
await page.evaluate(()=>window.show(1));await page.setViewport({width:400,height:800});await page.click('#back');await page.click('#tabs button');await page.click('#back')
if(errs.length)throw Error('preview failure')
console.log('offline OK')
}finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})