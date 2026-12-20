// Cast intensity controls anticipation, while the bolt keeps its own short travel time.
function spellProfile(strength){
 const p=cl(strength),windup=.44+2.46*p
 return {windup,reach:.22+.78*p,flight:8/60,hit:windup+8/60,end:windup+2.9}
}
const profile=spellProfile(1),release=profile.windup,hitTime=profile.hit, duration=profile.end
// time, wand tip, wrist. Smooth through-poses with monotone tangents.
const pathKeys=[
 [0,854,384,1100,638],[.17,862,395,1108,642],
 [.47,811,555,1136,656],[.68,589,565,958,619],[.99,365,412,778,520],
 [1.23,417,244,768,479],[1.53,651,142,881,481],
 [1.84,876,142,1026,513],[2.06,948,192,1087,552],
 [2.39,970,191,1099,568],[2.60,979,186,1107,572],
 [2.75,1100,128,1161,527],[2.8,1102,127,1164,518],
 [2.86,1027,274,1142,541],[2.9,961,387,1100,500],
 [2.96,925,418,1063,522],[3.08,936,398,1090,560],[3.24,907,368,1124,607],
 [3.58,890,381,1122,607],[4.28,891,408,1120,622],
 [5.02,942,538,1148,652],[5.74,854,384,1100,638],[5.8,854,384,1100,638]]
function sampleKeys(arr,t){
 let j=1;while(j<arr.length-1&&arr[j][0]<t)j++
 let A=arr[j-1],B=arr[j],P=arr[j-2]||A,C=arr[j+1]||B,h=B[0]-A[0],u=cl((t-A[0])/h)
 return A.slice(1).map((v,k)=>{
 let i=k+1,d=(B[i]-v)/h,l=(v-P[i])/(A[0]-P[0]||1),r=(C[i]-B[i])/(C[0]-B[0]||1)
 let m=l*d>0?2*l*d/(l+d):0,n=r*d>0?2*r*d/(r+d):0
 return mix(v,B[i],u*u*(3-2*u))+h*u*(1-u)*((1-u)*m-u*n)})}
function coords(t){
 let s=t<release?t*2.9/release:2.9+t-release
 let p=sampleKeys(pathKeys,s)
 if(s<2.9)p=p.map((x,i)=>mix(pathKeys[0][i+1],x,mix(profile.reach,1,E(s,2.57,2.9))))
 let a=win(s,2.76,2.9,3.41,4.19),w=win(s,2.08,2.69,2.76,2.84)
 let [x,y,hx,hy]=p
 let v=atan2(y-hy,x-hx),d=atan2(ay-hy,ax-hx)-v
 v+=a*atan2(sin(d),cos(d))*.64
 let L=Math.min(440,Math.hypot(x-hx,y-hy))
 return [hx+cos(v)*L+sin(49*s)*w*1.4,hy+sin(v)*L+cos(42*s)*w*1.3,hx,hy]}
const offhand=group(stage,0,0,0),palm=group(offhand,0,0,0),knuckles=[]
let cloth=0x1d2031,leather=0x493529,skin=0xcf8562,brass=0xc39550
part(offhand,0,-212,-8,105,330,96,cloth)
for(let [h,w,b,c] of [[-76,111,10,brass],[-58,114,24,0x272938],[-40,105,9,brass],[-31,79,18,leather]])part(offhand,0,h,0,w,b,w*.81,c)
part(palm,0,4,0,79,72,37,leather)
part(palm,0,2,20,58,48,5,0x352721)
part(palm,0,-2,25,23,23,4,brass).rotation.z=pi/4
part(palm,0,-2,28,15,15,3,0x197c69).rotation.z=pi/4
for(let i=0;i<4;i++){
 let a=group(palm,29-i*19,35,1),len=[32,37,33,25][i],b=group(a,0,len,0)
 part(a,0,len*.5,0,16,len+2,19,leather);part(a,0,len-6,0,16.4,5,20,i==1?brass:0x725038)
 part(b,0,len*.44,0,15,len*.88,16,skin)
 knuckles.push([a,b])}
let thumb=group(palm,31,-2,6);part(thumb,0,16,0,21,39,22,leather);part(thumb,0,47,-5,18,30,19,skin).rotation.x=-.32
// Lengthen the sleeve behind the cuff for the cross-body reach.
part(sleeve,0,-449,0,124,337,116,cloth)
function pose(t){
 let [x,y,hx,hy]=coords(t),a=atan2(hx-x,hy-y),b=Math.acos(cl(Math.hypot(hx-x,hy-y)/Math.hypot(450,10)))-atan2(10,450)
 wrist.position.set(hx,720-hy,300);wrist.rotation.set(0,0,a,'ZXY');stick.rotation.x=-b
 sleeve.position.set(hx,720-hy,300);sleeve.rotation.set(-.16,.12,atan2(1245-hx,885-hy),'ZXY')
 let u=t<release?t*2.9/release:t-release+2.9
 let rise=win(u,.17,.95,2.59,2.97)*profile.reach,pull=win(u,.9,1.97,2.64,2.9),grip=E(u,2.39,2.76)
 offhand.visible=rise>.001;offhand.position.set(64+114*rise+115*pull,-218+435*rise-53*pull,245)
 offhand.rotation.set(.025,-.35,-.48-.24*pull,'ZXY')
 palm.rotation.set(-.11-.32*pull,.11+.25*pull,.14-.25*pull)
 thumb.rotation.set(-.39,-.28,-.88+grip*.7)
 knuckles.forEach(([f,d],i)=>{f.rotation.set(-.15-i*.07-grip*.9,0,(i-1.65)*(.205-.16*grip));d.rotation.x=-.16-.33*pull-.81*grip-.12*sin(u*5+i)})
 return [x,y,hx,hy]}
