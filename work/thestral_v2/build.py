for script in ['setup','horse','limbs','tack','wings','ik','motion','clips','packer','atlas','save_bb','glb','package']:
 file=__import__('pathlib').Path('work/thestral_v2')/(script+'.py')
 exec(compile(file.read_text(encoding="utf-8-sig"),str(file),"exec"))



