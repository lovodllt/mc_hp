"""Mono positional cues. Share the original score's impact across variable warmup lengths."""
import numpy as np, wave, subprocess
def soundbank(src,root,cache,assets,ff,sounds):
 fs=44100
 rng=np.random.default_rng(774)
 def write(k,data):
  x=data/(max(1e-5,np.max(abs(data))))
  x[:80]*=np.linspace(0,1,80);x[-400:]*=np.linspace(1,0,400)
  with wave.open(str(cache/(k+'.wav')),'wb') as out:
   out.setparams((1,2,fs,len(x),'NONE',''))
   out.writeframes((x*27400).astype('<i2').tobytes())
  subprocess.run([str(ff),'-v','error','-y','-i',str(cache/(k+'.wav')),'-c:a','libvorbis','-q:a','5',str(assets/'sounds'/(k+'.ogg'))],check=True)
  sounds[k]={'sounds':['mc_hp:'+k]}
 with wave.open(str(root/'work/v5/curse.wav'),'rb') as f:
  raw=np.frombuffer(f.readframes(f.getnframes()),'<i2').reshape(-1,2).mean(axis=1)
 write('avada',raw[int(2.84*fs):].copy())
 write('gather',raw[int(1.89*fs):int(2.44*fs)].copy()*np.hanning(int(2.44*fs)-int(1.89*fs)))
 t=np.arange(fs*3)/fs
 def note(hz,start,decay,attack=.015,bend=0):
  u=np.maximum(0,t-start)
  return np.sin(2*np.pi*(hz*u+bend*(1-np.exp(-16*u))))*(1-np.exp(-u/attack))*np.exp(-u/decay)
 def rush(width,start,decay,attack):
  u=np.maximum(0,t-start)
  noise=np.convolve(rng.normal(size=t.size),np.ones(width)/np.sqrt(width),mode='same')
  return noise*(1-np.exp(-u/attack))*np.exp(-u/decay)
 write('patronus',sum(note(h,j*.072,1.04,.09,.1)/(1+j*.24) for j,h in enumerate([293.66,440,587.32,880,1108.73,1318.51,1760]))+.22*rush(105,0,.83,.14))
 write('lumos',(note(880,0,.21)+.55*note(1320,.065,.3)+.33*note(2200,.112,.35)+.15*note(3520,.11,.26))[:fs*2])
 write('incendio',(.8*note(61,0,.18,.01,11)+rush(98,0,.32,.09)+.2*rush(7,.1,.25,.02)+sum(.12*rush(3,j*.034,.025,.001) for j in range(13)))[:fs*2])
 write('meteor',note(39,0,.75,.01,19)+.9*rush(231,0,.85,.018)+.37*rush(21,0,.26,.001)+sum(.17*note(h,.17+i*.081,.47) for i,h in enumerate([1046,1319,1976,2637])))
 write('flick',(.52*rush(13,0,.038,.003)+note(110,0,.07,.002,13)+.3*note(380,.021,.066,.003,9))[:fs//3])
 write('unarm',(.63*rush(6,0,.036,.001)+note(205,0,.096,.001,6)+sum(note(f,.012+i*.011,.19,.001)*.25 for i,f in enumerate([1350,2030,2830,4050])))[:fs])
 write('impact',(note(69,0,.14,.001,10)+.76*rush(51,0,.085,.002)+.4*rush(4,0,.027,.001)+.27*note(168,.012,.09,.001,5))[:fs])
 write('fizzle',(.55*rush(9,0,.062,.001)+.25*note(450,0,.056,.002,9)+.3*rush(77,0,.105,.001))[:fs//2])
 write('accio',(.32*rush(27,0,.25,.16)+sum(.27*note(hz,i*.049,.17,.008,-6) for i,hz in enumerate([440,659,880,1318,1760]))+.28*note(261,.23,.19,.008,5))[:fs])
 write('bolt',(.52*rush(18,0,.047,.002)+note(380,0,.068,.002,24)+.37*note(670,.011,.085,.002,21)+.23*note(120,0,.052,.001,8))[:int(fs*.36)])
 write('wheel_tick',(.25*rush(4,0,.009,.001)+note(740,0,.035,.001,-.4)+.58*note(1477,.006,.068,.002))[:int(fs*.32)])
