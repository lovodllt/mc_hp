const p=require('puppeteer-core'),fs=require('fs'),assert=require('assert/strict')
;(async()=>{
 const b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']})
 try{
 const page=await b.newPage(),errors=[]
 page.on('pageerror',e=>{errors.push(e.message.slice(0,200));console.log(errors.at(-1))})
 page.on('request',r=>{if(!/^(blob:|data:|about:)/.test(r.url()))errors.push(r.url().slice(0,120))})
 await page.setOfflineMode(true)
 await page.setViewport({width:1140,height:756})
 await page.setContent(fs.readFileSync('outputs/collections/folio/魔法图鉴.html','utf8'),{waitUntil:'domcontentloaded'})
 for(let i of [0,1,2,3,4,5,6,7,8,9,10,11]){
  await page.evaluate(i=>document.querySelectorAll('nav button')[i].click(),i)
  console.log('loading',i);await page.waitForFunction(i=>{let el=document.querySelector('iframe'),f=el.contentWindow;return f.document.title.includes(el.title)&&((i<5||i>=7)?!!f.ready3:!!f.shot)},{timeout:30000,polling:120},i)
  let fr=page.frames()[1]
  if((i<5||i>=7)){
   let n=await fr.evaluate(()=>{
    for(let btn of document.querySelectorAll('[data-k]')){btn.click();let x=document.querySelector('#time');x.value=.43;x.dispatchEvent(new Event('input'))}
    document.querySelector('#liquid')?.click()
    return document.querySelectorAll('[data-k]').length
   });assert.equal(n,[3,3,2,3,4,0,0,4,4,4,2,3][i])
   if(i===1){
    let colors=await fr.evaluate(async()=>{
     let el=document.getElementById('wood'),sw=document.getElementById('sw'),colors=[]
     for(let opt of el.options){
      el.value=opt.value;el.dispatchEvent(new Event('change'))
      for(let j=0;j<100&&colors.includes(sw.style.background);j++)await new Promise(r=>setTimeout(r,20))
      colors.push(sw.style.background)
     }
     return new Set(colors).size
    });assert.equal(colors,12)
   }
  }else{

   let ok=await fr.evaluate(()=>{
    const test=(x,msg)=>{if(!x)throw Error(msg)}
    pick('music').click();pick('go').click();playing=false
    if(disarm){
      for(let held of [true,false])for(let chance of [0,50,100])for(let r of [.01,.499,.5,.99]){
        pick('armed').checked=held;pick('chance').value=chance;prepare(r);frame(hitTime+.61)
        test(lastState.ejected===(held&&r<chance/100),'chance')
        test(weapon.visible===held,'empty')
        const e=lastState.ejected;frame(hitTime+.1);test(lastState.ejected===e,'reroll')
      }
    }else{
      for(let gap of [2,5,Infinity]){
        pick('gap').value=String(gap);prepare();frame(hitTime+.05)
        test(!lastState.stunned,'early')
        frame(hitTime+.68)
        test(lastState.stunned===(gap===2)&&lastState.d===Math.min(gap,4),'collision')
        frame(hitTime+1.86);test(!lastState.stunned,'recovery')
      }
    }
    ax=105;ay=112;prepare();frame(hitTime+.83)
    return !result.hit&&!lastState.stunned&&lastState.d===0&&!result.ejected
   })
   assert.ok(ok)
  }
  console.log(i,'ok')
 }
 assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e.message.slice(0,300));process.exitCode=1})
