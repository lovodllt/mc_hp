"""Herbarium, cauldron tools, wild patches and creature loot."""
def herb_art():
 def paint(key,title,im,kind='ingredients'):
  lang['item.mc_hp.'+key]=title;icon(key,im)
  p=src/'items'/kind/key;p.mkdir(parents=True,exist_ok=True);im.save(p/'icon.png')
 def leaf(x,y,side,length,tone):
  d.polygon([(x,y),(x+side*(length-1),y-1),(x+side*length,y-4),(x+side,y-3)],fill='#'+tone[0])
  d.line((x,y-1,x+side*(length-1),y-3),fill='#'+tone[1])
 def blade(x,y,h,s,colors):
  for u in range(h):
   a=x+round(1.27*sin(u*.61+s))
   d.line((a-1,y-u,a+1,y-u),fill='#'+colors[0])
   d.point((a,y-u),fill='#'+colors[1+(u%4>1)])
 def draw(k,age=7):
  nonlocal d
  im=canvas();d=ImageDraw.Draw(im)
  if k=='wild_fluxweed':
   for x,h in [(5,11),(11,10),(8,14)]:
    h=round(h*(age+2)/9)
    d.line((x,15,x,15-h),fill='#4b7562')
    for n in range(2,h,3):
     leaf(x,16-n,(-1)**(x+n),min(4,n+1),['276252','a4cc77'])
    if age>4:
     y=15-h;d.line((x-1,y+2,x+1,y+2),fill='#568ca2',width=2)
     d.point((x-1,y+1,x,y,x,y+2),fill='#c8f5ed')
  if k=='wild_gillyweed':
   for i in range(5):blade(2+3*i,15,10+(i*7)%6,i,['12424b','338479','8ac192'])
   for x,y in [(6,12),(10,10),(3,7),(13,6)]:
    d.rectangle((x-1,y-1,x,y),fill='#bec565');d.point((x,y),fill='#f5e599')
  if k=='devils_snare':
   for i in range(4):
    points=[(x,round(11+i*.5+(2.6+i*.34)*sin(x*.5+i*1.5))) for x in range(16)]
    d.line(points,fill='#181427',width=4);d.line(points,fill=['#394042','#654057','#493247','#44604c'][i],width=2)
    for x,y in points[::4]:d.line((x,y-1,x-1,y-3),fill='#937590')
   d.line((1,11,3,5,6,2,8,3,8,5),fill='#37253c',width=2)
  if k=='tentacula':
   for x in [3,8,12]:blade(x,15,9,x,['223327','386444','7da354'])
   for x in [4,8,12]:leaf(x,14,-1 if x<8 else 1,4,['345c2b','a2ad48'])
   for x,y in [(3,7),(12,6),(7,2)]:
    d.ellipse((x-3,y-2,x+3,y+4),fill='#512437')
    d.line((x-2,y+1,x-1,y-1,x+2,y-1,x+3,y+1),fill='#d95247',width=2)
    d.line((x-2,y+2,x+2,y+2),fill='#210f28')
    d.point((x-2,y+2,x,y+3,x+2,y+2,x-1,y-1),fill='#ffe3af')
  return im
 d=None
 for k,title in {'wild_fluxweed':'野生流液草','wild_gillyweed':'两耳草','tentacula':'毒触手','devils_snare':'魔鬼网','fluxweed':'流液草'}.items():
  lang['block.mc_hp.'+k]=title;variants={}
  for i in (range(8) if k=='fluxweed' else [7]):
   key=k+'_'+str(i) if k=='fluxweed' else k
   im=draw(k if k!='fluxweed' else 'wild_fluxweed',i)
   png('block/'+key,im)
   p=src/'blocks/herbology'/k;p.mkdir(parents=True,exist_ok=True);im.save(p/(key+'.png'))
   j('models/block/'+key,dict(parent='minecraft:block/cross',textures=dict(cross=blk(key)),render_type='minecraft:cutout'))
   variants['age='+str(i) if k=='fluxweed' else '']=dict(model=blk(key))
  j('blockstates/'+k,dict(variants=variants))
 loot('fluxweed',dict(type='minecraft:block',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name=hp('fluxweed_seeds'))])]))
 paint('gillyweed','两耳草',draw('wild_gillyweed'))
 paint('fluxweed_sprig','流液草茎',draw('wild_fluxweed'))
 paint('snare_fibre','魔鬼网纤维',draw('devils_snare'))
 im=canvas();d=ImageDraw.Draw(im)
 for x,y in [(3,12),(7,8),(11,10),(12,5),(5,5)]:
  d.ellipse((x-2,y-1,x+1,y+2),fill='#26323a');d.line((x-1,y+1,x,y),fill='#91c7bd')
 paint('fluxweed_seeds','流液草种子',im)
 im=canvas();d=ImageDraw.Draw(im)
 for n in range(4,12,2):
  leaf(n,16-n,1,min(5,15-n),['21472c','91b747'])
  leaf(n,16-n,-1,min(n-1,4),['316137','688339'])
 d.line((1,15,13,3),fill='#b69c4d');d.point((8,5,10,3,6,7),fill='#dc6744')
 paint('tentacula_leaf','毒触手叶',im)
 im=canvas();d=ImageDraw.Draw(im)
 for x,y in [(6,7),(10,9)]:
  for i,c in enumerate(['#421b33','#a52f2f','#f04c27','#ffa640']):
   d.ellipse((x-4+i,y-6+i,x+4-i,y+5-i),fill=c)
  d.line((x-2,y,x-1,y-3,x,y-3),fill='#ffe984')
 paint('ashwinder_egg','火灰蛇卵',im)
 im=canvas();d=ImageDraw.Draw(im)
 for w,c in [(4,'#281c29'),(2,'#865336'),(1,'#e3a65f')]:d.line((2,14,11,5),width=w,fill=c)
 d.line((7,7,9,9),fill='#e8ce8d')
 for i,c in enumerate(['#1e2130','#a5bed1','#53607d']):d.ellipse((8+i,i,15-i,7-i),fill=c)
 d.line((10,3,11,2,13,2),fill='#e5f9ff')
 paint('stirring_spoon','搅拌勺',im,'tools')
 recipe('stirring_spoon','I/S',I='minecraft:iron_ingot',S='minecraft:stick')
herb_art()
def ecology():
 for k,chance,surface in [('wild_fluxweed',5,'WORLD_SURFACE_WG'),('wild_gillyweed',2,'OCEAN_FLOOR_WG'),('tentacula',12,'WORLD_SURFACE_WG'),('devils_snare',6,None)]:
  target='minecraft:water' if k=='wild_gillyweed' else ['minecraft:cave_air','minecraft:air'] if not surface else 'minecraft:air'
  data('mc_hp/worldgen/configured_feature/'+k,dict(type='minecraft:simple_block',config=dict(to_place=dict(type='minecraft:simple_state_provider',state=dict(Name=hp(k))))))
  steps=[dict(type='minecraft:rarity_filter',chance=chance)]
  if surface:steps.extend([dict(type='minecraft:in_square'),dict(type='minecraft:heightmap',heightmap=surface)])
  else:steps.append(dict(type='minecraft:count_on_every_layer',count=1))
  checks=[dict(type='minecraft:matching_blocks',blocks=target)]
  if not surface:checks.append(dict(type='minecraft:not',predicate=dict(type='minecraft:matching_blocks',offset=[0,3,0],blocks=['minecraft:air','minecraft:cave_air','minecraft:water'])))
  steps.extend([dict(type='minecraft:block_predicate_filter',predicate=dict(type='minecraft:all_of',predicates=checks)),dict(type='minecraft:biome')])
  data('mc_hp/worldgen/placed_feature/'+k,dict(feature=hp(k),placement=steps))
  data('mc_hp/forge/biome_modifier/'+k,dict(type='forge:add_features',biomes='#minecraft:is_overworld',features=hp(k),step='vegetal_decoration'))
 for k,weight,biomes in [('ashwinder',19,'#minecraft:is_overworld'),('horklump',4,['minecraft:forest','minecraft:dark_forest','minecraft:birch_forest','minecraft:flower_forest','minecraft:old_growth_birch_forest','minecraft:taiga'])]:
  data('mc_hp/forge/biome_modifier/'+k,dict(type='forge:add_spawns',biomes=biomes,spawners=[dict(type=hp(k),weight=weight,minCount=1,maxCount=1)]))
 data('mc_hp/loot_tables/entities/ashwinder',dict(type='minecraft:entity',pools=[dict(rolls=1,entries=[dict(type='minecraft:item',name=hp('ashwinder_egg'))])]))
ecology()

def lock_icon(key,title,blue):
 im=canvas(18,18);d=ImageDraw.Draw(im)
 dark='#151320'
 def polygon(points,color):
  d.polygon(points,fill=color,outline=dark)
 if blue:
  polygon([(8,1),(10,1),(10,3),(12,5),(12,6),(15,9),(15,13),(12,16),(6,16),(3,13),(3,9),(6,6),(6,5),(8,3)],'#28578e')
  d.polygon([(9,3),(13,10),(11,13),(5,12),(5,9)],fill='#529fdc')
  d.line((6,10,8,6),fill='#c3ffff',width=2);d.line((9,14,12,12),fill='#8385f4')
 else:
  polygon([(1,5),(3,3),(7,3),(9,5),(11,3),(15,3),(17,5),(17,9),(10,16),(8,16),(1,9)],'#98213f')
  d.polygon([(2,6),(4,4),(6,4),(9,7),(12,4),(14,4),(16,6),(16,8),(9,13),(2,8)],fill='#e44851')
  d.line((3,7,4,5,6,5),fill='#ffceac',width=2)
 for i in range(14):
  x,y=i+2,15-i
  d.rectangle((x-1,y-1,x+1,y+1),fill=dark)
 d.line((2,15,15,2),fill='#ffdb93')
 d.line((3,15,15,3),fill='#ac7b46')
 d.point((3,14,4,13,13,4,14,3),fill='#ffffdb')
 lang['effect.mc_hp.'+key]=title;png('mob_effect/'+key,im)
 path=src/'ui/status'/key;path.mkdir(exist_ok=True,parents=True);im.save(path/'icon.png')
lock_icon('heal_lock','禁疗',False)
lock_icon('mana_lock','禁回魔',True)

def snare_art():
 folder=src/'blocks/herbology/devils_snare'
 rng=random.Random(108)
 bed=canvas()
 d=ImageDraw.Draw(bed)
 for i in range(12):
  pts=[(u,round(i*1.45+1.85*sin(u*.58+i*1.91))) for u in range(16)]
  if i%2:pts=[(y,x) for x,y in pts]
  d.line(pts,fill='#191723',width=3);d.line(pts,fill=rng.choice(['#544257','#353747','#36453e','#614359']),width=1)
  d.point(pts[rng.randrange(16)],fill='#846280')
 bed.save(folder/'litter.png');png('block/snare_bed',bed)
 bedmodel=dict(textures=dict(base=blk('snare_bed'),particle=blk('snare_bed')),elements=[],render_type='minecraft:cutout')
 for x,z,X,Z,h in [(0,0,16,16,.8),(1,3,8,10,1.4),(7,5,14,14,1.6),(4,8,8,14,2)]:
  bedmodel['elements'].append({'from':[x,0,z],'to':[X,h,Z],'faces':{side:dict(texture='#base') for side in 'north south east west up down'.split()}})
 for k in ['devils_snare','snare_runner']:state(k,bedmodel)
 lang['block.mc_hp.snare_runner']='魔鬼网蔓枝'
 palette='32203c 493248 775371 272f34 284241 48635b 923b69 b57b88'.split()
 atlas=canvas(64,8)
 for i,c in enumerate(palette):
  for x in range(8):
   for y in range(8):atlas.putpixel((8*i+x,y),shade('#'+c,rng.choice([-12,-9,-4,0,0,8,14,21])))
 atlas.save(folder/'vine.png');png('block/snare_vine',atlas)
 paths=[]
 for i in range(8):
  # Radius, azimuth and height in pixels for resting, wrapping and light-avoidance poses.
  phi=i*pi/4;sgn=1 if i%2==0 else -1
  points=[]
  for section in range(23):
   f=section/22;arch=sin(pi*f)
   rest=[19-13*f+2.2*sin(f*6+i),phi+sgn*(.46*arch+1.12*f**3),1.8+1.8*arch+f**4*(3.8+2*sin(i))]
   hold=[(5.75+.45*cos(i))+(19-5.75-.45*cos(i))*(1-f)**5,phi+sgn*(3.7+.3*sin(i))*f**1.7,1.8+(.6+.4*abs(sin(i*1.7)))*18*f**1.45]
   loose=[19-6.5*arch+1.6*sin(f*5+i),phi+sgn*(.3*arch+.8*f),1.8+.65*arch+f**5*2]
   width=1.62*(1-.89*f**2)
   points.append([round(q,5) for q in rest+hold+loose+[width]])
  paths.append(points)
 # The submerged runners turn around each other under the eight living tendrils.
 for i in range(8):
  points=[]
  for section in range(23):
   f=section/22;phi=i*pi/4;sgn=1 if i%2 else -1
   r=19-16*f+2*sin(f*4*pi)
   phi+=sgn*(.46*sin(pi*f)+1.65*f)
   y=1.48+sin(f*pi*4+i)*.47
   points.append([round(v,5) for v in [r,phi,y]*3+[1.24-.77*f]])
  paths.append(points)
 dump(folder/'paths.json',paths);j('snare',paths)
snare_art()
