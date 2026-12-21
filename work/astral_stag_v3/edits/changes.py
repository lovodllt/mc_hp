from pathlib import Path
d=Path('work/astral_stag_v3')
def get(p):return (d/p).read_text(encoding='utf-8-sig')
def save(p,s):(d/p).write_text(s,encoding='utf8')
s=get('stag.py');s=s[:s.index('ivory=')]+"""ivory='caf0ff';silver='addfff';blue='82c9ff';night='639bde';mid='73b7fa';light='d8f6ff';white='f4fbff';teal='8cefff';ink='2d61a2'
"""+s[s.index('root=bone'):]
save('stag.py',s)
s=get('atlas.py').replace("Image.new('RGB',(S,S),(226,241,255))","Image.new('RGBA',(S,S),(149,210,254,0))")
s=s.replace('em=max(em,.29)','em=max(em,.64)').replace('atlas.paste(tuple(rgb),','''opacity={mid:104,blue:100,night:132,silver:144,ivory:161,light:212,white:241,ink:198}.get(col,170)
 if key.startswith('antler'):opacity=max(opacity,193)
 if key=='head':opacity=max(opacity,149)
 atlas.paste((*rgb,opacity),''')
save('atlas.py',s)
s=get('glb.py').replace("name='astral_silver',pbr","name='astral_silver',alphaMode='BLEND',pbr").replace('[.86,.91,.94]','[.87,.96,1.]')
save('glb.py',s)
s=get('moon.py')
s=s[:s.index('tile=')]+'''tile=384
atlas_fx=Image.new('RGBA',(tile*4,tile*4))
yy,xx=np.mgrid[-1:1:tile*1j,-1:1:tile*1j]
rr=np.hypot(xx,yy);ang=np.arctan2(yy,xx)
for i in range(16):
 u=i/15
 expand=1-exp(-i*.58)
 fade=1-sm((u-.38)/.62)
 radius=.643+.094*expand+.11*u
 r=rr/radius
 def band(center,width):return np.exp(-((r-center)/width)**2)
 edge=.99*band(.973,.011)+.37*band(.975,.055)+.77*band(.921,.006)
 inside=np.clip((.977-r)*22,0,1)
 # One lit sheet below all four hooves. Silver crescent reflected within the disc.
 moon=np.clip((np.hypot(xx/radius-.116,yy/radius+.062)-.799)*29,0,1)*np.clip((.91-r)*19,0,1)
 core=(.39+.23*exp(-u*6)+.17*band(0,.56)+.048*np.sin(ang*3+14*r-6*u)*r)*inside
 ripple=.66*band(1.018+.11*u,.006)+.31*band(.42+.46*expand,.008)
 impact=0
 for side in [-1,1]:
  for end in [-1,1]:
   h=np.hypot(xx-side*.21/1.55,yy-end*.5234375/1.55)
   impact+=.58*np.exp(-h*h/.017)*exp(-u*4)
 rays=.16*(.5+.5*np.cos(ang*28-3*u))**10*band(.922,.14)
 v=core+edge+.37*moon+ripple+impact+rays
 alpha=np.clip(v+.14*band(.92,.17),0,1)*fade*np.clip((1-rr)*16,0,1)
 l=np.clip(.09+v*.91,0,1)
 color=np.stack([.24+.76*l,.54+.46*l,.99+.01*l,alpha],axis=-1)
 atlas_fx.paste(Image.fromarray(np.uint8(np.clip(color,0,1)*255)),(i%4*tile,i//4*tile))
'''+s[s.index('atlas_fx.save'):]
s=s.replace('cfg=dict(name=',"center=np.mean(list(land.values()),axis=0).tolist()\ncfg=dict(center=center,disc_count=1,name=").replace('size_in_blocks=1.12','size_in_blocks=3.10').replace('Spawn one horizontal sprite at each sole at contact.','Spawn one filled disc centered on the four soles at contact.')
s=s.replace('for x,y,z in land.values():','for x,y,z in [center]:').replace(')*1.12',')*3.10').replace('y-.002','y-.003')
save('moon.py',s)
s=get('verify.py').replace('revision=2','revision=3')
save('verify.py',s)
s=get('render.cjs').replace('-.99,true,.26','-.99,true,.26').replace('-.79-.12','-.79-.12')
save('render.cjs',s)

