clips={};animations=[]
for kind,duration in [('idle',4),('walk',1.5),('threat',3),('deploy',4),('flight',1),('glide',3)]:
 samples=[pose(kind,i/(duration*24)) for i in range(int(duration*24)+1)]
 assert samples[0]==samples[-1],kind
 clips[kind]=(duration,samples)
 tracks={}
 for (boneid,ch),first in samples[0].items():
  data=[p[boneid,ch] for p in samples]
  if not any(any(vector) for vector in data):continue
  keyframes=[]
  for j,xyz in enumerate(data):
   if ch=="rotation":xyz=[-xyz[0],-xyz[1],xyz[2]]
   keyframes.append(dict(uuid=uid(f'{kind}.{boneid}.{ch}.{j}'),time=round(j/24,7),channel=ch,interpolation='linear',data_points=[dict(zip('xyz',map(str,xyz)))]))
  tracks.setdefault(uid(boneid),dict(name=boneid,type="bone",keyframes=[]))["keyframes"].extend(keyframes)
 animations.append(dict(uuid=uid(kind),name='animation.'+name+'.'+kind,length=duration,loop='loop',snapping=24,animators=tracks))
print('max reach miss',max(miss))







