from pathlib import Path
import json
paths=json.loads(Path('work/folio/paths.json').read_text('utf8'))
def assetdir(key):return Path('outputs')/paths[key]
import json,base64,re
w=Path('work/folio');base=Path('outputs/collections/folio');lib=Path('work/node_modules/three')
def read(p):return p.read_text('utf-8-sig')
def enc(b):return base64.b64encode(b).decode()
def module(b):return 'data:text/javascript;base64,'+enc(b)
loader=read(lib/'examples/jsm/loaders/GLTFLoader.js').replace('../utils/BufferGeometryUtils.js','geometry')
imports=dict(three=module((lib/'build/three.module.min.js').read_bytes()),loader=module(loader.encode()),geometry=module((lib/'examples/jsm/utils/BufferGeometryUtils.js').read_bytes()))
mapping=json.dumps(dict(imports=imports));license='<!--'+read(lib/'LICENSE')+'-->'
manifest=json.loads(read(base/'models.json'))
titles={'mimic':('怪物书','GRIMOIRE','潜伏 蹦跳 扑咬',[-.73,.36,2.19,.65,2.73,1.48,'#94857d']),'broom':('飞天扫帚','SKYBROOM','悬浮 加速 转弯',[-1.17,.27,2.98,.69,4.31,2.0,'#9a8b7e']),'wraith':('摄魂怪','FROST WRAITH','游荡 追猎 汲取',[-.56,.11,5.78,2.25,3.85,1.75,'#9fadb1']),'cauldron':('魔药坩埚','CAULDRON','沸腾 微火',[-.49,.41,1.49,.42,1.65,.93,'#869094']),'hippogriff':('鹰头马身有翼兽','HIPPOGRIFF','待机 慢步 行礼 振翅',[-1.03,.18,4.13,1.41,4.99,3.31,'#96a7ab'])}
woods='橡木 云杉木 白桦木 丛林木 金合欢木 深色橡木 红树木 樱花木 竹材 绯红木 诡异木 苍白橡木'.split()
titles.update({
 'apothecary':('药剂师','APOTHECARY','待机 行走 招呼 查看药剂',[-.34,.089,3.28,1.21,1.95,1.14,'#988979']),
 'librarian':('图书管理员','LIBRARIAN','待机 行走 招呼 递书',[-.32,.084,2.86,1.04,1.95,1.14,'#ad9180']),
 'watch':('巡夜巫师','NIGHT WATCH','待机 行走 招呼 举灯',[-.32,.089,3.36,1.23,2.22,1.31,'#8085a5'])})
titles.update({'butterbeer':('黄油啤酒','BUTTERBEER','泡沫 举杯',[-.5,.21,1.48,.5,1.58,.92,'#997557']),'fireworks':('烟花盒','FIREWORKS','合盖 开盒 燃放',[-.48,.31,1.61,.45,1.82,1.28,'#796a86'])})
def models():
 for key,(title,en,labels,cfg) in titles.items():
  m=manifest[key];variants='';files={}
  if key=="cauldron":variants='<button class="on" id="liquid">药液</button>'
  if key=='broom':
   variants='<i id="sw"></i><select id="wood" aria-label="木材">'+''.join(f'<option value="{k}">{z}</option>' for k,z in zip(m,woods))+'</select>'
  else:m={key:m}
  for id,meta in m.items():files[id]=[enc((Path('outputs')/(meta['path']+'.glb')).read_bytes()),meta['nodes'].get('color','')]
  actions=''.join(f'<button data-k="{k}">{z}</button>' for k,z in zip(meta['clips'],labels.split()))
  html=read(w/'viewer.html').replace('TITLE',title).replace('NAME',en).replace('CONFIG',json.dumps(cfg)).replace('VARIANTS',variants).replace('ACTIONS',actions).replace('IMPORTMAP',mapping).replace('FILES',json.dumps(files))
  (assetdir(key)/'preview.html').write_text(html+license,'utf8')
if __name__=='__main__':models()




