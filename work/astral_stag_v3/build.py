for script in ['stag','motion','atlas','glb','package']:
 file=__import__('pathlib').Path('work/astral_stag_v3')/(script+'.py')
 if file.exists(): exec(compile(file.read_text(encoding="utf-8-sig"),str(file),"exec"))


