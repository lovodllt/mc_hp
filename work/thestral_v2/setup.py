from pathlib import Path
from math import *
import json,uuid,base64,random,io,zipfile,struct,hashlib
from PIL import Image
w=Path('work/thestral_v2');out=Path('outputs/entities/mounts/thestral');out.mkdir(exist_ok=True,parents=True)
name='thestral'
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
