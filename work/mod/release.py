"""Install the tested jar and seed a new demo save once. Existing worlds stay untouched."""
from paths import *
from build import instance,jarname
out=root/'outputs/mods/1.20.1'
game=instance()
binary=cache/jarname
report=play_log.read_text('utf8',errors='ignore')
if (play_dir/'keep.flag').exists():
 assert 'HP_READY_FOR_PLAY' in report
else:assert 'All dimensions are saved' in report
focus=play_dir/'focus.flag'
first=''
if focus.exists():
 ticket=play_dir/'focus.request'
 if ticket.exists():
  _,found,report=report.partition('HP_REQUEST '+ticket.read_text('utf8'))
  assert found and 'HP_READY_FOR_PLAY' in report,'No result from this request'
 from test_modes import verify_selected
 verify_selected(focus.read_text('utf8').split(),report)
else:
 for expected in ('HP_ITEMS 311 BLOCKS 110','HP_RECIPES 87','HP_CHECK DECOR true','HP_RIGS 167','HP_SPAWN 1 wand_hawthorn_phoenix_double','HP_SAMPLES 15','HP_DISARM true','HP_STUN true','HP_AVADA true','HP_STAG 1','HP_RIDE true','HP_DISMOUNT true'):
  assert expected in report,expected
 for check in ("SECOND_HAND","TWO_HAND_RECOVER","RANDOM_HAND","DROP","WINDOW","PATH","RECOVER_BOOK","VANILLA_GEAR","WALL","BODY","MISS_BODY","PROP_OPTION","DISARM_DAMAGE","RECOVER","EQUIPMENT","PROPS","GUARD","DENIED","STUN_DAMAGE","KEPT","RETURNED","CRUISE","BRAKE","WALK","AIM","DISARM","NO_REARM","TAKEOFF","DIVE","TOUCHDOWN","SNAP","DEPOSIT","SERVER_LOCK","CLIENT_LOCK","STAG_LIGHT","RIDER_0","RIDER_1","RIDER_2","LIMIT","CORES","MISFIRE","SHARED","SELECT","CAST","CREATIVE_ONLY","METEOR_DAY","METEOR_NIGHT","IMPACT","SAVED_STOPS","MINING","SMELTING","BLOCKED_EXIT","GREEN","FLOO","UNLINK","SIGNS","BENCH_135","COINS","TRADE","HARVEST","GRIND","BOATS","TREES","FIRE","LIGHT","FOLLOW","DARK"):
  assert "HP_CHECK "+check+" true" in report,check
 first=(cache/'showcase.log').read_text('utf8',errors='ignore')
 assert 'HP_BENCH 1 wand_willow_phoenix_double' in first
 for check in ('HEARTHS','PLACEMENT'):assert 'HP_CHECK '+check+' true' in first,check
for line in (first+report).splitlines():
 assert not ('mc_hp:' in line and ('WARN' in line or 'ERROR' in line)),line
 assert 'Encountered an unexpected exception' not in line,line
with zipfile.ZipFile(binary) as jar:
 assert not any('coinpine' in key for key in jar.namelist())
 assert 'assets/mc_hp/rig/niffler.bin' in jar.namelist()
 assert jar.testzip()==None and not any('HerbTest' in n or 'BrewTest' in n or 'CombatTest' in n or 'SpellTest' in n or 'MotionTest' in n or 'hp/Focus' in n or 'ImpactTest' in n or 'GearTest' in n or 'VisualTest' in n or 'CastingTest' in n or 'Probe' in n or 'Checks' in n or 'Showcase' in n or 'Expansion' in n for n in jar.namelist())
 if not focus.exists():
  assert len([n for n in jar.namelist() if n.endswith('.bin')])==168
  assert sum(n.endswith('.png') and '/gui/spells/' in n for n in jar.namelist())==7
  assert sum(n.endswith('.ogg') for n in jar.namelist())==15
  # NPC hands are runtime equipment pivots. Reintroducing baked props would duplicate them.
  import io,struct
  for key in ('watch','librarian','apothecary','dark_wizard'):
   with io.BytesIO(jar.read('assets/mc_hp/rig/'+key+'.bin')) as rig:
    def number():return struct.unpack('>i',rig.read(4))[0]
    count=number();sizes=[]
    for _ in range(count):
     rig.read(16);size=number();sizes.append(size);rig.seek(size*32,1)
    for _ in range(number()):
     rig.read(int.from_bytes(rig.read(2),'big'));frames=number()+1
     rig.seek(frames*count*9*4,1)
    roles=rig.read()
    assert len(roles)==count and roles.count(1)==roles.count(3)==1,key
    assert all(size==0 for role,size in zip(roles,sizes) if role in (1,3,4)),key
  for name in ['model/astral_stag_emissive','effect/apparition','gui/wheel','gui/meter','gui/folio','gui/atelier','gui/pointer']:
   assert 'assets/mc_hp/textures/'+name+'.png' in jar.namelist()
 with zipfile.ZipFile(play_dir/'mods'/jarname) as test:
  for file in jar.namelist():
   if not file.endswith('/'):assert jar.read(file)==test.read(file),file
 assert "fabric.mod.json" not in jar.namelist() and "META-INF/mods.toml" in jar.namelist()
shots=sorted((play_dir/'screenshots').glob('*.png'),key=lambda f:f.stat().st_mtime_ns)
if not focus.exists():assert len(shots)>=6
if '--verify' in sys.argv:
 print('Verified',binary,hashlib.sha256(binary.read_bytes()).hexdigest())
 sys.exit(0)
world=game/'saves/Workshop'
source=cache/'play/saves/Workshop'
if not world.exists() and not focus.exists():
 assert (source/'level.dat').is_file()
 shutil.copytree(source,world,ignore=shutil.ignore_patterns('session.lock','level.dat_old','stats','playerdata','advancements'))
out.mkdir(exist_ok=True,parents=True)
for dest in [out,game/'mods']:
 shutil.copy2(binary,dest/binary.name)
 assert (dest/binary.name).read_bytes()==binary.read_bytes()
for name,i in [('preview',1),('preview_ui',3),('preview_workshop',4),('preview_floo',5)]:
 if not focus.exists() and play_dir.name=='play' and not (out/(name+'.png')).exists():shutil.copy2(shots[i],out/(name+'.png'))
if not focus.exists():assert (world/'level.dat').stat().st_size>0
assert not (game/'mods/smoke-1.20.1.jar').exists()
print('Installed',world,binary.stat().st_size,hashlib.sha256(binary.read_bytes()).hexdigest())
