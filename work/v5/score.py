from pathlib import Path
src=Path('work/v3/score.py').read_text(encoding='utf-8-sig').split('for j,f')[0].replace('4.8*fs','5.8*fs').replace('work/v3','work/v5')
exec(src)
# Charge with acceleration and a short drop in air pressure.
for j,f in enumerate([48,71.6,96,144,191,203]):
 add(wavelet(f+np.sin(t*3.5+j)*.45+j*t*t*1.1,j)*(.145/(1+j*.55))*env(.02+j*.069,2.62-.063*j,.09),.68*np.sin(j))
for i in range(2):
 add(noise(195,100)*env(.05,.82,.4)*.078,i*1.5-.75)
 add(noise(3910,1670)*env(.53+i*.77,.55,.51)*(.016+.007*np.sin(27*t))*(.6+.4*np.sin(8*t)**2),.74-i*1.35)
 add(noise(820+i*1000,270)*env(.82,1.78,.105,2)*.065,i-.4)
for at,pan in [(.86,-.6),(1.63,.4),(2.49,.63)]:
 add(noise(368,211)*env(at-.35,.34,.148)*.115,pan)
for i in range(23):
 f=[587,880,1174,1568,1760,2349][i%6]
 add(wavelet(f+np.sin(t*18)*4)*env(.28+i*.104,.016,.19)*.028,.65*np.cos(i))
for i in range(6):
 add(noise(200+650*i,160+250*i)*env(2.62+i*.029,.21-i*.012,.076)*.175/(i+1)**.45,.8-i*.24)
add(wavelet(48+168*np.exp(-np.maximum(0,t-2.88)*18))*env(2.87,.02,.13)*.31,.21)
add(noise(2700,1220)*env(2.88,.034,.09)*.21,.39)
for i in range(7):
 add(noise(4310,2100)*env(2.904+i*.018,.0015,.012)*.175,.5-i*.09)
for i in range(2):
 add(noise(118,75)*env(3.023,.024,.42)*.27,i-.5)
 add(noise(2740,2240)*env(3.032,.005,.097)*.33,i-.5)
 add(noise(645,290)*env(3.035,.03,.31)*.15,i-.5)
 add(noise(960,478)*env(3.21,.46,.49)*.031,i*1.8-.9)
add(wavelet(39+133*np.exp(-np.maximum(0,t-3.033)*23))*env(3.016,.024,.52)*.73)
for i in range(7):
 add(wavelet((i+1)*(56+np.sin(9*t)*2+15*np.clip(4.42-t,0,1)))*env(3.19,.42,.44)*.071*(1+.2*np.sin(t*51)),np.sin(i*3.7)*.52)
for i in range(25):
 add(wavelet(R.uniform(960,4800))*env(R.uniform(3.13,4.25),.003,.21)*.012,R.uniform(-.9,.9))
dry=mix.copy()
for i in range(36):
 j=int(fs*R.uniform(.075,1.16))
 mix[j:]+=dry[:-j,::-1]*R.choice([-1,1])*.1*np.exp(-j/fs*2.9)
mix=np.tanh(mix*1.16)*np.clip((5.78-t)/.44,0,1)[:,None]*.9
with wave.open(str(w/'curse.wav'),'wb') as file:
 file.setparams((2,2,fs,n,'NONE',''));file.writeframes((mix*32767).astype('<i2').tobytes())
