from pathlib import Path
p=Path('work/astral_stag_v2')
def read(n):return (p/n).read_text(encoding='utf-8-sig')
def save(n,s):(p/n).write_text(s,encoding='utf8')
s=read('stag.py')
s=s[:s.index('ivory=')]+"""ivory='f7fcff';silver='eaf6ff';blue='e2f1ff';night='a8c5db';mid='d7e9f7';light='e7fbff';white='ffffff';teal='cceaff';ink='2a5068'
"""+s[s.index('root=bone'):]
s=s[:s.index(' for j in range(4):\n  box(neck')]+s[s.index(' for fore in [True,False]'):]
s='\n'.join(l for l in s.splitlines() if "box(thigh,'star'" not in l)
save('stag.py',s)
s=read('atlas.py')
s=s[:s.index(' for py in range')]+""" # Uniform surfaces. Preserve the silhouette, muzzle, eyes and antler tips.
 if col in (blue,mid,silver,ivory,light,white,night) and 'eye' not in o['name']:em=max(em,.37)
 atlas.paste(tuple(rgb),(x,y,x2,y2))
 emission.paste(tuple(int(cc*em) for cc in rgb),(x,y,x2,y2))
"""+s[s.index(' for img in [atlas,emission]'):]
save('atlas.py',s.replace('(19,52,92)','(226,241,255)'))
s=read('motion.py')
s=s.replace('miss=[]','''miss=[]
# Each knot is (frame, stride, lift above the contact plane, toe pitch).
# The first five intervals are planted; all hooves share the same stride.
def moon_stride(t):
 f=((t+.5)%1)*24
 knots=[(0,3.75,0,0),(5,-3.75,0,0),(8,-7.65,3.4,25),(10,-8.05,6.4,37),
 (12,-5.25,7.95,40),(14,0,8.8,22),(16,5.3,8.15,1),(18,8.15,6.15,-18),
 (20,8.02,3.48,-15),(22,6.53,1.18,-7),(24,3.75,0,0)]
 j=1
 while knots[j][0]<f:j+=1
 P,A,B,C=knots[j-2] if j>1 else (-1,5.25,0,0),knots[j-1],knots[j],knots[j+1] if j+1<len(knots) else (25,2.25,0,0)
 dt=B[0]-A[0];u=(f-A[0])/dt
 def channel(i):
  d=(B[i]-A[i])/dt;l=(A[i]-P[i])/(A[0]-P[0]);r=(C[i]-B[i])/(C[0]-B[0])
  m=2*d*l/(d+l) if d*l>0 else 0;n=2*d*r/(d+r) if d*r>0 else 0
  if i==1 and A[0]<=5:m=-1.5
  if i==1 and B[0] in [5,24]:n=-1.5
  return A[i]+sm(u)*(B[i]-A[i])+dt*u*(1-u)*((1-u)*m-u*n)
 return [channel(i) for i in [1,2,3]]''')
s=s.replace('if fly:drop=1.16-1.85*cos(a)','if fly:drop=1.22+2.24*cos(a-.66)').replace('10*cos(a+.5)','6*cos(a-.2)').replace('6*cos(a)','4*cos(a-.3)')
s=s[:s.index('  if fly:\n   ph=')]+'''  if fly:
   stride,lift,toe=moon_stride(t)
   # Compensate the pivot above and behind the sole so pitch cannot reverse the swing.
   run=stride+2.52*sin(radians(toe))+.55*(1-cos(radians(toe)))
   rise=2.25+lift+2.52*(cos(radians(toe))-1)+.55*sin(radians(toe))
'''+s[s.index('  # Keep'):]
s=s.replace('if fly:u=A+.053*run+(.067 if front else -.045)*max(0,rise-drop-2.0)*(1-max(0,sin(ph)))','if fly:u=A+.061*run+(.024 if front else -.022)*lift')
save('motion.py',s)
s=read('glb.py').replace('emissiveFactor=[.6,.8,.85]','emissiveFactor=[.86,.91,.94]')
s+='\nexec(compile((w/"moon.py").read_text(encoding="utf-8-sig"),"moon.py","exec"))\n'
save('glb.py',s)
s=read('viewer.html').replace('STAG　 /　 01','STAG　 /　 02').replace('0xd4efff,0x52769f,1.48','0xf5faff,0x869db2,1.38').replace('0x83dcff,2.65','0xc3e7ff,1.79').replace('0x93b4ff,.62','0xe7f7ff,.5')
s=s.replace('if(!o.isMesh)return','if(!o.isMesh||o.material.name==="moonlight")return').replace('if(o.isMesh)o.material','if(o.isMesh&&o.material.name!=="moonlight")o.material')
s=s[:s.index('float drift=')]+'''outgoingLight*=vec3(.83,.86,.89);
outgoingLight+=vec3(.32,.38,.41)*rim+.042;
outgoingLight+=totalEmissiveRadiance*.23;
'''+s[s.index('#include <opaque_fragment>\x60'):]
s=s.replace('for(let k=0;k<4;k++){','if(kind!=="bound")for(let k=0;k<4;k++){').replace('for(let i=0;i<88;i++)','for(let i=0;i<31;i++)')
s=s.replace('spirit?.86:1','spirit?.948:1').replace('scale*.022,.12','scale*.027,.105').replace('scale*.12,.19','scale*.155,.18').replace('55dfff79','d5faff87').replace('95,213,255','202,239,255').replace('6.5:1.4','2.25:.39')
s=s.replace('elev=.125','elev=.228').replace('yaw=-1.025','yaw=-.97').replace('e=.125','e=.228')
s=s.replace("resize();setClip('idle');draw(0)","resize();setClip('bound');draw(.62)")
s=s.replace('spirit?\'#4ebdfe84\'','spirit?(kind==="bound"?"#3676a546":"#5e9ac468")')
save('viewer.html',s)
s=read('render.cjs').replace('e=.125','e=.228').replace('for(let i=0;i<8;i++)','for(let i=0;i<12;i++)').replace('i/8,-1.42,false,0','i/12,-.99,true,.26')
s=s[:s.index('else for(let i=0;i<240;')]+'''else for(let i=0;i<288;i++){let a=i/24
if(a<4)await frame(i,'bound',a,-1.12+.11*Math.sin(a*1.57),true,.27)
else if(a<8)await frame(i,'bound',(a-4)*.5,-1.35+.14*(a-4),true,.18+.035*(a-4))
else await frame(i,'idle',a-8,-.79-.12*(a-8),true,.2)}
'''+s[s.index('}finally{await b.close()'):]
save('render.cjs',s)
save('finish.py',read('finish.py').replace("'20','-i'","'24','-i'").replace("'240','-c:v'","'288','-c:v'").replace('fps=12,scale=576:360','fps=20,scale=672:420').replace('asset.json','asset.json'))
save('verify.py',read('verify.py').replace('revision=1','revision=2').replace("rendering='rigid","effect_model='astral_stag_moon.glb',effect_config='moonstep.json',rendering='rigid").replace("if p.suffix in ['.png','.glb','.bbmodel']","if p.suffix in ['.png','.glb','.bbmodel'] or p.name=='moonstep.json'"))

