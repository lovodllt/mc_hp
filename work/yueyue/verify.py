from pathlib import Path
s=Path('work/thestral_v2/verify.py').read_text('utf-8-sig').split('manifest=dict')[0]
exec(s.replace('mounts/thestral','creatures/yueyue').replace('thestral','yueyue').replace('(512,512)','(64,64)'))
meta=json.loads((folder/'asset.json').read_text('utf8'))
assert m['materials'][0]['alphaMode']=='BLEND'
assert {k:v['seconds'] for k,v in clips.items()}==meta['clips']
assert {a['name'].split('.')[-1] for a in bb['animations']}==set(clips)
assert len(bids)==12 and all(sum(f['texture'] is not None for f in p['faces'].values())>=1 for p in bb['elements'])
assert set(clips)=={'idle','wriggle','look','bounce'}
assert not any(n['name']=='trail_tip' for n in m['nodes'])
for a in m['animations']:
 vals={}
 for c in a['channels']:
  key=m['nodes'][c['target']['node']]['name'],c['target']['path']
  vals[key]=read(a['samplers'][c['sampler']]['output'])
 sx=vals['jelly','scale'][:,0]
 lag=np.zeros_like(sx)
 for offset,node in enumerate(meta['motion']['regions'],9):
  if (node,'translation') in vals:
   assert np.allclose(vals[node,'translation'][:,0]*16,offset+lag,atol=.0001)
  lag+=vals[node,'scale'][:,0]-1
 if a['name']=='wriggle':
  # At each stride the leading edge moves first and the back catches up.
  step=meta['motion']['distance']*16
  for cycle in range(3):
   i=6+cycle*20
   q=np.arange(21)/20;pull=.5-.5*np.cos(q*np.pi*2)
   front=np.where(q<.5,pull,1);rear=np.where(q<.5,0,1-pull)
   advance=step*(.75*front+.25*rear)
   scale=sx[i:i+21]
   assert np.allclose(advance+12*(scale-1),step*front,atol=.0002)
   assert np.allclose(advance-12*(scale-1)-lag[i:i+21]*scale,step*rear,atol=.0002)
 else:assert np.all(lag==0)
trail=meta['trail']; size=np.array(Image.open(folder/trail['mask']).size)
assert np.allclose(size/32,dims[[0,2]])
assert np.allclose(size/32,trail['size_blocks'])
print(len(parts),'parts,',len(base)//3,'triangles, bounds',dims,'contact',size)
