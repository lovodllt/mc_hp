from pack import *
import zipfile,hashlib,shutil
from PIL import Image
alltitles={k:v[0] for k,v in titles.items()}
alltitles.update(disarm='除你武器',stun='昏昏倒地')
three=read(Path('work/three.js'))
entries=[]
for id in ['mimic','broom','cauldron','wraith','hippogriff','disarm','stun','apothecary','librarian','watch','butterbeer','fireworks']:
 source=read(assetdir(id)/'preview.html')
 s=source.replace(mapping,'IMPORT_MAP_HERE').replace(three,'LIB_HERE')
 assert s.replace('IMPORT_MAP_HERE',mapping).replace('LIB_HERE',three)==source
 entries.append([id,alltitles[id],s])
payload=json.dumps(dict(entries=entries,map=mapping,lib=three),ensure_ascii=False).replace('<','\\u003c')
(base/'魔法图鉴.html').write_text(read(w/'gallery.html').replace('TABLE',payload),encoding='utf8')
def contact(name,keys,cols,W,H):
 if not all((w/'frames'/(k+'.jpg')).exists() for k in keys) and (base/(name+'.jpg')).exists():return
 im=Image.new('RGB',(cols*W,H*(len(keys)//cols)))
 for i,f in enumerate(keys):
  im.paste(Image.open(w/'frames'/(f+'.jpg')).resize((W,H),Image.Resampling.LANCZOS),(i%cols*W,i//cols*H))
 im.save(base/(name+'.jpg'),quality=94)
contact('revisions',['mimic0','cauldron0','wraith0','hippogriff0'],2,720,450)
contact('village',['show/apothecary15','show/librarian15','show/watch15'],3,448,640)
contact('villagers',['apothecary0','librarian0','watch0','apothecary1','librarian1','watch1'],3,506,316)
contact('items',['butterbeer0','fireworks0','fireworks1'],3,506,316)
contact('duel',['disarm2','disarm4','disarm5','stun2','stun3','stun5'],3,512,288)
(base/'README.md').write_text(read(w/'notes.md'),encoding='utf8')
archive=base.parent/'魔法图鉴-资产包.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for key,rel in paths.items():
  for f in sorted(assetdir(key).rglob('*')):
   if f.is_file():z.write(f,'folio/'+f.relative_to('outputs').as_posix())
 for f in sorted(base.rglob('*')):
  if f.is_file() and f.name!='魔法图鉴.html' and f.suffix!='.gif':z.write(f,'folio/'+f.relative_to(base).as_posix())
 z.write(lib/'LICENSE','folio/THREE-LICENSE.txt')
 z.write('work/three.js','folio/three.js')
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None and sum(n.endswith('.bbmodel') for n in z.namelist())==21
 assert sum(n.endswith('.html') for n in z.namelist())==12
 print('HTML', (base/'魔法图鉴.html').stat().st_size, 'ZIP',archive.stat().st_size)

