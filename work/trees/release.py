from pathlib import Path
from PIL import Image
import base64,zipfile,json,hashlib
out=Path('outputs')
catalog=out/'collections/trees'
tree=out/'biomes/vegetation/trees'
files=[tree/'README.md',catalog/'trees.jpg',catalog/'杖木图鉴.html']
for id in ['willow','holly','hawthorn']:
 d=tree/id;wood=out/'blocks/wood'/id
 tex=json.loads((wood/'materials.json').read_text('utf8'))['files']
 assert len(tex)==6
 for f in tex.values():
  im=Image.open(wood/f)
  assert im.size==(16,16) and im.mode=='RGBA'
 files.extend([wood/'materials.json',*[wood/f for f in tex.values()]])
 forms=set()
 for i in [1,2,3]:
  p=d/(id+'_'+str(i)+'.json');bb=p.with_suffix('.bbmodel')
  form=json.loads(p.read_text('utf8'));model=json.loads(bb.read_text('utf8'))
  forms.add(p.read_bytes())
  a=form['blocks'];pos={(x,y,z) for x,y,z,t in a}
  assert len(pos)==len(a)==len(model['elements']) and set(t for x,y,z,t in a)=={0,1,2,3}
  assert all(y>=0 for x,y,z in pos) and (0,0,0) in pos
  for cells in [pos,{(x,y,z) for x,y,z,t in a if t in (0,3)}]:
   seen={(0,0,0)};q=list(seen)
   while q:
    x,y,z=q.pop()
    for u,v,w in [(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)]:
     h=x+u,y+v,z+w
     if h not in seen and h in cells:q.append(h);seen.add(h)
   assert cells==seen,p
  assert {tuple(x['from']) for x in model['elements']}=={(x-.5,y,z-.5) for x,y,z in pos}
  assert {x['uuid'] for x in model['elements']}=={i for g in model['outliner'] for i in g['children']}
  for t in model['textures']:
   assert base64.b64decode(t['source'].split(',')[1])==(wood/tex[t['name'][:-4]]).read_bytes()
  files.extend([p,bb])
 assert len(forms)==3
archive=catalog/'杖木资产包.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files:z.write(f,f.relative_to(out).as_posix())
 z.write('work/three.LICENSE','THREE-LICENSE.txt')
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 print('9 trees, 18 textures verified;',len(z.namelist()),'files')
