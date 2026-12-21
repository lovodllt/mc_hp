"""Offline 0.12 asset consistency check. Never launches a client or touches a save."""
import hashlib,json,struct,zipfile,base64
from pathlib import Path

here=Path(__file__).resolve().parent
out=here.parents[1]/'outputs'
jar=here/'cache/mc_hp-1.20.1-forge.jar'
mod='assets/mc_hp/'
def read(p):return json.loads(p.read_text('utf8'))
def glb(path,clips):
 raw=path.read_bytes()
 magic,v,size,length,tag=struct.unpack_from('<4sIII4s',raw)
 assert (magic,v,size,tag)==(b'glTF',2,len(raw),b'JSON')
 data=json.loads(raw[20:20+length])
 binary,tag=struct.unpack_from('<I4s',raw,20+length)
 assert tag==b'BIN\x00' and len(raw)==28+length+binary
 assert [a['name'] for a in data['animations']]==clips
 assert data['buffers'][0]['byteLength']<=binary
 for view in data['bufferViews']:
  assert view['byteOffset']%4==0 and view['byteOffset']+view['byteLength']<=binary
 for anim in data['animations']:
  for sampler in anim['samplers']:
   assert data['accessors'][sampler['input']]['count']==data['accessors'][sampler['output']]['count']
 return len(data['nodes'])

with zipfile.ZipFile(jar) as z:
 assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
 files=set(z.namelist())
 assert 'version="0.12.0"' in z.read('META-INF/mods.toml').decode()
 assert not any('coinpine' in p or p.endswith(('.html','.zip','.java','.py')) for p in files)
 names={f.stem for f in (here/'src').glob('*.java')}
 assert names=={p[3:].split('$')[0].split('.')[0] for p in files if p.startswith('hp/') and p.endswith('.class')}
 for key,category,actions in [('ashwinder','hostile',['idle','walk','strike']),('horklump','creatures',['idle','withdraw'])]:
  folder=out/'entities'/category/key
  bb=read(folder/(key+'.bbmodel'))
  assert [c['name'] for c in bb['animations']]==actions
  assert glb(folder/(key+'.glb'),actions)==len(bb['outliner'])==struct.unpack_from('>i',z.read(mod+'rig/'+key+'.bin'))[0]
  assert z.read(mod+'textures/model/'+key+'.png')==base64.b64decode(bb['textures'][0]['source'].split(',')[1])
  assert 'data/mc_hp/forge/biome_modifier/'+key+'.json' in files
 for key in ('devils_snare','tentacula','wild_gillyweed','wild_fluxweed'):
  assert all('data/mc_hp/'+folder+'/'+key+'.json' in files for folder in ('worldgen/placed_feature','worldgen/configured_feature','forge/biome_modifier'))
 snare=out/'blocks/herbology/devils_snare'
 paths=json.loads(z.read(mod+'snare.json'))
 assert paths==read(snare/'paths.json') and len(paths)==len(read(snare/'devils_snare.bbmodel')['outliner'])==16
 assert all(len(path)==23 for path in paths)
 for p in (out/'blocks').glob('*/*/forge/**/*.json'):
  if p.relative_to(out/'blocks').parts[0] in ('brewing','herbology'):
   assert json.loads(z.read(mod+p.as_posix().split('/forge/',1)[1]))==read(p),p
 assert json.loads(z.read('data/mc_hp/recipes/stirring_spoon.json'))['result']['item']=='mc_hp:stirring_spoon'
 for k in ('heal_lock','mana_lock'):
  assert z.read(mod+'textures/mob_effect/'+k+'.png')==(out/'ui/status'/k/'icon.png').read_bytes()
 for k in ('ingredients','potions','tools'):
  for p in (out/'items'/k).glob('*/model.json'):
   assert read(p)==json.loads(z.read(mod+'models/item/'+p.parent.name+'.json'))
   assert (p.parent/'icon.png').read_bytes()==z.read(mod+'textures/item/'+p.parent.name+'.png')
 print('Checked production JAR, models, clips, icons, recipes and worldgen.',hashlib.sha256(jar.read_bytes()).hexdigest())
