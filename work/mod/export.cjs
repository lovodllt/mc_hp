const fs=require('fs'),p=require('puppeteer-core'),path=require('path')
const dir='work/mod/cache/wands'
fs.mkdirSync(dir,{recursive:true})
;(async()=>{
 let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-accelerated-2d-canvas','--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
 let page=await b.newPage();await page.setOfflineMode(true)
 await page.goto(require('url').pathToFileURL(path.resolve('outputs/items/wands/modular/preview.html')).href)
 await page.waitForFunction('!!window.wandWorkshop')
 await page.evaluate(async()=>{
 window.pauseForExport=true
 const {catalog,assemble}=wandWorkshop
 window.batch=[]
 for(let wood in catalog.woods)for(let core in catalog.cores)for(let ring in catalog.rings)batch.push({wood,core,ring})
 })
 for(let j=0;j<135;j+=9){
 const batch=await page.evaluate(i=>window.batch.slice(i,i+9).map(spec=>{
 const m=wandWorkshop.assemble(spec),v={meta:m.meta,elements:m.bb.elements,texture:m.bb.textures[0].source.split(',')[1]}
 m.dispose();return v
 }),j)
 for(let o of batch)fs.writeFileSync(dir+'/'+o.meta.id+'.json',JSON.stringify(o))
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,180));process.exitCode=1})