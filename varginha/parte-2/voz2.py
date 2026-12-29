import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000
def ld(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
a,b=ld('audio/varginha-p1-com-personagens.mp3'),ld('p2/narr2.mp3');OFF=7.75
o=np.zeros(int(sr*(OFF+len(b)/sr+1)));fx=np.zeros_like(o)
def cut(x,s,e):y=x[int(s*sr):int(e*sr)].copy();n=int(.02*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);return y
def add(z,t,y,k=1):i=int(t*sr);y=y[:len(z)-i];z[i:i+len(y)]+=y*k
rms=lambda y:np.sqrt(np.mean(y[np.abs(y)>.01]**2))
for t,s,e in[(.05,24.62,26.74),(2.2,34.62,37.05),(4.6,37.2,38.88)]:y=cut(a,s,e);add(o,t,y,.13/rms(y))
add(o,OFF,b,.13/rms(b))
r=np.random.default_rng(2);tt=lambda d:np.arange(int(sr*d))/sr
bp=lambda x,p,q:sosfilt(butter(2,[p,q],'band',fs=sr,output='sos'),x)
boom=lambda:np.sin(2*np.pi*(38*tt(1.6)+13*(1-np.exp(-tt(1.6)*9))))*np.exp(-tt(1.6)*3)
for t in(.1,.95,1.8):add(fx,t,np.sin(2*np.pi*52*tt(.25))*np.exp(-tt(.25)*16),.3)
add(fx,3.52,boom(),.5)
# rebobinar: fala da fuga ao contrario e acelerada + chiado
y=cut(a,34.6,38.8)[::-1];n=int(sr*1.15);sp=np.interp(np.linspace(0,len(y)-1,n),np.arange(len(y)),y);add(fx,6.35,sp*np.linspace(.4,1,n),.35);t=tt(1.15);add(fx,6.35,bp(r.standard_normal(n),900,5000)*(.6+.4*np.sin(2*np.pi*17*t)),.1);add(fx,7.45,boom()[:int(.3*sr)],.25)
t=tt(3.4);add(fx,OFF+3.3,np.sin(2*np.pi*np.cumsum(620+190*np.sin(2*np.pi*.55*t))/sr)*np.clip(t/1.2,0,1)*np.clip((3.4-t)/.8,0,1),.018)
wavfile.write('p2/v.wav',sr,(np.tanh(o+fx)*32767).astype(np.int16));print(len(o)/sr)
