# Independent RGBA atlas, plus a glTF copy with the effect attached in the root frame.
# Horizontal quads never inherit the pitch of a lifting hoof.
tile=384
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
 edge=.99*band(.973,.011)+.22*band(.975,.055)+.43*band(.921,.006)
 inside=np.clip((.977-r)*22,0,1)
 # One lit sheet below all four hooves. Silver crescent reflected within the disc.
 moon=np.clip((np.hypot(xx/radius-.116,yy/radius+.062)-.799)*29,0,1)*np.clip((.91-r)*19,0,1)
 core=(.278+.117*exp(-u*6)+.13*band(0,.56)+.048*np.sin(ang*3+14*r-6*u)*r)*inside
 ripple=.43*band(1.018+.11*u,.006)+.15*band(.42+.46*expand,.008)
 impact=0
 for side in [-1,1]:
  for end in [-1,1]:
   h=np.hypot(xx-side*.21/1.55,yy-end*.5234375/1.55)
   impact+=.175*np.exp(-h*h/.017)*exp(-u*4)
 rays=.16*(.5+.5*np.cos(ang*28-3*u))**10*band(.922,.14)
 v=core+edge+.172*moon+ripple+impact+rays
 alpha=np.clip(v+.07*band(.92,.17),0,.88)*fade*np.clip((1-rr)*16,0,1)
 l=np.clip(.046+v*.86,0,1)
 color=np.stack([.24+.76*l,.54+.46*l,.99+.01*l,alpha],axis=-1)
 atlas_fx.paste(Image.fromarray(np.uint8(np.clip(color,0,1)*255)),(i%4*tile,i//4*tile))
atlas_fx.save(out/'moonstep.png')
contact=12;period=24
# Position of the sole midpoint for each supporting hoof, in model space.
land={}
for leg,(pnts,fr,side,chain) in legs.items():
 h=nodes[chain[-1]];pt=np.array([0.,-2.52,.55])/16
 pose0=clips['bound'][1][contact];k=chain[-1]
 while k:
  node=gl['nodes'][nodes[k]]
  pt=mat(pose0.get((k,'rotation'),(0,0,0)))@pt+np.array(node['translation'])+np.array(pose0.get((k,'position'),(0,0,0)))/16
  k=bones[k][1]
 land[chain[-1]]=pt.round(6).tolist()
print('hoof anchors',land)
center=np.mean(list(land.values()),axis=0).tolist()
cfg=dict(center=center,disc_count=1,name='moonstep',clip='bound',frame_rate=period,contact_frame=contact,support_intervals=5,sole_local=[0,-2.52/16,.55/16],anchors_at_contact=land,atlas='moonstep.png',columns=4,rows=4,frames=16,order='row-major',size_in_blocks=3.10,local_motion_per_second=[0,0,-2.25],blend='alpha',orientation='XZ',description='Spawn one filled disc centered on the four soles at contact. Keep the center fixed in world space. In-place playback uses the listed local motion instead.')
write('moonstep.json',cfg)
gl['extensionsUsed']=['KHR_materials_unlit']
gl['images'].append(dict(mimeType='image/png',bufferView=view(png(atlas_fx))))
gl['samplers'].append(dict(magFilter=9729,minFilter=9729,wrapS=33071,wrapT=33071))
gl['textures'].append(dict(source=2,sampler=1))
gl['materials'].append(dict(name='moonlight',alphaMode='BLEND',doubleSided=True,extensions={'KHR_materials_unlit':{}},pbrMetallicRoughness=dict(baseColorTexture=dict(index=2),metallicFactor=0,roughnessFactor=1)))
bound=next(a for a in gl['animations'] if a['name']=='bound')
timeline=accessor([i/24 for i in range(25)],'SCALAR')
def add_channel(node,channel,values,mode):
 bound['channels'].append(dict(sampler=len(bound['samplers']),target=dict(node=node,path=channel)))
 bound['samplers'].append(dict(input=timeline,output=accessor(values,'VEC3'),interpolation=mode))
# Support the animation wrap at t=1 without rewinding any active plane.
for i in range(16):
 frame=(contact+i)%24
 coords=[];uv=[]
 for x,y,z in [center]:
  for l,k in [(0,0),(0,1),(1,0),(1,0),(0,1),(1,1)]:
   coords.append([x+(l-.5)*3.10,y-.003,z+(k-.5)*3.10])
   uv.append([(i%4+.005+.99*l)/4,(i//4+.005+.99*k)/4])
 primitive=dict(material=1,attributes=dict(POSITION=accessor(coords,'VEC3'),TEXCOORD_0=accessor(uv,'VEC2')))
 gl['meshes'].append(dict(name=f'moonstep_{i:02}',primitives=[primitive]))
 id0=len(gl['nodes']);gl['nodes'][0]['children'].append(id0)
 gl['nodes'].append(dict(name=f'moonstep_{i:02}',mesh=len(gl['meshes'])-1,scale=[0,0,0]))
 add_channel(id0,'scale',[[1,1,1] if (j%24)==frame else [0,0,0] for j in range(25)],'STEP')
 add_channel(id0,'translation',[[0,0,-2.25*(i+((j-frame+12)%24-12))/24] for j in range(25)],'LINEAR')
gl['buffers']=[dict(byteLength=len(binary))]
desc=json.dumps(gl,separators=(',',':')).encode();desc+=b' '*(-len(desc)%4)
payload=struct.pack('<I4s',len(desc),b'JSON')+desc+struct.pack('<I4s',len(binary),b'BIN\0')+binary
blob=struct.pack('<4sII',b'glTF',2,12+len(payload))+payload
(out/'astral_stag_moon.glb').write_bytes(blob)



