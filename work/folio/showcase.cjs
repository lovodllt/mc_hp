const p=require('puppeteer-core'),fs=require('fs'),w='work/folio/frames/show/',out='outputs/collections/folio/'
fs.mkdirSync(w,{recursive:true})
;(async()=>{
 const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
 for(const [id,title,action] of [['apothecary','药剂师','inspect'],['librarian','图书管理员','offer'],['watch','巡夜巫师','raise'],['butterbeer','黄油啤酒','toast'],['fireworks','烟花盒','launch']]){
 if(process.argv.includes('villagers')&&['fireworks','butterbeer'].includes(id))continue
 let page=await b.newPage(),item=id==='fireworks'||id==='butterbeer'
 await page.setViewport({width:item?672:448,height:640})
 await page.setOfflineMode(true)
 await page.setContent(fs.readFileSync('outputs/'+require('./paths.json')[id]+'/preview.html','utf8'))
 await page.waitForFunction(()=>window.ready3)
 for(let i=0;i<(item?100:160);i++){
 const jpg=await page.evaluate(({i,item,id,title,action})=>{
  let t=i/20
  if(!item){
    let y=-.39-.39*Math.sin(.7854*t)
    if(t<2)window.snap('walk',t%1,y)
    else if(t<5)window.snap('greet',(t-2)/3,y)
    else window.snap(action,(t-5)/3,y)
  }else if(id==='butterbeer')window.snap(t>=2?'toast':'fizz',t>=2?(t-2)/3:t/2,-.47-.62*Math.sin(t*1.257))
  else window.snap('launch',t/5,-.35+.24*Math.sin(t*.628),.17)
  let c=document.querySelector('canvas'),g=c.getContext('2d')
  g.save();g.font='bold 22px Microsoft YaHei';g.fillStyle='#f3dcad';g.textAlign='center';g.fillText(title,c.width/2,42)
  g.restore();return c.toDataURL('image/jpeg',.92).split(',')[1]
 },{i,item,id,title,action})
 fs.writeFileSync(w+id+i+'.jpg',Buffer.from(jpg,'base64'))
 }
 console.log(id);await page.close()
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,200));process.exitCode=1})

