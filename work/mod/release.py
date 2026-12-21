"""Install the tested jar and seed a new demo save once. Existing worlds stay untouched."""
from paths import *
from build import instance,jarname
out=root/'outputs/mods/1.20.1'
game=instance()
binary=cache/jarname
report=(cache/'console.log').read_text('utf8',errors='ignore')
for expected in ('HP_ITEMS 294 BLOCKS 103','HP_RECIPES 86','HP_CHECK DECOR true','HP_RIGS 166','HP_SPAWN 1 wand_hawthorn_phoenix_double','HP_SAMPLES 16','HP_DISARM true','HP_STUN true','HP_AVADA true','HP_STAG 1','HP_RIDE true','HP_DISMOUNT true','All dimensions are saved'):
 assert expected in report,expected
for check in ("SAVED_STOPS","MINING","SMELTING","BLOCKED_EXIT","GREEN","FLOO","UNLINK","SIGNS","BENCH_135","COINS","TRADE","HARVEST","GRIND","BOATS","TREES","FIRE","LIGHT","FOLLOW","DARK"):
 assert "HP_CHECK "+check+" true" in report,check
first=(cache/'showcase.log').read_text('utf8',errors='ignore')
assert 'HP_BENCH 1 wand_willow_phoenix_double' in first
for check in ('HEARTHS','PLACEMENT'):assert 'HP_CHECK '+check+' true' in first,check
for line in (first+report).splitlines():
 assert not ('mc_hp:' in line and ('WARN' in line or 'ERROR' in line)),line
 assert 'Encountered an unexpected exception' not in line,line
with zipfile.ZipFile(binary) as jar:
 assert jar.testzip()==None and not any('Probe' in n or 'Checks' in n or 'Showcase' in n or 'Expansion' in n for n in jar.namelist())
 assert len([n for n in jar.namelist() if n.endswith('.bin')])==167
 with zipfile.ZipFile(cache/'play/mods'/jarname) as test:
  for file in jar.namelist():
   if not file.endswith('/'):assert jar.read(file)==test.read(file),file
 assert "fabric.mod.json" not in jar.namelist() and "META-INF/mods.toml" in jar.namelist()
shots=sorted((cache/'play/screenshots').glob('*.png'),key=lambda f:f.stat().st_mtime_ns)
assert len(shots)>=6
if '--verify' in sys.argv:
 print('Verified',binary,hashlib.sha256(binary.read_bytes()).hexdigest())
 sys.exit(0)
world=game/'saves/Workshop'
source=cache/'play/saves/Workshop'
if not world.exists():
 assert (source/'level.dat').is_file()
 shutil.copytree(source,world,ignore=shutil.ignore_patterns('session.lock','level.dat_old','stats','playerdata','advancements'))
out.mkdir(exist_ok=True,parents=True)
for dest in [out,game/'mods']:
 shutil.copy2(binary,dest/binary.name)
 assert (dest/binary.name).read_bytes()==binary.read_bytes()
for name,i in [('preview',1),('preview_ui',3),('preview_workshop',4),('preview_floo',5)]:
 if not (out/(name+'.png')).exists():shutil.copy2(shots[i],out/(name+'.png'))
assert (world/'level.dat').stat().st_size>0
assert not (game/'mods/smoke-1.20.1.jar').exists()
print('Installed',world,binary.stat().st_size,hashlib.sha256(binary.read_bytes()).hexdigest())
