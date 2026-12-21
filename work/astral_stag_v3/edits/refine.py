from pathlib import Path
d=Path("work/astral_stag_v3")
def get(f):return (d/f).read_text(encoding='utf-8-sig')
def put(f,s):(d/f).write_text(s,encoding='utf8')
s=get("stag.py")
s='\n'.join(l for l in s.splitlines() if not any("'"+v+"'" in l for v in ['eye','eye surround','luminous iris','brow','nose','nostril','crown jewel','blaze']))
s=s.replace("(s*2.68,33.56,16.1),(1.44,2.94,3.81),blue","(s*2.68,33.56,16.1),(1.44,2.94,3.81),silver")
put("stag.py",s)
s=get('spirit.js').split('function streamers(')[0]
s=s[:s.index("  float theta=")]+"""  float rim=pow(1.-abs(vn.z),2.2);
  float pale=clamp(.33*rim+.93*(base.a-.29)+.18*max(0.,vn.y),0.,1.);
  vec3 light=mix(vec3(.44,.742,1.),vec3(.974,1.,1.),pale);
  float density=clamp(.093+.465*base.a+.132*em+.21*rim,.23,.96);
"""+s[s.index('  gl_FragColor=vec4(light'):];s=s.replace('r.render(post,ortho)','drawVeils();r.render(post,ortho)')
put('spirit.js',s)
s=get('viewer.html').replace('if(spirit)streamers(t,scale);','')
s=s[:s.index("if(kind==='walk'){")]+s[s.index('g.restore()}\n',s.index("if(kind==='walk'){")):]
put('viewer.html',s)
s=get('package.py').replace(".replace('SPIRITCODE',(w/'spirit.js').read_text(encoding='utf-8-sig'))",".replace('SPIRITCODE',(w/'spirit.js').read_text(encoding='utf-8-sig')+'\\n'+(w/'veils.js').read_text(encoding='utf-8-sig'))")
put('package.py',s)
s=get('verify.py').replace("rigid hierarchy, emissive RGB. Rim light, halo, particles and trails are preview-only.","rigid hierarchy, translucent RGBA and emissive RGB. Rim light, halo and layered veils are preview-only.")
put('verify.py',s)
s=get('render.cjs').replace("if(process.argv.includes('gait'))","if(process.argv.includes('quick')){for(let [n,t,y] of [['a',.16,-1.25],['b',.66,-.96],['c',.85,-1.24]])await frame(n,'bound',t,y,true,.25);await frame('face','idle',.3,-.45,true,.125,1.2);await frame('raw','idle',0,-.97,false)}else if(process.argv.includes('gait'))")
s=s.replace("length:288","length:192").replace("i<288","i<192").replace("else if(a<8)await frame(i,'bound',(a-4)*.5,-1.35+.14*(a-4),true,.18+.035*(a-4))","else if(a<6)await frame(i,'bound',(a-4)*.5,-1.23+.14*(a-4),true,.23+.03*(a-4))").replace("a-8,-.79-.12*(a-8)","a-6,-.59-.29*(a-6)")
put("render.cjs",s)
s=get('finish.py').replace("'frames:v',288","'frames:v',192").replace("'-frames:v',288","'-frames:v',192")
put("finish.py",s)

