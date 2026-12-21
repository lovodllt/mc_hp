from pathlib import Path
from math import *
import json,uuid,base64,random,io,zipfile,struct,hashlib
from PIL import Image
w=Path('work/astral_stag_v3');out=Path('outputs/spells/patronus/astral_stag');out.mkdir(exist_ok=True,parents=True)
name='astral_stag'
def write(filename,data): (out/filename).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
def uid(tag):return str(uuid.uuid5(uuid.NAMESPACE_URL,'mc_hp/'+name+'/'+tag))
bones={};boxes=[];order=[];sides=['east','west','up','down','south','north']
def bone(key,parent,p):
 group=dict(name=key,origin=list(p),uuid=uid(key),children=[],rotation=[0,0,0],export=True,isOpen=False)
 bones[key]=group,parent
 (order if not parent else bones[parent][0]['children']).append(group)
 return key
def box(key,desc,pos,size,color,r=(0,0,0),em=0):
 j=len(boxes);a=tuple(round(i,4) for i in pos)
 o=dict(name=desc,uuid=uid('cube'+str(j)),type='cube',origin=a,rotation=[round(i,4) for i in r],faces={},box_uv=False,export=True,**{'from':[round(i-d*.5,4) for i,d in zip(a,size)],'to':[round(i+d*.5,4) for i,d in zip(a,size)]})
 boxes.append((key,o,size,color,em));bones[key][0]['children'].append(o['uuid'])
def rod(key,tag,A,B,width,depth,col,glow=0,over=.19):
 if B[1]<A[1]:A,B=B,A
 x,y,z=[b-a for a,b in zip(A,B)]
 box(key,tag,[(a+b)*.5 for a,b in zip(A,B)],(width,hypot(x,y,z)+over,depth),col,(degrees(atan2(z,hypot(x,y))),0,-degrees(atan2(x,y))),glow)
ivory='caf0ff';silver='addfff';blue='82c9ff';night='639bde';mid='73b7fa';light='d8f6ff';white='f4fbff';teal='8cefff';ink='2d61a2'
root=bone('root',None,(0,0,0))
body=bone('body',root,(0,22,0))
box(body,'ribcage',(0,22,2.8),(8.4,9.4,12),blue)
box(body,'flank',(0,22.45,-4.2),(7.85,8.1,9),mid)
box(body,'back',(0,26,-.1),(6.8,2.2,16.5),silver)
box(body,'haunch',(0,22.5,-7.7),(8.7,9,6.3),blue)
box(body,'rump',(0,23,-10.5),(7,6.8,2.4),mid,(-14,0,0))
box(body,'belly',(0,18.25,1.6),(6.65,2.7,10.3),ivory,(6,0,0))
box(body,'brisket',(0,22.7,7.5),(7.6,10,6.5),silver,(14,0,0))
box(body,'chest',(0,21.25,9.2),(5.6,6,4.7),ivory,(12,0,0),.16)
box(body,'heart',(0,22.7,11.85),(1.55,1.55,.38),white,(0,0,45),1)
tail=bone('tail',body,(0,24.4,-10.3))
rod(tail,'tail plume',(0,24.6,-10),(0,21,-13.8),2.9,2.4,silver)
rod(tail,'tail tip',(0,22,-13.4),(0,19.5,-14.5),1.95,1.72,white,.55)
neck=bone('neck',body,(0,24,7.9))
rod(neck,'neck',(0,23.4,7.7),(0,33.9,13.5),5.85,6.1,blue)
rod(neck,'nape',(0,26,6.3),(0,34,11),4.9,2.8,mid)
rod(neck,'throat',(0,23.6,10.25),(0,33,15.5),4.34,2.8,ivory,.21)
for j in range(4):
 rod(neck,'mane',(0,25.2+j*1.85,3.5+j*1.17),(0,27.7+j*1.85,7.3+j*1.1),3.3-j*.42,1.35,silver if j%2 else blue,.15)
for j in range(3):
 rod(neck,'ruff',(0,21.3+j*2.45,11.83+j*1.22),(0,24.7+j*2.5,10.7+j*1.2),2.6-j*.32,1.55,ivory,.15)
head=bone('head',neck,(0,33.45,13.6))
box(head,'skull',(0,34.65,14.92),(6.25,5.7,6.95),silver,(10,0,0))
box(head,'poll',(0,36.75,14.1),(5.35,2.35,5.25),blue,(8,0,0))
box(head,'bridge',(0,33.98,18.28),(4.35,3.33,5.6),silver,(24,0,0))
box(head,'jaw',(0,32.17,18.27),(3.94,1.81,5.7),ivory,(12,0,0))
box(head,'muzzle',(0,32.04,20.7),(3.8,2.24,2.35),ivory,(12,0,0))
legs={}
for sign,side in [(1,'l'),(-1,'r')]:
 s=sign
 box(head,'cheek',(s*2.68,33.56,16.1),(1.44,2.94,3.81),silver,(13,0,0))
 ear=bone('ear_'+side,head,(s*2.52,36.35,13.04))
 rod(ear,'ear',(s*2.48,36.19,13.3),(s*7.39,38.2,11.7),2.42,1.22,blue)
 rod(ear,'ear lining',(s*3.45,36.63,13.78),(s*7.1,38.11,12.4),1.28,.36,night)
 rod(ear,'ear tip',(s*6.89,38,11.99),(s*8.35,38.97,11.49),1.57,.88,ivory,.3)
 ant=bone('antler_'+side,head,(s*1.97,37.3,14.05))
 def beam(path,diam):
  for j,(A,B) in enumerate(zip(path,path[1:])):
   width=diam[j]
   rod(ant,'tine' if width<1 else 'beam',(s*A[0],*A[1:]),(s*B[0],*B[1:]),width,width*.95,white if width<.77 else (light if width<1.16 else (silver if width<1.58 else mid)),min(1,1.16/width**1.55),width*.36)
 beam([(1.9,37,14.3),(3.35,40.2,13.7),(6.6,42.3,11.3),(10,43.55,7.45),(13.4,46.4,5.1),(14.2,50,5.8),(13.45,52.9,7.5)],[1.95,1.64,1.46,1.27,.91,.5])
 beam([(3.4,40.2,13.7),(4.08,42.2,16.55),(3.71,44.26,17.9)],[1.05,.57])
 beam([(6.6,42.3,11.3),(7.5,46.08,11.68),(6.85,49,12.8),(6.1,50.75,14.36)],[1.24,.91,.47])
 beam([(7.5,46.08,11.68),(9.7,48.4,10.6),(10.15,50.55,10.5)],[.79,.44])
 beam([(10,43.55,7.45),(10.6,45.5,4.1),(10,48.9,2.65)],[1,.53])
 beam([(13.4,46.4,5.1),(16.32,48.45,5.65),(17.54,51.23,5.24)],[.91,.48])
 beam([(10.6,45.5,4.1),(12.45,46.7,1.84),(12.6,48.8,.45)],[.76,.38])
 for fore in [True,False]:
  key=('fore_' if fore else 'hind_')+side
  x=s*(3.35 if fore else 3.38)
  P=[(23.3,7.45),(16,6.62),(9.55,8.36),(2.52,8.08)] if fore else [(23,-7.8),(15.48,-4.78),(9.43,-10.22),(2.52,-8.67)]
  U,V,W,H=[(x,*v) for v in P]
  thigh=bone(key+'_upper',body,U);shin=bone(key+'_middle',thigh,V);foot=bone(key+'_cannon',shin,W);hoof=bone(key+'_hoof',foot,H)
  legs[key]=(P,fore,s,[thigh,shin,foot,hoof])
  rod(thigh,'shoulder' if fore else 'thigh',U,V,3.09 if fore else 3.58,4.45 if fore else 5.72,mid)
  box(thigh,'muscle',(x,U[1]-.6,U[2]),(3.17 if fore else 3.66,6.85,5.39 if fore else 6.23),blue,(7 if fore else -14,0,0))
  rod(shin,'shank',V,W,2.04,2.41,night)
  box(foot,'joint',W,(2.08,1.95,2.25),mid)
  rod(foot,'cannon',W,H,1.53,1.85,blue)
  rod(foot,'stocking',H,(x,5.64,H[2]+.45*(W[2]-H[2])),1.69,2.02,silver,.42)
  box(hoof,'fetlock',(x,2.28,H[2]),(1.97,1.54,2.2),ivory,(0,0,0),.42)
  box(hoof,'hoof',(x,1,H[2]+.55),(2.41,2,3.26),night)
  box(hoof,'hoof edge',(x,.26,H[2]+.55),(2.45,.52,3.31),light,(0,0,0),.97)


