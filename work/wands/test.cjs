const fs=require('fs'),puppeteer=require('puppeteer-core'),path=require('path'),assert=require('assert/strict')
const base='outputs/items/wands/modular',tmp='work/wands/frames'
fs.mkdirSync(tmp,{recursive:true})
;(async()=>{
 const browser=await puppeteer.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-accelerated-2d-canvas','--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
  const page=await browser.newPage(),errors=[]
  page.on('pageerror',err=>{errors.push(err.message);console.error(err.message.slice(0,200))})
  page.on('console',msg=>{if(msg.text().startsWith('GLB checked')||msg.type()==='error'||/GLTFExporter/.test(msg.text()))console.error(msg.text().slice(0,140))})
  await page.setOfflineMode(true)
  await page.setViewport({width:1366,height:824})
  await page.goto(require('url').pathToFileURL(path.resolve(base+'/preview.html')).href)
  await page.waitForFunction('!!window.wandWorkshop',{timeout:8000})
  await page.screenshot({path:base+'/workshop.jpg',quality:96})
  for(let key of ['[data-wood="warped"]','[data-core="unicorn"]','[data-ring="none"]','#glow','#glow','#cast'])await page.click(key)
  assert.equal(await page.evaluate(()=>wandWorkshop.active.meta.id),'warped_unicorn_none')
  await page.setViewport({width:390,height:844,isMobile:true})
  await page.screenshot({path:tmp+'/mobile.jpg',quality:95,fullPage:true})
  await page.setViewport({width:1200,height:760})
  await page.click('#restore')
  await page.waitForFunction('!!window.wandWorkshop')
  const snap=async (name,t)=>fs.writeFileSync(tmp+'/'+name+'.jpg',Buffer.from(await page.evaluate(t=>{
   wandWorkshop.render(1,t);return document.querySelector('canvas').toDataURL('image/jpeg',.96).split(',')[1]
  },t),'base64'))
  await snap('windup',.74);await snap('release',.875)
  if(process.argv.includes('quick'))return
  await page.evaluate(()=>window.pauseForExport=true)
  const n=await page.evaluate(async()=>{
   let count=0
   const {catalog,assemble}=wandWorkshop
   for(let wood in catalog.woods)for(let core in catalog.cores)for(let ring in catalog.rings){
    const model=assemble({wood,core,ring}), {bb,meta}=model
    const check=b=>{if(!b)throw Error(meta.id)}
    check(bb.elements.filter(e=>['collar','pommel'].includes(e.name)).length===1+catalog.rings[ring].positions.length*3)
    check(bb.animations.length===2&&model.clips.every(c=>c.validate()))
    const ids=new Set(bb.elements.map(e=>e.uuid))
    ;(function visit(g){for(let o of g.children)typeof o==='string'?check(ids.delete(o)):visit(o)})(bb.outliner[0])
    check(ids.size===0)
    for(let cube of bb.elements)for(let f of Object.values(cube.faces))check(f.uv.every(v=>v>=0&&v<=256))
    const avt=await model.glb(),d=new DataView(avt)
    check(d.getUint32(0,true)===0x46546c67 && d.getUint32(8,true)===avt.byteLength)
    const gl=JSON.parse(new TextDecoder().decode(new Uint8Array(avt,20,d.getUint32(12,true))))
    check(gl.animations.length===2&&gl.images.length===2&&gl.animations[1].channels.length===9)
    const tip=gl.nodes.find(n=>n.name==='tip')
    check(tip.translation.every((v,i)=>Math.abs(v*16-meta.tip[i])<1e-5))
    model.dispose();count++;if(count%27===0)console.log('GLB checked: '+count)
   }
   return count
  })
  assert.equal(n,135);console.log(n,'combinations exported')
  for(let [wood,core,ring] of [['hawthorn','phoenix','double'],['willow','unicorn','single'],['holly','dragon','none']]){
   await page.evaluate(p=>wandWorkshop.select(p),{wood,core,ring})
   const dir=base+'/presets/'+wood
   fs.mkdirSync(dir,{recursive:true})
   for(let kind of ['bbmodel','glb','png','emissive','json']){
    const {name,bytes}=await page.evaluate(async k=>{
     const o=await wandWorkshop.output(wandWorkshop.active,k)
     return {name:o.name,bytes:await new Promise(resolve=>{const r=new FileReader();r.onload=()=>resolve(r.result.split(',')[1]);r.readAsDataURL(o.blob)})}
    },kind)
    fs.writeFileSync(dir+'/'+name,Buffer.from(bytes,'base64'))
   }
  }
  await page.waitForSelector('#file')
  const file=await page.$('#file')
  await file.uploadFile(path.resolve(base+'/presets/willow/willow_unicorn_single.json'))
  await page.waitForFunction("wandWorkshop.active.meta.id==='willow_unicorn_single'",{timeout:4000})
  await file.uploadFile(path.resolve(base+'/catalog.json'))
  await page.waitForFunction("document.querySelector('#status').textContent.includes('请选择')",{timeout:4000})
  assert.equal(await page.evaluate(()=>wandWorkshop.active.meta.id),'willow_unicorn_single')
  assert.deepEqual(errors,[]);console.log('offline ok')
 }finally{await browser.close()}
})().catch(e=>{console.error(e.message.slice(0,310));process.exitCode=1})