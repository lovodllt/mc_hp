import numpy as np,wave
from pathlib import Path
w=Path('work/v3')
fs=44100;n=int(4.8*fs);t=np.arange(n)/fs;R=np.random.default_rng(34)
mix=np.zeros((n,2))
def add(x,pan=0):
 mix[:,0]+=x*np.sqrt((1-pan)*.5);mix[:,1]+=x*np.sqrt((1+pan)*.5)
def env(at,A,D,p=1):
 a=np.clip((t-at)/A,0,1)
 return (a*a*(3-2*a))**p*np.exp(-np.maximum(0,t-at-A)/D)
def wavelet(freq,phase=0):
 return np.sin(phase+2*np.pi*np.cumsum(np.broadcast_to(freq,(n,)))/fs)
def noise(c,width):
 f=np.fft.rfftfreq(n,1/fs);a=np.fft.irfft(np.fft.rfft(R.standard_normal(n))*np.exp(-.5*((f-c)/width)**2))
 return a/a.std()
for j,f in enumerate([49,73.4,98,146.8,196,207.65]):
 add(wavelet(f+np.sin(t*3.5+j)*.45+j*t*1.4,j)*(.17/(1+j*.55))*env(.06+j*.057,1.48-.05*j,.11),.68*np.sin(j))
for i in range(2):
 add(noise(195,100)*env(.05,.82,.4)*.073,i*1.5-.75)
 add(noise(4900,1800)*env(.52+i*.31,.33,.41)*(.019+.008*np.sin(27*t))*(.5+.5*np.sin(8*t)**2),.74-i*.3)
 add(noise(1200+i*1200,270)*env(.49,1.04,.17,2)*.043,i-.4)
for i in range(14):
 f=[587,880,1174,1568,1760,2349][i%6]
 add(wavelet(f+np.sin(t*18)*4)*env(.45+i*.077,.014,.181)*.035,.65*np.cos(i))
for i in range(6):
 add(noise(200+650*i,160+250*i)*env(1.48+i*.037,.22-i*.016,.1)*.17/(i+1)**.45,.8-i*.24)
add(wavelet(48+168*np.exp(-np.maximum(0,t-1.78)*18))*env(1.76,.02,.16)*.31,.21)
add(noise(2100,1070)*env(1.78,.19,.13)*.14,.39)
for i in range(2):
 add(noise(118,75)*env(2.067,.024,.42)*.27,i-.5)
 add(noise(2740,2240)*env(2.067,.008,.097)*.32,i-.5)
 add(noise(645,290)*env(2.08,.03,.31)*.15,i-.5)
 add(noise(960,478)*env(2.21,.46,.49)*.031,i*1.8-.9)
add(wavelet(39+133*np.exp(-np.maximum(0,t-2.08)*23))*env(2.06,.024,.52)*.73)
for i in range(7):
 add(wavelet((i+1)*(56+np.sin(9*t)*2+15*np.clip(3.42-t,0,1)))*env(2.18,.49,.44)*.072*(1+.2*np.sin(t*51)),np.sin(i*3.7)*.55)
for i in range(25):
 add(wavelet(R.uniform(960,4800))*env(R.uniform(2.13,3.25),.003,.21)*.013,R.uniform(-.9,.9))
dry=mix.copy()
for i in range(36):
 j=int(fs*R.uniform(.075,1.16))
 mix[j:]+=dry[:-j,::-1]*R.choice([-1,1])*.1*np.exp(-j/fs*2.9)
mix=np.tanh(mix*1.16)*np.clip((4.78-t)/.44,0,1)[:,None]*.9
with wave.open(str(w/'curse.wav'),'wb') as file:
 file.setparams((2,2,fs,n,'NONE',''));file.writeframes((mix*32767).astype('<i2').tobytes())

