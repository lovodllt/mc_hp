from paths import *
def dump(p,o):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=1),'utf8')
def instance():
 if not version.exists():
  version.mkdir()
  (version/'PCL').mkdir()
  (version/'PCL/Setup.ini').write_text('VersionArgumentIndieV2:True\nVersionForge:47.4.20\nVersionVanillaName:1.20.1\n','utf8')
  (version/'options.txt').write_text('lang:zh_cn\nrenderDistance:10\nsimulationDistance:6\n','utf8')
  (version/'mods').mkdir()
  shutil.copy2(client,version/(name+'.jar'))
  dump(version/(name+'.json'),info)

 assert json.loads((version/(name+'.json')).read_text())['mainClass']==info['mainClass']

 return version
jarname="mc_hp-1.20.1-forge.jar"
def compileJar(probe=False):
 tmp=cache/'mc_hp';tmp.mkdir(exist_ok=True)
 classes=cache/('test-classes' if probe else 'classes');classes.mkdir(exist_ok=True)
 code=list((base/'src').glob('*.java'))
 if probe:code+=list((base/'probe').glob('*.java'))
 if not (cache/'forge-access').exists() or (base/'ForgeAccess.java').stat().st_mtime>(cache/'forge-access/net/minecraft/block/WoodType.class').stat().st_mtime:
  execp('java','-cp','tiny.jar',base/'ForgeAccess.java')
 cp=[cache/'forge-access',cache/'forge.jar',*libraries]
 execp('javac','-J-Duser.language=en','-encoding','UTF-8','--release','17','-proc:none','-cp',os.pathsep.join(map(str,cp)),'-d',classes,*code)
 dump(tmp/'pack.mcmeta',{'pack':{'pack_format':15,'description':'MC Harry Potter'}})
 (tmp/'META-INF').mkdir(exist_ok=True)
 shutil.copy2(base/'mods.toml',tmp/'META-INF/mods.toml')
 src=cache/'named.jar'
 with zipfile.ZipFile(src,'w',zipfile.ZIP_DEFLATED) as z:
  for d in [tmp,classes]:
   for p in d.rglob('*'):
    if p.is_file():z.write(p,p.relative_to(d))
 target=cache/('probe.jar' if probe else jarname)
 # TinyRemapper updates an existing ZIP in place, including entries absent from the new input.
 import uuid
 staged=cache/(target.stem+'-'+uuid.uuid4().hex+'.jar')
 remap(src,staged,True,[cache/'forge.jar'])
 with zipfile.ZipFile(staged) as z:
  assert z.testzip() is None
  with zipfile.ZipFile(src) as original:
   assert {n for n in z.namelist() if not n.endswith('/')}==set(original.namelist())
 os.replace(staged,target)
 with zipfile.ZipFile(target) as z:assert not z.testzip() and 'META-INF/mods.toml' in z.namelist()
def launch(probe=True):
 game=play_dir
 mods=game/'mods';mods.mkdir(exist_ok=True,parents=True)
 shutil.copy2(cache/'probe.jar',mods/jarname)
 (game/'options.txt').write_text('lang:zh_cn\nrenderDistance:4\nsimulationDistance:5\nmaxFps:60\nguiScale:3\nclouds:false\nskipMultiplayerWarning:true\nonboardAccessibility:false\npauseOnLostFocus:false\ntutorialStep:none\nsoundCategory_master:'+('0.22' if (game/'keep.flag').exists() else '0.0')+'\n','utf8')
 natives=cache/'native17';natives.mkdir(exist_ok=True)
 for f in libraries:
  if 'natives-windows' in f.name:
   with zipfile.ZipFile(f) as z:
    for n in z.namelist():
     if n.endswith('.dll'):(natives/Path(n).name).write_bytes(z.read(n))
 def fix(v):return v.replace('${library_directory}',str(lib)).replace('${classpath_separator}',os.pathsep).replace('${version_name}',name)
 jvm=info['arguments']['jvm'];extra=list(map(fix,jvm[jvm.index('${classpath}')+1:]))
 gameargs=info['arguments']['game']
 args=[java,'-Xmx3G','-XX:ActiveProcessorCount=6','-Dfile.encoding=UTF-8','-Djava.library.path='+str(natives),'-Dorg.lwjgl.librarypath='+str(natives),*extra,'-cp',os.pathsep.join(map(str,[*libraries,version/(name+'.jar')])),info['mainClass'],'--username','AssetTest','--version',name,'--gameDir',game,'--assetsDir',mc/'assets','--assetIndex','5','--accessToken','0','--uuid','00000000000000000000000000000001','--userType','legacy','--width','1200','--height','780',*gameargs[gameargs.index('--launchTarget'):]]
 with play_log.open('wb') as log:
  if (game/'keep.flag').exists():
   assert (game/'check.flag').exists()
   proc=subprocess.Popen(list(map(str,args)),cwd=game,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,
                         creationflags=subprocess.CREATE_NEW_PROCESS_GROUP|subprocess.DETACHED_PROCESS)
   print('Interactive game PID',proc.pid)
   return
  proc=subprocess.Popen(list(map(str,args)),cwd=game,stdout=log,stderr=subprocess.STDOUT)
  try:sys.exit(proc.wait(timeout=185))
  except subprocess.TimeoutExpired:proc.terminate();raise
if __name__=='__main__':
 for op in sys.argv[1:]:
  if op=='instance':instance()
  if op=='jar':compileJar()
  if op=='probe':compileJar(True)
  if op=='launch':launch()
