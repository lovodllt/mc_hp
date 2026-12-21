import os,json,zipfile,sys,subprocess,shutil,hashlib
from pathlib import Path
base=Path(__file__).resolve().parent
root=base.parents[1]
cache=base/'cache'
play_dir=cache/('recheck' if os.getenv('HP_RECHECK')=='1' else 'play')
play_log=cache/('recheck.log' if play_dir.name=='recheck' else 'console.log')
cache.mkdir(exist_ok=True)
mc=Path(os.getenv('MC_HOME',r'E:\Game\Minecraft\.minecraft'))
name='MC Harry Potter Forge 1.20.1'
version=mc/'versions'/name
forge='1.20.1-47.4.20'
template=mc/'versions'/os.getenv('MC_FORGE_TEMPLATE','剑与王国')
client=template/(template.name+'.jar')
info=json.loads((template/(template.name+'.json')).read_text('utf-8-sig'))
assert info['clientVersion']=='1.20.1' and '47.4.20' in info['arguments']['game'] and info['mainClass']=='cpw.mods.bootstraplauncher.BootstrapLauncher'
assert hashlib.sha1(client.read_bytes()).hexdigest()=='0c3ec587af28e5a785c0b4a7b8a30f9a8f78f838'
info['id']=name
java=next((mc/'cache/java/java-runtime-gamma').rglob('java.exe'))
lib=mc/'libraries'
libraries=[]
for ent in info['libraries']:
 n=ent['name'].split(':')
 if 'natives-' in ent['name'] and not ent['name'].endswith(':natives-windows'):continue
 sub=ent.get('downloads',{}).get('artifact',{}).get('path') or (n[0].replace('.','/')+'/'+n[1]+'/'+n[2]+'/'+'-'.join(n[1:])+'.jar')
 f=lib/sub
 if f.exists():libraries.append(f)
 elif 'rules' not in ent:raise FileNotFoundError(f)
def fg(artifact,ext=''):
 return lib/f'net/minecraftforge/{artifact}/{forge}/{artifact}-{forge}{ext}.jar'
mcp='1.20.1-20230612.114412'
fg_base=[fg('forge','-client'),lib/f'net/minecraft/client/{mcp}/client-{mcp}-srg.jar',fg('forge','-universal'),fg('fmlcore'),fg('javafmllanguage')]
def execp(*args):
 proc=subprocess.run([str(v) for v in args],cwd=cache)
 if proc.returncode:sys.exit(proc.returncode)
def remap(a,b,reverse=False,libs=[]):
 execp('java','-Xmx3G','-XX:ActiveProcessorCount=6','-jar','tiny.jar',a,b,'forge.tiny',*(['named','srg'] if reverse else ['srg','named']),*libs,'--ignoreConflicts')
