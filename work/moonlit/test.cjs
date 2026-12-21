const fs=require('fs'),puppeteer=require('puppeteer-core'),path=require('path')
const dir='work/moonlit/frames', gallery='outputs/collections/moonlit/preview.html'
fs.mkdirSync(dir,{recursive:true})
;(async()=>{
 const b=await puppeteer.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
 const p=await b.newPage(),errors=[]
 p.on('pageerror',e=>{errors.push(e.message);console.error(e.message.slice(0,150))})
 await p.setViewport({width:640,height:448})
 await p.setOfflineMode(true)
 await p.goto(require('url').pathToFileURL(path.resolve(gallery)).href)
 for(const [i,asset] of ['mooncalf','puffskein','werewolf','dark_wizard'].entries()){
  const base='outputs/entities/'+(i<2?'creatures':'hostile')+'/'+asset
  const m=JSON.parse(fs.readFileSync(base+'/asset.json'))
  if(i)await p.evaluate(i=>document.querySelectorAll('nav button')[i].click(),i)
  await p.waitForFunction(t=>document.querySelector('iframe').contentDocument?.title===t&&document.querySelector('iframe').contentWindow.ready3,{},m.title)
  const frame=p.frames()[1]
  await frame.evaluate(()=>window.snap('idle',0))
  async function shot(k,t,n,y,el){
   const data=await frame.evaluate((k,t,y,e,label,tag)=>{
    window.snap(k,t,y,e)
    let c=document.querySelector('canvas'),g=c.getContext('2d')
    g.save();g.fillStyle='#fff3d5';g.font='bold 23px Microsoft YaHei';g.fillText(label,24,39)
    g.font='12px Georgia';g.fillStyle='#ead2a9';g.fillText(tag.toUpperCase().replace('_',' '),25,60);g.restore()
    return c.toDataURL('image/jpeg',.968).split(',')[1]
   },k,t,y,el,m.title,asset)
   fs.writeFileSync(dir+'/'+i+'_'+n+'.jpg',Buffer.from(data,'base64'))
  }
  const keys=Object.keys(m.animations)
  for(let j=0;j<4;j++){
    await frame.click('[data-k="'+keys[j]+'"]')
    await shot(keys[j],[.03,.405,.47,.48][j],'view'+j)
  }
  await shot('idle',0,'side',-1.57,.04)
  await shot('idle',0,'front',0,.05)
  if(process.argv[2]==='movie'){
   const k=keys[i===2?2:3]
   for(let j=0;j<72;j++)await shot(k,j/72,j)
  }
  console.log(asset,'ok')
 }
 if(errors.length)throw Error(errors[0])
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,240));process.exitCode=1})