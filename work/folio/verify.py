from pack import *
v=read(Path('work/thestral_v2/verify.py'))
v=v[:v.index('folder=')]+v[v.index('raw='):v.index('assert abs(base')] + v[v.index('clips={}'):v.index(' print(a[')]
v=v.replace("folder/'thestral.glb'","folder/(prefix+'.glb')").replace("folder/'thestral.bbmodel'","folder/(prefix+'.bbmodel')").replace("'thestral.","prefix+'.").replace("'thestral_","prefix+'_").replace('(512,512)','(size0,size0)')
v=v.replace('ys=[bounds','series=[bounds').replace(')[:,1].min() for i',') for i')
v+="""
 pts=np.vstack(series)
 mn=pts.min(0);mx=pts.max(0)
 assert mn[1]>-.0001,(prefix,mn)
 if prefix=='cauldron':assert np.max(np.abs(pts[:,[0,2]]))<.50001 and mn[1]>-.00001 and mx[1]<1
 clips[a['name']]=[round(mn[1],5),round(mx[1],4)]
assert {a['name'] for a in m['animations']}==set(meta['clips'])
assert set([x['name'] for x in m['nodes']])>=set([meta['nodes'].get('seat','root')])
if prefix=='mimic':assert not any('leg' in n['name'] for n in m['nodes'])
if prefix=='wraith':assert not any('heart' in n['name'] for n in bb['elements'])
if not prefix.startswith('broom_') or prefix=='broom_oak':print(prefix,clips)
"""
assert len(manifest)==10 and len(manifest['broom'])==12
for id,metas in manifest.items():
 for meta in (metas.values() if id=='broom' else [metas]):
  exec(v,dict(folder=(Path('outputs')/meta['path']).parent,prefix=meta['id'],meta=meta,size0=meta['texture']))
print('verified 21 GLB and BB pairs')




