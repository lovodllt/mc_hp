"""Pixel art and state overlays for the iron cauldron, bottles and dittany."""
def brewing_art():
 def keep(path,im):
  file=src/path
  file.parent.mkdir(parents=True,exist_ok=True)
  im.save(file)
 def art(key,cn,im):
  lang['item.mc_hp.'+key]=cn
  icon(key,im)
  kind='potions' if key in ['wiggenweld','restorative','night_brew','ember_brew','unknown_brew'] else 'ingredients'
  keep('items/'+kind+'/'+key+'/icon.png',im)
 def tile(rows,palette):
  im=canvas()
  for y,row in enumerate(rows.split('/')):
   for x,i in enumerate(row):
    if i!='.':im.putpixel((x,y),ImageColor.getrgb('#'+palette[int(i,16)]))
  return im
 leaf='172e30 214843 356854 579552 8bc366 d2df86 f3faad a47742 e0b563 f4e4bf 9870aa d3b7ec'.split()
 art('dittany_leaf','白鲜叶',tile('...........00.../.........00450../........035540../.......0342430../....0..043240.../...050.032340.0./..0540032400050./..0442033013440./..032303014530../...0221013330.../....02173300..../.....07700....../...08770......../..09700........./..070.........../................',leaf))
 art('dittany_seeds','白鲜种子',tile('................/................/.........0....../....00..050...../...05400330...../....033240....../.....0030..00.../.....0870.0980../....09870.0870../....0870...00.../..00.00.00....../.0980..0870...../.0870..070....../..00....0......./................/................',leaf))
 glass='192130 39475a 65869c a7ccd3 ecffff 553433 976039 e9b765 ffe8a9'.split()
 for key,cn,tones in [('night_brew','夜视魔药','132551 2054ab 4988e1 6cdafa c3efff'),('ember_brew','御火魔药','692533 b32d1e ec5932 ff9632 ffe896'),('unknown_brew','不明魔药','3d214d 693564 884982 ba84cd e3beeb'),('wiggenweld','振奋魔药','134338 147057 1eab73 55e0a3 b6f8c0'),('restorative','曼德拉草复活药剂','5b2633 9f4230 d97727 ffbd42 fff091'),('horklump_juice','霍克拉普汁','482446 872f5d c94e76 ee89a1 ffd5cd')]:
  rows='......5555....../......7865....../.....033330...../.....042220...../......1310....../.....023210...../....03333210..../...0342112210.../..0343dcddc210../..043ccbbbac10../..034dbabbba10../..023babcba910../...02baaaa910.../....01299210..../.....022210...../......0000......'
  if key=='horklump_juice':rows='................/......5555....../......7875....../.....043220...../.....022220...../......1310....../.....043210...../.....042210...../.....03cdc0...../.....04bba0...../.....03bba0...../.....03baa0...../.....02aa90...../......0210....../.......00......./................'
  im=tile(rows,glass+tones.split())
  if key=='restorative':
   d=ImageDraw.Draw(im);d.line((9,6,13,8,13,11),fill='#cc8546');d.rectangle((12,10,14,12),fill='#7e462d');d.point((13,11),fill='#ffdd88')
  art(key,cn,im)
 lang['block.mc_hp.dittany']='白鲜'
 variants={}
 for age in range(8):
  im=canvas();d=ImageDraw.Draw(im)
  y=14-round(1.54*age)
  d.line((7,15,7,y),fill='#365944');d.line((8,15,8,y+1),fill='#82ad58')
  for h in range(14,y,-3):
   for side in (-1,1):
    x=7 if side==-1 else 8
    w=min(5,2+age//2)
    d.polygon([(x,h),(x+side*(w-2),h),(x+side*w,h-3),(x+side*2,h-2)],fill='#36644b')
    d.line((x+side,h-1,x+side*w,h-3),fill='#9bbd68')
  if age<2:d.line((5,13,7,15,10,12),fill='#99bf6b',width=2)
  if age>=5:
   for x,h in [(7,y),(4,y+3),(11,y+2)][:age-4]:
    d.rectangle((x-1,h-1,x+1,h+1),fill='#a275a7')
    d.line((x-1,h-1,x+1,h-1),fill='#fff1f7' if age==7 else '#dab6e7')
    d.point((x,h),fill='#ffe1a0')
  k='dittany_'+str(age);png('block/'+k,im);keep('blocks/brewing/dittany/'+k+'.png',im)
  j('models/block/'+k,dict(parent='minecraft:block/crop',textures=dict(crop=blk(k))))
  variants['age='+str(age)]=dict(model=blk(k))
 j('blockstates/dittany',dict(variants=variants))
 data('mc_hp/loot_tables/blocks/dittany',dict(type='minecraft:block',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name=hp('dittany_seeds'))])]))
 for tone,col in dict(water='#286592',hot='#4c96bc',leaf='#588275',herbal='#397954',root='#995136',green='#29ae78',amber='#ed922c',dusk='#476493',night='#5eabfc',ember='#f45b31',spoiled='#79467c').items():
  key='brew_'+tone
  im=canvas();rng=random.Random(tone)
  for x in range(16):
   for y in range(16):
    v=round(10*sin(x*.78+y*1.58))+rng.randrange(-9,9)
    if (x-8)**2+(y-8)**2>20:v-=26
    if (x,y) in [(5,5),(5,6),(6,5),(7,4),(10,9),(11,8)]:v+=69
    im.putpixel((x,y),shade(col,v))
  png('block/'+key,im);keep('blocks/brewing/cauldron/liquid/'+tone+'.png',im)
  tiles=[]
  for z,wid in enumerate([2,3,4,5,5,5,5,4,3,2]):
   x=8-wid;z+=3
   tiles.append({'from':[x,12,z],'to':[16-x,13.55,z+1],'faces':{'up':dict(texture='#surface',uv=[x,z,16-x,z+1])}})
  j('models/block/'+key,dict(textures=dict(surface=blk(key),particle=blk(key)),elements=tiles))
brewing_art()