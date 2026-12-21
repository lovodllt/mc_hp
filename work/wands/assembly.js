// Single model description for the stage, Blockbench and glTF. X points from grip to tip.
const RAD=Math.PI/180,clamp=n=>Math.min(1,Math.max(0,n)),smooth=n=>clamp(n)**2*(3-2*clamp(n))
const num=x=>+x.toFixed(6),names=['east','west','up','down','south','north']
function params(input){
 let {wood,core,ring}=input
 for(let [key,dict] of [[wood,catalog.woods],[core,catalog.cores],[ring,catalog.rings]])
  if(typeof key!=='string'||!Object.hasOwn(dict,key))throw Error('无效的魔杖部件')
 return {wood,core,ring}
}
function tint(col,f=1,b=0){
 return '#'+col.slice(1).match(/../g).map(h=>Math.min(255,Math.max(0,Math.round(parseInt(h,16)*f+b))).toString(16).padStart(2,'0')).join('')
}
function assemble(input){
 const cfg=params(input),w=catalog.woods[cfg.wood],c=catalog.cores[cfg.core],r=catalog.rings[cfg.ring]
 const id=[cfg.wood,cfg.core,cfg.ring].join('_'),S=256
 const canvases=[0,1].map(()=>{let a=document.createElement('canvas');a.width=a.height=S;return a})
 const [base,glow]=canvases.map(a=>a.getContext('2d',{willReadFrequently:true}))
 glow.fillStyle='#000';glow.fillRect(0,0,S,S)
 let seed=57123
 function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 let x0=1,y0=1,row=0
 const cubes=[],groups=[],uid=()=>T.MathUtils.generateUUID(),lit=c.light
 function node(name,p=[0,0,0],parent='grip'){
  let g={uuid:uid(),name,origin:p.map(num),parent,children:[],rotation:[0,0,0],export:true,isOpen:false}
  if(parent)groups.find(o=>o.name===parent).children.push(g)
  groups.push(g);return name
 }
 node('grip',[0,0,0],null);node('wood')
 function cube(group,label,x,y,z,a,b,d,color,rot=0,kind='wood'){
  const p=[x,y,z].map(num),s=[a,b,d],faces={}
  for(let j=0;j<6;j++){
   const width=Math.max(1,Math.round([d,d,a,a,a,a][j]*5)),height=Math.max(1,Math.round([b,b,d,d,b,b][j]*5))
   if(x0+width+1>S){x0=1;y0+=row+2;row=0}
   row=Math.max(row,height)
   if(y0+height+1>S)throw Error('贴图空间不足')
   for(let v=0;v<height;v++){
    let line=rand()*21-11
    for(let u=0;u<width;u++){
     if(rand()<.097)line=rand()*20-10
     let delta=line+(rand()-.5)*10+(v===0?12:v===height-1?-13:0)
     if(kind==='metal')delta=[-26,16,28,-10,5,-23,8,0][Math.floor(v*8/height)]+(u===0?21:0)
     if(kind==='light')delta=13
     base.fillStyle=tint(color,1,delta);base.fillRect(x0+u-(u===0),y0+v-(v===0),1+(u===0)+(u===width-1),1+(v===0)+(v===height-1))
    }
   }
   if(kind==='light'){glow.fillStyle=color;glow.fillRect(x0-1,y0-1,width+2,height+2)}
   faces[names[j]]={texture:0,uv:[x0,y0,x0+width,y0+height]};x0+=width+2
  }
  const o={name:label,type:'cube',uuid:uid(),origin:p,rotation:[0,0,num(rot)],box_uv:false,faces,from:p.map((v,i)=>num(v-s[i]/2)),to:p.map((v,i)=>num(v+s[i]/2))}
  cubes.push({o,group,s,kind});groups.find(g=>g.name===group).children.push(o.uuid)
 }
 const wood=(name,x,len,t,f,rot=0,y=0)=>cube('wood',name,x,y,0,len,t,t,tint(w.color,f),rot)
 // Five shallow reliefs let the handle keep its silhouette with the brass removed.
 wood('handle',-.1,5.72,1.46,.72)
 wood('butt',-3.12,.56,1.64,.95);wood('heel',-3.44,.22,1.35,.71)
 wood('heel_bead',-2.75,.32,1.84,.82)
 for(let j=0;j<5;j++)wood('carved_grip',-2.05+j*.93,.817,1.55+.087*Math.cos(j*1.57),.79+.045*(j%2))
 wood('neck',2.57,.48,1.84,.81);wood('collar',3.03,.55,1.65,.96)
 wood('shoulder',3.47,.45,1.42,.89);wood('stock',5.5,3.75,1.2,1)
 let x=7.34,y=0
 const axis=[]
 for(let [i,[len,t,angle]] of [[4.95,1,w.bend],[3.22,.73,w.bend*.45],[1.94,.466,w.bend*.45]].entries()){
  const dx=len*Math.cos(angle*RAD),dy=len*Math.sin(angle*RAD)
  axis.push({x,y,t,angle,len});wood('shaft_'+i,x+dx/2,len+.064,t,1+.045*i,angle,y+dy/2);x+=dx;y+=dy
 }
 node('tip',[x,y,0])
 if(r.positions.length){
  node('brass')
  for(const part of r.positions){
   let pos=part==='collar'?2.782:-2.636
   for(let [offset,len,size,color] of [[0,.36,1.932,'#be8341'],[-.188,.084,1.967,'#efc370'],[.188,.084,1.967,'#ffce7b']])
    cube('brass',part,pos+offset,0,0,len,size,size,color,0,'metal')
  }
 }
 const inlays=[]
 function inlay(x,y,t,l,h,angle=0){
  const key=node('inlay_'+inlays.length,[x,y,0]);inlays.push(key)
  for(let s of [-1,1])cube(key,'core',x,y,s*(t*.5+.016),l,h,.046,lit,angle,'light')
 }
 inlay(3.99,0,1.2,.34,.34,45);inlay(4.64,0,1.2,.59,.14);inlay(5.34,0,1.2,.34,.14)
 inlay(5.91,0,1.2,.23,.14)
 for(let [index,offset] of [[0,.42],[0,.91],[1,.43],[2,1.46]]){
  let a=axis[index];inlay(a.x+offset*Math.cos(a.angle*RAD),a.y+offset*Math.sin(a.angle*RAD),a.t,index===2?.51:.21,index===2?.16:.12,a.angle)
 }
 const meta={schema:catalog.schema,id,...cfg,grip:[0,0,0],tip:[num(x),num(y),0],units_per_block:16,axis:'+X',glow:c.light,effect:c.mode,period:c.period,cast:catalog.cast}
 const rig=new T.Group(),nodes={}
 const textures=canvases.map(a=>{const t=new T.CanvasTexture(a);t.colorSpace=T.SRGBColorSpace;t.magFilter=t.minFilter=T.NearestFilter;t.generateMipmaps=false;return t})
 const mats=[0,1].map(metal=>new T.MeshStandardMaterial({map:textures[0],emissiveMap:textures[1],emissive:0xffffff,roughness:metal?.32:.79,metalness:metal?.38:0}))
 for(let b of groups){
  const n=b.parent?new T.Group():rig;n.name=b.name;nodes[b.name]=n
  if(b.parent){n.position.fromArray(b.origin).multiplyScalar(1/16);nodes[b.parent].add(n)}
 }
 rig.userData=meta
 for(const {o,group,s,kind} of cubes){
  let geo=new T.BoxGeometry(...s.map(k=>k/16)),uv=geo.attributes.uv
  names.forEach((key,j)=>{
   let [a,b,c,d]=o.faces[key].uv
   for(let i=j*4;i<j*4+4;i++)uv.setXY(i,(uv.getX(i)?c:a)/S,1-(uv.getY(i)?b:d)/S)
  })
  const m=new T.Mesh(geo,mats[+(kind==='metal')])
  m.name=o.name;m.rotation.z=o.rotation[2]*RAD
  m.position.fromArray(o.origin).multiplyScalar(1/16).sub(nodes[group].position);nodes[group].add(m)
 }
 function pose(k,sec){
  const cast=k==='cast',u=cast?sec/catalog.cast.duration:sec/c.period
  const pull=cast?smooth(sec/.75)-smooth((sec-.75)/.125):0
  const snap=cast?smooth((sec-.75)/.125)-smooth((sec-.875)/.625):0
  let v={grip:{rotation:cast?[11*pull,-14*pull+6*snap,29*pull-22*snap]:[0,0,0]}}
  for(let [j,key] of inlays.entries()){
   const a=u*Math.PI*2
   let light=c.mode==='breath'?.56-.37*Math.cos(a):c.mode==='pulse'?.16+.84*(Math.pow(.5+.5*Math.cos(a-1.6),17)+.55*Math.pow(.5+.5*Math.cos(a-2.95),21)):.14+.86*Math.pow(.5+.5*Math.cos(a-j*.71),3)
   if(cast)light=.18+.82*(pull+snap)*(.7+.3*Math.cos(sec*15-j*.76))
   v[key]={scale:[.55+.63*light,.66+.45*light,.9+.18*light].map(num)}
  }
  return v
 }
 const actions={idle:c.period,cast:catalog.cast.duration},animations=[],clips=[]
 for(let [k,duration] of Object.entries(actions)){
  const times=Array.from({length:Math.round(duration*24)+1},(_,j)=>j/24)
  const samples=times.map(t=>pose(k,t)),animators={},tracks=[]
  for(let [key,dict] of Object.entries(samples[0]))for(let channel of Object.keys(dict)){
   let rot=channel==='rotation',g=groups.find(b=>b.name===key),vals=samples.map(p=>p[key][channel])
   if(rot&&k==='idle')continue
   animators[g.uuid]={name:key,type:'bone',keyframes:vals.map(([x,y,z],i)=>({uuid:uid(),channel,time:num(times[i]),interpolation:'linear',data_points:[{x:String(num(rot?-x:x)),y:String(num(rot?-y:y)),z:String(num(z))}]}))}
   if(rot)tracks.push(new T.QuaternionKeyframeTrack(key+'.quaternion',times,vals.flatMap(([x,y,z])=>new T.Quaternion().setFromEuler(new T.Euler(x*RAD,y*RAD,z*RAD,'ZYX')).toArray())))
   else tracks.push(new T.VectorKeyframeTrack(key+'.scale',times,vals.flat()))
  }
  animations.push({name:'animation.wand.'+k,uuid:uid(),length:duration,snapping:24,loop:k==='cast'?'once':'loop',animators})
  clips.push(new T.AnimationClip(k,duration,tracks))
 }
 const bb={meta:{format_version:'4.10',model_format:'free',box_uv:false},name:id,resolution:{width:S,height:S},elements:cubes.map(q=>q.o),outliner:[groups[0]],textures:[{name:id+'.png',id:'0',uuid:uid(),source:canvases[0].toDataURL(),internal:true,width:S,height:S,uv_width:S,uv_height:S}],animations}
 function apply(k,t){
  let p=pose(k,t)
  rig.rotation.set(...p.grip.rotation.map(a=>a*RAD),'ZYX')
  inlays.forEach(key=>nodes[key].scale.fromArray(p[key].scale))
 }
 async function glb(){
  const copy=rig.clone(true)
  copy.rotation.set(0,0,0);for(let key of inlays){let n=copy.getObjectByName(key);n.scale.setScalar(1);n.visible=true}
  return new GLTFExporter().parseAsync(copy,{binary:true,animations:clips,trs:true})
 }
 function dispose(){rig.traverse(o=>o.geometry?.dispose());for(let t of [...mats,...textures])t.dispose()}
 return {meta,bb,rig,nodes,clips,canvases,apply,glb,dispose}
}