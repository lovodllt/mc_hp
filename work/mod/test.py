"""Generate a fresh showcase and verify gameplay in an isolated second copy."""
from paths import *
play=cache/'play'
if play.exists():raise SystemExit('Move the previous work/mod/cache/play directory to the Recycle Bin first.')
play.mkdir()
(play/'showcase.flag').touch()
def run(*opts):subprocess.run([sys.executable,'-B',str(base/'build.py'),*opts],cwd=root,check=True)
run('instance','probe','launch')
shutil.copy2(cache/'console.log',cache/'showcase.log')
assert 'SHOWCASE_READY' in (cache/'console.log').read_text('utf8')
shutil.copytree(play/'saves/Workshop',play/'saves/Retest',ignore=shutil.ignore_patterns('session.lock','level.dat_old','stats','playerdata','advancements'))
(play/'check.flag').touch()
run('launch')
