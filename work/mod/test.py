"""Run selected gameplay scenes. Creating a full showcase requires explicit --full."""
import argparse
from test_modes import CHECKS, checks
parser=argparse.ArgumentParser(description=__doc__)
scope=parser.add_mutually_exclusive_group(required=True)
scope.add_argument('--only',nargs='+',metavar='CASE',help=', '.join(CHECKS)+', item:<id>')
scope.add_argument('--full',action='store_true')
parser.add_argument('--stay',action='store_true')
parser.add_argument('--plan',action='store_true',help='List selected checks without launching Minecraft')
args=parser.parse_args()
names=list(dict.fromkeys(args.only or []))
for name in names:
 try:print(name, *checks(name),flush=True)
 except ValueError as e:parser.error(str(e))
if args.plan:
 if args.full:print('full')
 raise SystemExit(0)
from paths import *
play=play_dir
def run(*opts):subprocess.run([sys.executable,'-B',str(base/'build.py'),*opts],cwd=root,check=True)
from session import selected, clients
if names:
 from build import jarname
 selected(names,base,play,play_log,cache/jarname,run)
 raise SystemExit(0)
if list(clients()):raise SystemExit('No full run while Minecraft is open.')
if play.exists():raise SystemExit(f'Test directory exists: {play}. Recycle the closed test copy first.')
play.mkdir()
(play/'showcase.flag').touch()
run('instance','probe','launch')
shutil.copy2(play_log,cache/'showcase.log')
assert 'SHOWCASE_READY' in (play_log).read_text('utf8')
shutil.copytree(play/'saves/Workshop',play/'saves/Retest',ignore=shutil.ignore_patterns('session.lock','level.dat_old','stats','playerdata','advancements'))
(play/'check.flag').touch()
if args.stay:(play/'keep.flag').touch()
run('launch')
