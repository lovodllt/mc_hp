from PIL import Image
frames=[]
for i in range(64):
 a=Image.new('RGB',(560,560),'#685950');b=Image.open('work/f%d.png'%i);a.paste(b,mask=b.getchannel('A'));frames.append(a)
s=Image.new('RGB',(960,320))
for j,i in enumerate([0,32,48]):s.paste(frames[i].resize((320,320)),(320*j,0))
s.save('work/test.png')
frames[0].save('outputs/entities/creatures/niffler/Niffler.gif',save_all=True,append_images=frames[1:],duration=[60,60,60,70]*16,loop=0)
