// Translucent ruled surfaces follow the silhouette from shoulder to tail.
// Vertex coordinates are in block units; no surface deformation on the stag.
const veils=new T.Scene()
const veilParts=[
 // x,y,z relative to spine; reach, full width, offset, opacity
 [-.12,.08,-.39,2.08,.71,0,.32],
 [.12,.27,-.27,1.91,.47,1.34,.29],
 [-.05,-.14,-.52,1.56,.48,2.95,.28],
 [.17,.07,-.54,2.31,.54,4.6,.19],
 [-.1,.18,-.45,1.5,.49,5.72,.21],
 [0,.43,.38,2.20,.39,2.89,.25],
 [.08,.39,.3,2.51,.46,1.22,.27],
 [-.12,.63,.63,1.76,.25,3.71,.155]
]
for(let [x,y,z,len,width,off,weight] of veilParts){
 const M=new T.ShaderMaterial({
 transparent:true,blending:T.AdditiveBlending,depthTest:false,depthWrite:false,side:T.DoubleSide,
 uniforms:{origin:{value:new T.Vector3()},ph:{value:0},strength:{value:1},reach:{value:len},width:{value:width},offset:{value:off},opacity0:{value:weight}},
 vertexShader:`
 varying vec2 st;
 uniform vec3 origin; uniform float strength,ph,reach,width,offset;
 void main(){
 st=uv;float u=uv.x, v=uv.y-.5;float a=u*7.4-ph+offset;
 float sway=sin(a)+.23*cos(1.9*a+offset);
 float spread=(.35+.86*sin(3.14159*u))*(.84+.23*sin(a));
 float fold=.55*sin(a*.86+offset)+.18*cos(a*2.7);
 vec3 p=origin;
 p.z-=strength*reach*u;
 p.x+=strength*(.19*sin(4.*u-ph+offset)*u+v*width*spread*sin(fold));
 p.y+=strength*(.21*u+(.06+.107*u)*sway*smoothstep(0.,.43,u)+v*width*spread*cos(fold)+v*v*.18*sin(a+v*4.));
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
 }`,
 fragmentShader:`
 varying vec2 st;uniform float opacity0,ph,strength,offset;
 void main(){
 float u=st.x,v=st.y;
 float core=exp(-pow(abs(v-.51+.11*sin(10.*u+offset-ph))*5.,2.));
 float feather=pow(max(0.,sin(v*3.141593)),1.5);
 float trail=pow(1.-u,1.08)*smoothstep(.0,.105,u);
 float gleam=.54+.46*sin(10.*u-2.*ph+offset+v*4.);
 float density=opacity0*strength*trail*feather*(.69+.53*core+.34*gleam);
 gl_FragColor=vec4(mix(vec3(.18,.49,.96),vec3(.76,.95,1.),.35*gleam+.53*core),density);
 }`})
 M.forceSinglePass=true
 const plane=new T.Mesh(new T.PlaneGeometry(1,1,60,12),M)
 plane.frustumCulled=false;plane.userData.base=new T.Vector3(x,y,z)
 veils.add(plane)
}
function drawVeils(){
 const spine=actor.getObjectByName('body')
 const speed=kind==='bound'?1:kind==='walk'?.58:.0
 if(!speed)return
 veils.children.forEach(mesh=>{
  let U=mesh.material.uniforms
  U.ph.value=clock/duration*Math.PI*2;U.strength.value=speed
  U.origin.value.copy(mesh.userData.base);spine.localToWorld(U.origin.value)
 })
 r.render(veils,cam)
}

