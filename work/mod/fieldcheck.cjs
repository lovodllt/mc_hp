const p=require('puppeteer-core'),fs=require('fs'),path=require('path'),url=require('url');
(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-background-networking'],userDataDir:path.resolve('cache/field-render')});
try{
let page=await b.newPage();let errors=[];page.on('pageerror',e=>errors.push(e.stack));await page.setOfflineMode(true);
await page.setViewport({width:1160,height:770});await page.goto(url.pathToFileURL(path.resolve('../../outputs/collections/share/草药与生物图鉴.html')).href);
await new Promise(r=>setTimeout(r,480));console.log(errors);if(errors.length)throw Error('JS');
for(let i=0;i<6;i++){
 await page.evaluate(i=>{document.querySelectorAll('nav button')[i].click();document.querySelector('#enter')?.click()},i);
 await new Promise(r=>setTimeout(r,230));
 let sig=await page.evaluate(()=>[document.querySelector('h1').textContent,renderer.info.render.triangles,renderer.domElement.toDataURL().length]);
 console.log(...sig);if(sig[1]<100||sig[2]<10000)throw Error('draw');
 if(i===5){
  await page.evaluate(()=>{for(let j=0;j<45;j++)webStep(.05,2)});
  await new Promise(r=>setTimeout(r,200));
  await page.screenshot({path:'cache/wrap.jpg',quality:90});
  await page.click('#change');
  await page.evaluate(()=>{for(let j=0;j<40;j++)webStep(.05,4)});
  await new Promise(r=>setTimeout(r,240));
  console.log('release',await page.evaluate(()=>[net.grip,net.open,net.actor.visible]));
  await page.screenshot({path:'cache/loose.jpg',quality:90});
 }
 if([0,1,2,4].includes(i))await page.screenshot({path:'cache/field-'+i+'.jpg',quality:86});
}
await page.evaluate(()=>{choose(0);play=false;pose=1;clock=.54;az=1.32;el=.69});
await new Promise(r=>setTimeout(r,220));await page.screenshot({path:'cache/glide.jpg',quality:86});
await page.evaluate(()=>{pose=2;clock=.189;az=.76;el=.3});
await new Promise(r=>setTimeout(r,220));await page.screenshot({path:'cache/strike.jpg',quality:86});
await page.setViewport({width:390,height:844});console.log('mobile',await page.evaluate(()=>document.documentElement.scrollWidth));if(errors.length)throw Error(errors.join(','));
}finally{await b.close()}})()