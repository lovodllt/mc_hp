// Ground-space stamp sweep. Positive X points behind the moving creature.
// Shape and scale come from the mesh's bottom surface.
const cfg=(SLIMECONFIG).trail,ppm=cfg.texels_per_block
const mask=new Image();mask.src='data:image/png;base64,MASK64';await mask.decode()
function layer(w,h){
 const canvas=document.createElement('canvas');canvas.width=w;canvas.height=h
 return canvas.getContext('2d',{willReadFrequently:true})
}
const footprint=layer(mask.width,mask.height)
footprint.drawImage(mask,0,0)
const offsets=[],src=footprint.getImageData(0,0,mask.width,mask.height).data
const nx=224,nz=80,ox=176,oz=40
for(let z=0;z<mask.height;z++)for(let x=0;x<mask.width;x++){
 if(x>=Math.floor(mask.width*.37)&&src[(z*mask.width+x)*4+3]) offsets.push(x-cfg.origin_px[0]+nx*(z-cfg.origin_px[1]))
}
const stamps=layer(nx,nz),img=stamps.createImageData(nx,nz),rgba=img.data
const birth=new Float32Array(nx*nz)
const step=(SLIMECONFIG).motion
function phaseAt(t){
 const q=min(step.cycles,max(0,(t-step.start)/step.cycle)),n=Math.floor(q),frac=q-n
 // Linear sample interpolation matches the exported rigid tracks.
 const i=frac*20,j=Math.floor(i),u=i-j
 const half=k=>.5-.5*cos(TAU*k/20)
 const pull=half(j)*(1-u)+half(j+1)*u
 const front=n+(frac<.5?pull:1),rear=n+(frac<.5?0:1-pull)
 return {front,rear}
}
function stride(t){
 const {front,rear}=phaseAt(t)
 return step.distance*(step.advance_fraction*front+(1-step.advance_fraction)*rear)
}
function pathZ(d){return 0}
function smooth(a,b,t){const q=min(1,max(0,(t-a)/(b-a)));return q*q*(3-2*q)}
function noise(x,z){const k=sin(133*x+z*541)*97361;return k-Math.floor(k)}
// One timestamp per ground pixel, so a stationary stamp cannot accumulate brightness.
function raster(t){
 birth.fill(-99);rgba.fill(0)
 const last=Math.floor(t*96+.00001)
 let prev=0
 for(let j=1;j<=last;j++){
  const stamp=j/96,d=phaseAt(stamp).rear*step.distance
  if(d-prev<cfg.min_distance)continue
  prev=d
  if(t-stamp>=cfg.lifetime)continue
  const center=(oz+Math.round(pathZ(d)*ppm))*nx+ox-Math.round(d*ppm)+Math.round(cfg.origin_px[0]-mask.width/2)
  for(const k of offsets)birth[center+k]=stamp
 }
 const live=i=>t-birth[i]<cfg.lifetime
 let pixels=0
 for(let i=nx;i<birth.length-nx;i++){
  if(!live(i))continue
  const x=i%nx,z=Math.floor(i/nx),age=(t-birth[i])/cfg.lifetime
  const rim=!live(i-1)||!live(i+1)||!live(i-nx)||!live(i+nx)
  const shine=!rim&&(!live(i-2*nx)||!live(i-3*nx)||!live(i+2))&&noise(x>>2,z>>2)>.26
  const fleck=noise(x>>1,z)>.982&&noise(x,z)>.22
  const mottled=noise(x>>2,z>>1)
  const a=(1-smooth(.12,.99,age))*(rim?.79:shine||fleck?.94:.64+.08*mottled)
  if(a<.008)continue
  pixels++
  const k=i*4
  rgba[k]=255;rgba[k+1]=shine||fleck?248:rim?160:194+28*mottled
  rgba[k+2]=shine||fleck?169:rim?19:34+22*mottled;rgba[k+3]=a*255
 }
 stamps.putImageData(img,0,0)
 return pixels
}
// The paving and the slime share a single world transform.
const pavement=layer(128,128)
for(let j=0;j<8;j++)for(let i=-1;i<5;i++){
 const x=i*32+(j%2)*16,y=j*16
 pavement.fillStyle='#1b1b36';pavement.fillRect(x,y,32,16)
 pavement.fillStyle=['#423d5d','#403b59','#393857','#3d395b'][Math.floor(noise(i%4,j)*4)]
 pavement.fillRect(x,y,31,15)
 pavement.fillStyle='#9c9cc727';pavement.fillRect(x,y,31,1)
 for(let k=0;k<20;k++){
  pavement.fillStyle=k%2?'#c5b8ff0f':'#17133528'
  pavement.fillRect(x+Math.floor(noise(i%4+3*k,j)*28),y+Math.floor(noise(4*j,k)*13)+1,2+k%3,1)
 }
}
const groundPattern=g.createPattern(pavement.canvas,'repeat')
function floorSpace(d){
 const o=project(new T.Vector3(base.x+d,0,base.z-pathZ(d)))
 const p=project(new T.Vector3(base.x+d+1,0,base.z-pathZ(d)))
 const q=project(new T.Vector3(base.x+d,0,base.z-pathZ(d)+1))
 g.setTransform((p[0]-o[0])/ppm,(p[1]-o[1])/ppm,(q[0]-o[0])/ppm,(q[1]-o[1])/ppm,o[0],o[1]);g.imageSmoothingEnabled=false
}
function floorTiles(water){
 if(elev<.035)return
 g.save();g.beginPath();g.rect(0,water,W,H-water);g.clip()
 floorSpace(mode==='wriggle'?stride(clock):0)
 g.globalAlpha=.72;g.fillStyle=groundPattern;g.fillRect(-1600,-2300,3200,4600)
 g.restore()
}
const strips={visible:false}
function updateWake(t){
 strips.visible=mode==='wriggle'&&fx&&raster(t)>0
 if(!strips.visible||elev<=.001)return
 g.save();floorSpace(stride(t));g.drawImage(stamps.canvas,-ox,-oz);g.restore()
}
