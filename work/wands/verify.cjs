// Independently load the exported GLBs and check their animation bindings.
const fs=require('fs'),p=require('puppeteer-core'),assert=require('assert/strict')
const dir='outputs/items/wands/modular/presets/',lib='work/node_modules/three/'
const data=b=>'data:text/javascript;base64,'+Buffer.from(b).toString('base64')
const imports={three:data(fs.readFileSync(lib+'build/three.module.min.js')),geometry:data(fs.readFileSync(lib+'examples/jsm/utils/BufferGeometryUtils.js')),reader:data(fs.readFileSync(lib+'examples/jsm/loaders/GLTFLoader.js','utf8').replace('../utils/BufferGeometryUtils.js','geometry'))}
;(async()=>{
 const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--disable-accelerated-2d-canvas']})
 try{
  const page=await b.newPage(),errors=[]
  page.on('pageerror',e=>errors.push(e.message.slice(0,110)));page.on('console',msg=>{if(['warn','warning','error'].includes(msg.type()))errors.push(msg.text().slice(0,120))})
  await page.setOfflineMode(true)
  await page.setContent('<script type="importmap">'+JSON.stringify({imports})+'</script><script type="module">import * as T from "three";import {GLTFLoader} from "reader";window.T=T;window.loader=new GLTFLoader()</script>')
  await page.waitForFunction('!!window.loader')
  for(const sub of ['willow','holly','hawthorn']){
   const prefix=dir+sub+'/',file=prefix+fs.readdirSync(prefix).find(f=>f.endsWith('.glb')).slice(0,-4)
   const meta=JSON.parse(fs.readFileSync(file+'.json')),bb=JSON.parse(fs.readFileSync(file+'.bbmodel'))
   assert.equal(bb.textures[0].source.split(',')[1],fs.readFileSync(file+'.png').toString('base64'))
   const res=await page.evaluate(async src=>{
    const m=await window.loader.parseAsync(Uint8Array.from(atob(src),v=>v.charCodeAt(0)).buffer,'')
    const tip=m.scene.getObjectByName('tip'),grip=m.scene.getObjectByName('grip')
    const mixer=new T.AnimationMixer(m.scene)
    let meshes=0,good=true
    m.scene.traverse(o=>{if(o.isMesh){meshes++;good=!!(good&&o.material.map&&o.material.emissiveMap)}})
    const at=()=>tip.getWorldPosition(new T.Vector3()).multiplyScalar(16).toArray()
    const base=at()
    const [idle,cast]=m.animations
    mixer.clipAction(idle).play();const q=m.scene.getObjectByName('inlay_0')
    const sizes=[]
    for(let j=0;j<10;j++){mixer.setTime(idle.duration*j/10);sizes.push(q.scale.x)}
    mixer.stopAllAction();mixer.clipAction(cast).play()
    const v=[.75,.875,1.5].map(t=>{mixer.setTime(t);return at()})
    return {meshes,base,good,id:grip.userData.id,v,change:Math.max(...sizes)-Math.min(...sizes)}
   },fs.readFileSync(file+'.glb').toString('base64'))
   assert.ok(res.good&&res.meshes===bb.elements.length&&res.id===meta.id&&res.change>.16)
   for(let point of [res.base,res.v[2]])assert.ok(point.every((x,j)=>Math.abs(x-meta.tip[j])<.0001))
   assert.ok(res.v[0][1]>res.base[1]+4&&res.v[1][1]<res.base[1]-4)
   console.log(sub,'model + textures + idle + cast OK')
  }
  assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,260));process.exitCode=1})