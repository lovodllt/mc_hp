def png(img):
 bb=io.BytesIO();img.save(bb,'PNG');return bb.getvalue()
def data(b):return 'data:image/png;base64,'+base64.b64encode(b).decode()
atlas.save(out/'thestral.png');emission.save(out/'thestral_emissive.png')
m=dict(meta=dict(format_version='4.10',model_format='free',box_uv=False),name=name,resolution=dict(width=S,height=S),elements=[o for key,o,*_ in boxes],outliner=order,textures=[dict(name=name+'.png',id='0',uuid=uid('atlas'),source=data(png(atlas)),internal=True,width=S,height=S,uv_width=S,uv_height=S)],animations=animations)
(out/'thestral.bbmodel').write_text(json.dumps(m,separators=(',',':')),encoding='utf8')
print('bones',len(bones),'cubes',len(boxes),'texture',S,Y+H)



