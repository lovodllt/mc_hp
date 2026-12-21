from pathlib import Path
exec(Path('work/folio/pack.py').read_text('utf-8-sig').split('manifest=json')[0])
base=Path('outputs/collections/moonlit')
base.mkdir(exist_ok=True,parents=True)
entries=[]
for key in ['mooncalf','puffskein','werewolf','dark_wizard']:
 out=next(Path('outputs/entities').glob('*/'+key))
 m=json.loads(read(out/'asset.json'))
 buttons=''.join(f'<button data-k="{k}">{z}</button>' for k,z in zip(m['animations'],m['labels']))
 extra="""
 if(mode==='dance'){Y=.91;h=Math.max(h,2.35/zoom)}
 if(mode==='leap'){Y=.525;h=Math.max(h,1.34/zoom)}
 if(mode==='lick'){Y=.38;h=Math.max(h,1.32/zoom,2.17/ar/zoom)}
 if(mode==='howl'||mode==='pounce'){Y=.84;h=Math.max(h,2.3/zoom)}
 if(mode==='cast'||mode==='guard'){h=Math.max(h,3.09/zoom,3.4/ar/zoom)}
 """
 page=read(w/'viewer.html').replace('TITLE',m['title']).replace('NAME',key.replace('_',' ').upper()).replace('CONFIG',json.dumps(m['camera'])).replace('VARIANTS','').replace('ACTIONS',buttons).replace('IMPORTMAP',mapping).replace('FILES',json.dumps({key:[enc((out/(key+'.glb')).read_bytes()),'']}))
 page=page.replace(" if(mode==='open')",extra+" if(mode==='open')").replace('clip(k);reset();clock','clip(k);zoom=1;clock')
 page=page.replace('yaw=mode===\'flight\'?-.51:yaw0',"yaw=mode==='lick'?-1.04:yaw0")
 page=page.replace('yaw=y??yaw;elev=e??elev',"yaw=y??(k==='lick'?-1.04:yaw0);elev=e??el0")
 (out/'preview.html').write_text(page+license,'utf8')
 entries.append([key,m['title'],page.replace(mapping,'IMPORT_MAP_HERE')])
bundle=dict(entries=entries,map=mapping,lib='')
html=read(w/'gallery.html').replace('生物、器具与决斗咒语','月痴兽、蒲绒绒、狼人和黑巫师').replace('TABLE',json.dumps(bundle,ensure_ascii=False).replace('<','\\u003c'))
(base/'preview.html').write_text(html+license,'utf8')