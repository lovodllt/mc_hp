from pathlib import Path
exec(Path('work/folio/build.py').read_text('utf-8-sig').split('def build(asset')[0])
import sys,itertools,numpy as np
W=Path('work/moonlit')
exec(glb[glb.index('def quat'):glb.index('for image')])
def grounded(g):
 # Bake ground contact using actual corners after rotating and scaling the rig.
 piv={key:np.array(b['origin']) for key,(b,p) in g['bones'].items()}
 corners={key:[] for key in piv}
 for key,c,_,_,_ in g['boxes']:
  xyz=np.array(list(itertools.product(*zip(c['from'],c['to']))))
  o=np.array(c['origin']);corners[key].extend((xyz-o)@mat(c['rotation']).T+o-piv[key])
 corners={k:np.array(a) for k,a in corners.items() if a}
 fn=g['pose']
 def pose(kind,t):
  t=t%1
  v=fn(kind,t);T={};low=100
  for key,(b,parent) in g['bones'].items():
   r,p=T[parent] if parent else (np.eye(3),np.zeros(3))
   pos=p+r@(piv[key]-piv.get(parent,0)+v.get((key,'position'),0))
   rot=r@mat(v.get((key,'rotation'),[0]*3))*v.get((key,'scale'),1)
   T[key]=(rot,pos)
   if key in corners:low=min(low,(corners[key]@rot[1]).min()+pos[1])
  d=v.setdefault(('root','position'),[0,0,0])
  d[1]=round(d[1]-low+g.get('lift',lambda k,t:0)(kind,t),5)
  return v
 return pose
def produce(asset):
 name=asset;mini=asset.startswith('pygmy_puff_');category='creatures' if mini or name in ['mooncalf','puffskein'] else 'hostile'
 out=Path('outputs/entities')/category/('pygmy_puff/'+asset.split('_')[-1] if mini else name);out.mkdir(exist_ok=True,parents=True)
 g={**globals(),**locals()}
 exec(setup,g);run('core',g)
 f=W/('pygmy_puff.py' if mini else name+'.py');exec(compile(f.read_text('utf8'),str(f),'exec'),g)
 g['pose']=grounded(g)
 exec(clips,g);exec(pack,g);run('paint',g);exec(save,g)
 # Start independent glTF viewers with retractable details at their idle scale.
 export=glb.replace("if children:node", "if key in ('tongue','tip'):node['scale']=clips['idle'][1][0][key,'scale']\n if children:node")
 exec(export,g)
 verify=src('verify').split('manifest=dict')[0].replace('mounts/thestral',out.relative_to('outputs/entities').as_posix()).replace('thestral',name).replace('(512,512)',str((g['S'],)*2))
 verify=verify.replace('get((idx,"scale"),[1,1,1])','get((idx,"scale"),node.get("scale",[1,1,1]))')
 check={};exec(verify,check)
 meta=dict(id=name,title=g['title'],category=category,source=name+'.bbmodel',exchange=name+'.glb',base_color=name+'.png',emissive=name+'_emissive.png',texture=g['S'],bones=len(g['bones']),cubes=len(g['boxes']),axes={'up':'+Y','front':'+Z'},units={'blockbench_per_block':16,'glb_per_block':1},bind_pose_dimensions_xyz_blocks=check['dims'].round(4).tolist(),animation_fps=24,animations=check['clips'],labels=g['labels'].split(),camera=g['camera'])
 assert len(meta['animations'])==len(meta['labels'])==4
 g['write']('asset.json',meta)
 info=['# '+g['title'],'',g['notes'],'','## 动作','']
 for (k,d),label in zip(g['actions'].items(),meta['labels']):info.append(f'- {label} · {k} · {d} 秒')
 info+=['','## 交付','',f'用 Blockbench 打开 {name}.bbmodel 编辑。{name}.glb 内嵌基础色、自发光贴图和四段循环骨骼动画。16 个模型单位为一格，正面朝 +Z。移动类动画原地循环，由接入端负责水平位移。preview.html 为本地离线预览。当前版本仅含美术资产。','']
 if mini:info[-2]=info[-2].replace('preview.html','../preview.html')
 (out/'README.md').write_text('\n'.join(info),'utf8')
 print(asset,meta['cubes'],meta['bones'],meta['bind_pose_dimensions_xyz_blocks'])
for key in sys.argv[1:] or ['mooncalf','puffskein','werewolf','dark_wizard','pygmy_puff_pink','pygmy_puff_purple']:produce(key)