"""Build the local, offline wand workshop from existing wood palettes."""
from pathlib import Path
from PIL import Image
import ast,json,base64,zipfile,sys
work=Path('work/wands');out=Path('outputs/items/wands/modular')
out.mkdir(exist_ok=True,parents=True)
def read(p):return p.read_text('utf-8-sig')
def encode(b):return base64.b64encode(b).decode()
def module(b):return 'data:text/javascript;base64,'+encode(b)
source=ast.parse(read(Path('work/build.py')))
loop=next(n for n in source.body if isinstance(n,ast.For) and isinstance(n.target,ast.Tuple) and n.target.elts[0].id=='name')
a,b,c=loop.iter.args
base=zip(ast.literal_eval(a),ast.literal_eval(b.func.value).split(),ast.literal_eval(c),'橡木 云杉木 白桦木 丛林木 金合欢木 深色橡木 红树木 樱花木 竹材 绯红木 诡异木 苍白橡木'.split())
woods={}
for name,col,angle,title in base:
 assert (out.parent/'basic'/(name+'.bbmodel')).is_file()
 woods[name]=dict(label=title,color='#'+col,bend=angle,source='basic/'+name)
for name,title,bend in [('willow','柳木',-7),('holly','冬青木',1.5),('hawthorn','山楂木',5.5)]:
 p=Path('outputs/blocks/wood')/name/(name+'_planks.png')
 rgb=Image.open(p).convert('RGB').resize((1,1)).getpixel((0,0))
 woods[name]=dict(label=title,color='#'+bytes(rgb).hex(),bend=bend,source=p.relative_to('outputs').as_posix())
cores={
 'unicorn':dict(label='独角兽毛',light='#94e7ff',mode='breath',period=3,description='冷白微光，平稳呼吸'),
 'dragon':dict(label='火龙心弦',light='#ff6046',mode='pulse',period=2,description='赤红余烬，双重脉冲'),
 'phoenix':dict(label='凤凰羽毛',light='#ffbd53',mode='wave',period=2.5,description='金色光流，逐节向前')}
rings={'none':dict(label='无环',positions=[]),'single':dict(label='单环',positions=['collar']),'double':dict(label='双环',positions=['collar','pommel'])}
catalog=dict(schema='mc_hp.wand/1',woods=woods,cores=cores,rings=rings,default=dict(wood='hawthorn',core='phoenix',ring='double'),cast=dict(duration=1.5,windup=.75,release=.875),units_per_block=16)
(out/'catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n','utf8')
lib=Path('work/node_modules/three')
imports={'three':module((lib/'build/three.module.min.js').read_bytes()),'texture-utils':module((lib/'examples/jsm/utils/TextureUtils.js').read_bytes()),'exporter':module(read(lib/'examples/jsm/exporters/GLTFExporter.js').replace('./../utils/TextureUtils.js','texture-utils').encode())}
page=read(work/'index.html').replace('IMPORTMAP',json.dumps(dict(imports=imports))).replace('CATALOG_DATA',json.dumps(catalog,ensure_ascii=False)).replace('/*ASSEMBLY*/',read(work/'assembly.js')).replace('/*APPLICATION*/',read(work/'app.js'))
(out/'preview.html').write_text(page+'<!--'+read(lib/'LICENSE')+'-->','utf8')
if 'release' in sys.argv or 'share' in sys.argv:
 share=Path('outputs/collections/share/魔杖工坊-独立版.html')
 share.parent.mkdir(exist_ok=True,parents=True)
 share.write_bytes((out/'preview.html').read_bytes())
 print(share,share.stat().st_size)
if 'release' in sys.argv:
 archive=out/'wand_workshop.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(out.rglob('*')):
   if p.is_file() and p.suffix!='.zip':z.write(p,p.relative_to(out.parent))
 with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 print(archive,archive.stat().st_size)