from pathlib import Path
import json
paths=json.loads(Path('work/folio/paths.json').read_text('utf8'))
def assetdir(key):return Path('outputs')/paths[key]
from math import *
import json,uuid,base64,random,io,zipfile,struct,hashlib,re
from PIL import Image
w=Path('work/folio');base=Path('outputs/collections/folio');lib=Path('work/thestral_v2')
def src(f):return (lib/(f+'.py')).read_text('utf-8-sig')
def run(f,g):exec(compile((w/(f+'.py')).read_text('utf-8-sig'),f,'exec'),g)
def mixcol(c,m):return ''.join('%02x'%min(255,round(v*m)) for v in bytes.fromhex(c))
# Read exactly the wand family definitions, keeping both palettes in step.
import ast
p=Path('work/build.py').read_text('utf-8-sig').split('for name,col,angle in zip(')[1].split('):')[0]
names,rest=p.split('],',1)
woods=dict(zip(ast.literal_eval(names+']'),rest.split("'")[1].split()))
assert len(woods)==12
setup=src('setup')[src('setup').index('def write'):]
clips=src('clips');clips=clips[:clips.index('for kind,duration')]+ 'for kind,duration in actions.items():\n'+clips[clips.index(' samples='):clips.index("print('max")]
glb=src('glb').replace("out/'thestral.glb'","out/(name+'.glb')").replace("mc_hp thestral","mc_hp folio").replace("thestral_hide","pigment")
save=src('save_bb')
for suffix in ['.png','_emissive.png','.bbmodel']:save=save.replace("out/'thestral"+suffix+"'","out/(name+'"+suffix+"')")
pack=src('packer').replace('3 if i in wingmap else 2','3 if o["name"] in ("grain","iris") else 2').replace('S=512','S=256')
def build(asset,wood=None):
 name='broom_'+wood if wood else asset
 out=assetdir(asset)
 if wood:out=out/wood
 out.mkdir(exist_ok=True,parents=True)
 g={**globals(),**locals()}
 exec(setup,g);run('core',g);run('village' if asset in ['apothecary','librarian','watch'] else asset,g)
 exec(clips,g);exec(pack,g);run('paint',g);exec(save,g);exec(glb,g)
 return dict(id=name,path=str(out.relative_to('outputs')).replace(chr(92),'/')+'/'+name,clips=g['actions'],bones=len(g['bones']),cubes=len(g['boxes']),texture=g['S'],nodes=g.get('anchors',{}))
if __name__=='__main__':
 import sys
 data=base/'models.json';manifest=json.loads(data.read_text('utf8')) if data.exists() else {}
 for asset in (sys.argv[1:] or ['mimic','broom','wraith','cauldron','hippogriff','apothecary','librarian','watch','butterbeer','fireworks']):
  if asset=='broom':manifest[asset]={k:build(asset,k) for k in woods}
  else:manifest[asset]=build(asset)
 data.write_text(json.dumps(manifest,indent=2),encoding='utf8')

