from pathlib import Path
exec(Path('work/folio/pack.py').read_text('utf-8-sig').split('manifest=json')[0])
import sys,zipfile
base=Path('outputs/entities/creatures/pygmy_puff')
files={id:enc((base/id/f'pygmy_puff_{id}.glb').read_bytes()) for id in ('pink','purple')}
files['puffskein']=enc((base.parent/'puffskein/puffskein.glb').read_bytes())
page=read(Path('work/moonlit/pygmy.html')).replace('IMPORTMAP',mapping).replace('FILES',json.dumps(files))
(base/'preview.html').write_text(page+license,'utf8')
if 'release' in sys.argv:
 arch=base/'pygmy_puff.zip'
 with zipfile.ZipFile(arch,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(base.rglob('*')):
   if p.is_file() and p.suffix!='.zip':z.write(p,p.relative_to(base.parent))
 with zipfile.ZipFile(arch) as z:
  assert z.testzip() is None and len(z.namelist())==15
 print(arch,arch.stat().st_size)
