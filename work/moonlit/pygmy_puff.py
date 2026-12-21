# Two colour morphs share the puffskein articulation but have a smaller, rounder silhouette.
exec((W/'puffskein.py').read_text('utf8'))
pink=asset.endswith('_pink')
title='侏儒蒲 · '+('粉色' if pink else '紫色')
notes='《哈利·波特与混血王子》对角巷的韦斯莱魔法把戏坊及[官方生物介绍](https://www.harrypotter.com/features/cutest-creatures-of-wizarding-world)提到粉色和紫色的迷你蒲绒绒。当前美术版将侏儒蒲设为普通蒲绒绒约 55% 的线性尺寸。毛束、脸型和弹跳节奏均为项目设计。'
camera=[-.38,.175,.576,.203,.62,.47,'#876b88' if pink else '#74699b']
size_factor=.55
# Add a softer fringe in the gaps between the bigger clumps.
for i in range(22):
 theta=i*tau/22
 x,z=sin(theta)*5.58,cos(theta)*5.58
 if z>2.96 and abs(x)<3.79:continue
 for j in range(2):
  y=4.17+2.28*j+.25*sin(4*theta)
  box(body,'shag',(x,y,z),(1.26,1.87+.39*cos(theta*5),.98),[custard,'ffdf9a','f8d492'][(i+j)%3],(12-24*j,degrees(theta),(-1)**i*16))
for side,_ in both:
 box(crest,'shag',(side*.57,11.27,-.44),(1.28,2.03,1.32),cream,(-32,0,side*27))
 box(face,'down',(side*1.08,3.74,5.02),(1.84,1.16,.75),'ffe1a6',(0,0,side*12))
# Explicit shades keep the small glints and the tongue distinct from the coat.
original='ebbb6c ffdd8c ffeaba daa65f e8b066 f2c67b f5ce7c f8d492 ffdf9a ffebae ffe3a1 ffde91 ffe7a4 ffe4a1 f4c678 ffe1a6 e69e6f fff0c1 734031 773948 ffbe75'.split()
tones=('d65c95 f784b9 ffb2d1 c34d87 d45391 ea6da5 f777ae f890b6 ff9dc7 ffc1da ffa5cc f994bd ffa6cd ffadcc ef7eaf ffb6d5 ee517d ffe3eb 6b284c 933854 ffacdf' if pink else '8a59c5 b286f0 dbb7ff 7144ad 8052b9 9567db a26de6 b289ee c799f6 e0c5ff d3aaff bf8af1 d8a9ff cfa8f4 9c6bd8 e0c4ff f687bb feeaff 512e62 803e72 cfacff').split()
assert len(original)==len(tones)
palette=dict(zip(original,tones))
for b,_ in bones.values():b['origin']=[q*size_factor for q in b['origin']]
for index,(key,cube,dims,col,em) in enumerate(boxes):
 for field in ('from','to','origin'):
  cube[field]=[round(q*size_factor,6) for q in cube[field]]
 boxes[index]=(key,cube,[q*size_factor for q in dims],palette.get(col,col),em)
old_lift=lift
def lift(kind,t):return size_factor*old_lift(kind,t)*1.15
actions={'idle':2,'leap':.875,'hum':1.75,'lick':2}
