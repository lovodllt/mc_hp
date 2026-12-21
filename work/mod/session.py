"""One local Forge test client. No launch when a game is already open."""
import hashlib, os, time, uuid
from pathlib import Path
from test_modes import verify_selected

def clients():
 import psutil
 for process in psutil.process_iter(['name']):
  if (process.info.get('name') or '').lower() not in ('java','java.exe','javaw.exe'):continue
  try:args=process.cmdline()
  except (psutil.NoSuchProcess,psutil.AccessDenied):continue
  if '--gameDir' in args:
   i=args.index('--gameDir')+1
   if i<len(args):yield process.pid,Path(args[i]).resolve()

def route(game,opened):
 if not opened:return 'launch'
 if len(opened)==1 and opened[0][1]==game.resolve():return 'reuse'
 raise SystemExit('Minecraft is already open outside this test session. No additional client launched.')

def fingerprint(base,jar):
 digest=hashlib.sha256(jar.read_bytes())
 for folder in ('src','probe'):
  for src in sorted((base/folder).glob('*.java')):
   digest.update(src.name.encode());digest.update(src.read_bytes())
 return digest.hexdigest()

def send(path,data):
 tmp=path.with_suffix('.next')
 tmp.write_text(data,'utf8');os.replace(tmp,path)

def selected(names,base,game,log,jar,run):
 from paths import cache
 if game!=cache/'play':raise SystemExit('Use the shared play directory for scoped tests. Unset HP_RECHECK.')
 action=route(game,list(clients()))
 flag=game/'focus.flag';ticket=game/'focus.request';stamp=game/'focus.build'
 request=uuid.uuid4().hex
 if action=='reuse':
  if not flag.exists() or not ticket.exists() or not stamp.exists():
   raise SystemExit('The current window does not support live tests. No additional client launched.')
  if stamp.read_text('utf8')!=fingerprint(base,jar):
   raise SystemExit('Code or JAR changed. Restart the same Forge session to load it. No additional client launched.')
  report=log.read_text('utf8',errors='ignore').split('HP_REQUEST '+ticket.read_text('utf8'))
  if len(report)!=2 or 'HP_READY_FOR_PLAY' not in report[-1]:
   raise SystemExit('Previous request still running. No additional client launched.')
 else:
  if game.exists() and not (game/'check.flag').exists():raise SystemExit('Unrecognized test directory')
  game.mkdir(exist_ok=True)
  (game/'check.flag').touch();(game/'keep.flag').touch()
  run('instance','jar','probe')
  send(stamp,fingerprint(base,jar))
 send(flag,' '.join(names))
 send(ticket,request)
 print(action,'Forge',*names,flush=True)
 if action=='launch':run('launch')
 deadline=time.monotonic()+120+25*len(names)
 while time.monotonic()<deadline:
  if log.exists():
   _,sep,report=log.read_text('utf8',errors='ignore').partition('HP_REQUEST '+request)
   if sep and 'HP_READY_FOR_PLAY' in report:
    verify_selected(names,report);print('Passed',*names);return
   if sep and 'Encountered an unexpected exception' in report:break
  time.sleep(.5)
 raise SystemExit('No completed response. Check the test window and log. No retry client was started.')
