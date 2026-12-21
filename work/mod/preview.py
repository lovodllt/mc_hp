"""Local offline viewer for original ore and hearth artwork. No jar build or installation."""
from pathlib import Path
import json,base64
work=Path(__file__).resolve().parent
cache=work/'cache'
dest=work.parents[1]/'outputs/collections/minerals'
dest.mkdir(parents=True,exist_ok=True)
src=cache/'mc_hp/assets/mc_hp'
textures={}
for t in (src/'textures/block').glob('*.png'):
 if any(z in t.stem for z in ('floo_','amber','moonsilver','dragonfire','shadow','meteorite','stardust')):
  textures[t.stem]='data:image/png;base64,'+base64.b64encode(t.read_bytes()).decode()
for k in 'raw_amber amber_powder raw_moonsilver moonsilver_ingot moonsilver_ring dragonfire_crystal shadow_crystal stardust meteoric_iron star_core floo_powder floo_box floo_permit'.split():
 textures[k]='data:image/png;base64,'+base64.b64encode((src/f'textures/item/{k}.png').read_bytes()).decode()
def read(f):return f.read_text('utf8')
models=[json.loads(read(src/f'models/block/{s}_cluster.json')) for s in ('dragonfire','shadow')]
lib=work.parent/'node_modules/three'
page=read(work/'gallery.html').replace('/*ENGINE*/',read(lib/'build/three.min.js')).replace('/*DATA*/',json.dumps([textures,models,json.loads(read(cache/'floo.geo.json'))],separators=(',',':')))
(dest/'preview.html').write_text(page+'<!--'+read(lib/'LICENSE')+'-->','utf8')
print(dest)