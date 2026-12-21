// Shade only the nearest volume boundary. This keeps overlapping joints from turning opaque.
const uniforms={clock:{value:0}},pass=new T.WebGLRenderTarget(1,1,{depthBuffer:true})
const field=new T.ShaderMaterial({
uniforms:{stime:uniforms.clock,baseMap:{value:null},emitMap:{value:null}},
vertexShader:`
varying vec3 wp; varying vec2 st; varying vec3 vn;
void main(){st=uv;wp=(modelMatrix*vec4(position,1.)).xyz;vn=normalize(normalMatrix*normal);
gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`
uniform float stime; uniform sampler2D baseMap; uniform sampler2D emitMap;
varying vec3 wp; varying vec2 st; varying vec3 vn;
void main(){
  vec4 base=texture2D(baseMap,st);
  float em=texture2D(emitMap,st).b;
  float rim=pow(1.-abs(vn.z),2.2);
  float pale=clamp(.33*rim+.93*(base.a-.29)+.18*max(0.,vn.y),0.,1.);
  vec3 light=mix(vec3(.44,.742,1.),vec3(.974,1.,1.),pale);
  float density=clamp(.093+.465*base.a+.132*em+.21*rim,.23,.96);
  gl_FragColor=vec4(light,density);
}`})
const post=new T.Scene(),ortho=new T.OrthographicCamera(-1,1,1,-1,0,2)
let texel={value:new T.Vector2()}
post.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,uniforms:{source:{value:pass.texture},px:texel},
vertexShader:`varying vec2 st; void main(){st=uv;gl_Position=vec4(position.xy,0.,1.);}`,
fragmentShader:`
uniform sampler2D source; uniform vec2 px; varying vec2 st;
void main(){
 vec4 f=texture2D(source,st); if(f.a<.005)discard;
 float nearEdge=0.;float softEdge=0.;
 for(int i=0;i<8;i++){
  float a=float(i)*.78539816;
  vec2 v=vec2(cos(a),sin(a))*px;
  nearEdge+=1.-step(.01,texture2D(source,st+v*1.6).a);
  softEdge+=1.-step(.01,texture2D(source,st+v*6.).a);
 }
 float line=clamp(nearEdge*.34+softEdge*.07,0.,1.);
 gl_FragColor=vec4(mix(f.rgb,vec3(.91,.985,1.),line),mix(f.a,.987,line));
}`})))
let baseMat
actor.traverse(o=>{if(!o.isMesh)return
 if(o.material.name==='moonlight'){o.layers.set(1);return}
 if(!baseMat){baseMat=o.material;field.uniforms.baseMap.value=o.material.map;field.uniforms.emitMap.value=o.material.emissiveMap}
})
function style(on){spirit=on;$('skin').classList.toggle('sel',on);$('skin').textContent=on?'灵体':'原色'}
function renderLayers(){
 r.autoClear=false
 if(!spirit){cam.layers.enableAll();r.clear();r.render(scene,cam);cam.layers.set(0);return}
 if(pass.width!==W||pass.height!==H)pass.setSize(W,H)
 texel.value.set(H/680/W,1/680)
 cam.layers.set(0);scene.overrideMaterial=field;r.setRenderTarget(pass);r.clear();r.render(scene,cam)
 scene.overrideMaterial=null;r.setRenderTarget(null);r.clear();cam.layers.set(1);r.render(scene,cam);cam.layers.set(0)
 drawVeils();r.render(post,ortho)
}
