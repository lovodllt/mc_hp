from pathlib import Path
s=Path('work/avada.html').read_text(encoding='utf-8-sig')
a=s[:s.index('box(0,1.94')].replace('antialias:true','antialias:true,alpha:true').replace('1800','3200').replace('01　','02　').replace('循环 开','循环 关').replace('点击画面瞄准施放','点击施放并启用音效').replace('0xbcd2ff,0x726588,.89','0x94b0e3,0x524362,.55')
a+=s[s.index('r.render(scene,cam)'):s.index('function wand')]
a+=Path('work/curse.js').read_text(encoding='utf-8-sig')
Path('work/curse.html').write_text(a+'</script>',encoding='utf8')
b=Path('work/spell.cjs').read_text(encoding='utf-8-sig').replace('Avada.html','Avada_II.html').replace('avada.html','curse.html').replace('i<45','i<80').replace('work/a','work/v2_').replace("await t.click('#repeat');","")
Path('work/curse.cjs').write_text(b)
