"""Build the portable viewer using the same rigs and pixel textures packaged in Forge."""
from paths import *
import base64
assets=cache/'mc_hp/assets/mc_hp/textures'
def img(key):return 'data:image/png;base64,'+base64.b64encode((assets/(key+'.png')).read_bytes()).decode()
rigs={}
for k in ('ashwinder','horklump'):
 m=json.loads(next((root/'outputs/entities').rglob(k+'.bbmodel')).read_text('utf8'))
 rigs[k]={g:m[g] for g in ('elements','animations','outliner')}
 rigs[k]['tex']=img('model/'+k)
blocks=['wild_gillyweed','tentacula','devils_snare','wild_fluxweed']+['fluxweed_'+str(i) for i in range(8)]
pics={k:img('block/'+k) for k in blocks}
pics['snare_bed']=img('block/snare_bed')
for k in ['fluxweed_sprig','snare_fibre','gillyweed','tentacula_leaf','ashwinder_egg','horklump_juice','night_brew','ember_brew','wiggenweld']:
 pics[k]=img('item/'+k)
for k in ['mana_lock','heal_lock']:pics[k]=img('mob_effect/'+k)
page=(base/'fieldguide.html').read_text('utf8').replace('/*LIB*/',(base.parent/'three.js').read_text('utf8')).replace('/*DATA*/',json.dumps([rigs,pics,json.loads((assets.parent/"snare.json").read_text("utf8"))],ensure_ascii=False,separators=(',',':'))).replace('<!--LICENSE-->','<!--'+(base.parent/'three.LICENSE').read_text('utf8')+'-->')
file=root/'outputs/collections/share/草药与生物图鉴.html'
file.write_text(page,'utf8')
print(file.stat().st_size)