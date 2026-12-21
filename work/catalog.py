from pathlib import Path
from html import escape
from urllib.parse import quote
import json,zipfile,re
out=Path('outputs')
doc=out/'collections/资产目录.html'
paths=json.loads(Path('work/folio/paths.json').read_text('utf8'))
def link(path,title):
 dest=out/path
 assert dest.exists(),path
 return '<a href="../'+quote(path)+'">'+escape(title)+'</a>'
def row(label,base,preview='preview.html'):
 return '<li><span>'+escape(label)+'</span><span>'+ (link(base+'/'+preview,'预览') if preview else '')+link(base+'/','文件夹')+'</span></li>'
def asset(label,key):return row(label,paths[key])
def section(title,*rows):return '<section><h2>'+title+'</h2><ul>'+''.join(rows)+'</ul></section>'
body=section('实体 · 生物与坐骑',row('yueyue怪','entities/creatures/yueyue'),row('嗅嗅','entities/creatures/niffler','Niffler.html'),row('拾金松狸','entities/creatures/coinpine',None),asset('妖怪书','mimic'),asset('摄魂怪','wraith'),asset('鹰头马身有翼兽','hippogriff'),row('夜骐','entities/mounts/thestral'))
body+=section('实体 · 月夜',row('月痴兽','entities/creatures/mooncalf'),row('蒲绒绒','entities/creatures/puffskein'),row('侏儒蒲 · 粉色和紫色','entities/creatures/pygmy_puff'),row('狼人','entities/hostile/werewolf'),row('黑巫师','entities/hostile/dark_wizard'))
body+=section('实体 · 村庄巫师',asset('药剂师','apothecary'),asset('图书管理员','librarian'),asset('巡夜巫师','watch'))
body+=section('物品',row('魔杖工坊 · 135 种组合','items/wands/modular'),row('基础魔杖 · 12 种材质','items/wands/basic',None),asset('飞天扫帚','broom'),asset('黄油啤酒','butterbeer'),asset('烟花盒','fireworks'))
woods=[('柳树','willow'),('冬青','holly'),('山楂树','hawthorn')]
body+=section('群系 · 植被 · 树木',*(row(label+' · 3 种树形','biomes/vegetation/trees/'+k,None) for label,k in woods))
body+=section('方块 · 木材与酿造',*(row(label+' · 材质','blocks/wood/'+k,None) for label,k in woods),asset('魔药坩埚','cauldron'))
body+=section('法术',row('守护神 · 星鹿','spells/patronus/astral_stag'),row('阿瓦达索命','spells/combat/avada','Avada_V.html'),asset('除你武器','disarm'),asset('昏昏倒地','stun'))
body+=section('建筑','<li>待建筑方块备齐后再制作</li>')
body+=section('图鉴与预览',row('月夜 · 四种实体','collections/moonlit'),row('杖木图鉴','collections/trees','杖木图鉴.html'),row('魔杖与拾金松狸','collections/workshop'),row('夜骐与守护神','collections/share','夜骐与守护神-互动合集.html'),row('魔法图鉴 · 12 项','collections/folio','魔法图鉴.html'))
body+=section('打包文件',*[('<li>'+link(p.relative_to(out).as_posix(),p.name)+'</li>') for p in sorted(out.rglob('*.zip'))])
doc.write_text("""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>魔法整合包 · 资产目录</title>
<style>
body{background:#102327;color:#edead7;font:15px 'Microsoft Yahei',sans-serif;max-width:1360px;margin:auto;padding:4vh 4vw}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:20px 42px}h1,h2{font-family:SimSun,serif;letter-spacing:.08em}h2{color:#e9ca91;font-size:22px}ul{padding:0}li,header{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}li{padding:9px 0;border-bottom:1px solid #a2ceca33}a{color:#a9dcd5;text-decoration:none}a:hover{color:#ffd68e;text-decoration:underline}a+a{margin-left:18px}header{border-bottom:1px solid #e4c48966;padding-bottom:12px}header a{color:#f3d4a4}
</style><header><h1>✦　魔法整合包　/　资产目录</h1>"""+link('collections/trees/杖木图鉴.html','打开杖木图鉴　↗')+'</header><main>'+body+'</main></html>','utf8')
for p in out.rglob('*.zip'):
 with zipfile.ZipFile(p) as z:assert z.testzip() is None
print('Verified all local index targets and ZIP files')
