const fs=require('fs'),p=require('puppeteer-core'),out='outputs/spells/Avada_II.html'
fs.writeFileSync(out,fs.readFileSync('work/curse.html','utf8').replace('LIBRARY',()=>fs.readFileSync('work/three.js','utf8'))+'<!--'+fs.readFileSync('work/node_modules/three/LICENSE')+'-->')
;(async()=>{let b=await p.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});try{let t=await b.newPage();t.on('pageerror',console.log);await t.goto(require('url').pathToFileURL(process.cwd()+'/'+out).href);await t.click('#slow');await t.click('canvas');await t.evaluate(()=>{playing=false;ax=640;ay=360})
for(let i=35;i<80;i++){let s=await t.evaluate(i=>{frame(i/25);let a=document.createElement('canvas');a.width=768;a.height=432;a.getContext('2d').drawImage(c,0,0,768,432);return a.toDataURL()},i);fs.writeFileSync('work/v2_'+i+'.png',Buffer.from(s.split(',')[1],'base64'))}}finally{await b.close()}})()

