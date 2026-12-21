lib=Path('work/node_modules/three')
def module(x):return 'data:text/javascript;base64,'+base64.b64encode(x).decode()
loader=(lib/'examples/jsm/loaders/GLTFLoader.js').read_text(encoding='utf8').replace('../utils/BufferGeometryUtils.js','geometry')
imports={'three':module((lib/'build/three.module.min.js').read_bytes()),'geometry':module((lib/'examples/jsm/utils/BufferGeometryUtils.js').read_bytes()),'loader':module(loader.encode())}
page=(w/'viewer.html').read_text(encoding='utf-8-sig').replace('SPIRITCODE',(w/'spirit.js').read_text(encoding='utf-8-sig')+'\n'+(w/'veils.js').read_text(encoding='utf-8-sig')).replace('IMPORTMAP',json.dumps(dict(imports=imports))).replace('GLBDATA',base64.b64encode(blob).decode())
(out/'preview.html').write_text(page+'<!--'+(lib/'LICENSE').read_text()+'-->',encoding='utf8')




