"""Read the editable furnishings catalogue. Called by assets.py without packaging."""
decor_dir=root/'outputs/blocks/decor'
decor_list=json.loads((decor_dir/'index.json').read_text('utf8'))
common='#minecraft:planks'
ingots='minecraft:gold_nugget'
dishes={
 'quill_letters':['minecraft:feather','minecraft:ink_sac','minecraft:paper','minecraft:red_dye'],
 'spellbook_stand':['minecraft:lectern','minecraft:book','minecraft:red_dye'],
 'brass_telescope':['minecraft:spyglass','minecraft:stick','minecraft:stick','minecraft:stick',ingots],
 'divination_orb':['minecraft:amethyst_shard','minecraft:glass',ingots,common],
 'brass_scales':['brass_ring','minecraft:chain','minecraft:chain',common],
 'phial_case':['minecraft:glass_bottle']*3+[common,'minecraft:nether_wart'],
 'potted_mandrake':['minecraft:flower_pot','mandrake_root'],
 'herb_rail':[common,'minecraft:string','minecraft:allium','minecraft:poppy','minecraft:dandelion'],
 'winged_key':['minecraft:glass','minecraft:feather','minecraft:feather','minecraft:tripwire_hook',ingots],
 'floating_candles':['minecraft:candle']*3+['minecraft:glowstone_dust'],
 'tea_service':['minecraft:brick']*3+['minecraft:green_dye','minecraft:white_dye'],
 'wizard_chess':[common,'minecraft:quartz','minecraft:blackstone']
}
assert len(decor_list)==len(dishes)==len(set(d['id'] for d in decor_list))
rows=[]
for entry in decor_list:
 k=entry['id'];folder=decor_dir/entry['cat']/k
 model=json.loads((folder/(k+'.json')).read_text('utf8'))
 assert len(model['elements'])==entry['size'] and model['textures']['all']==blk('decor/'+k)
 atlasBytes=(folder/(k+'.png')).read_bytes()
 save('textures/block/decor/'+k+'.png',atlasBytes)
 j('models/block/decor/'+k,model)
 j('models/item/'+k,dict(parent=blk('decor/'+k),display=dict(gui=dict(rotation=[25,210,0],scale=[.75]*3))))
 j('blockstates/'+k,dict(variants={'facing='+d:dict(model=blk('decor/'+k),y=n*90) for n,d in enumerate(('south','west','north','east'))}))
 lang['block.mc_hp.'+k]=entry['title']
 rows.append('\t'.join([k,entry['attachment'].upper(),str(entry['height']),str(entry['light'])]))
 loot(k);recipe(k,dishes[k]);tag(k,'mineable/axe',['blocks'])
data('minecraft/tags/blocks/mineable/axe',dict(replace=False,values=sorted(set(tags['minecraft/tags/blocks/mineable/axe']))))
text('decor.tsv','\n'.join(rows))
