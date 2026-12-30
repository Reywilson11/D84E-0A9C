import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=48000
def ld(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
a=np.load('p3/voz.npy');b=ld('p4/narr4e.wav');OFF=9.45
o=np.zeros(int(sr*(OFF+len(b)/sr+1)));fx=np.zeros_like(o)
def cut(x,s,e):y=x[int(s*sr):int(e*sr)].copy();n=int(.02*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);return y
def add(z,t,y,k=1):i=int(t*sr);y=y[:len(z)-i];z[i:i+len(y)]+=y*k
rms=lambda y:np.sqrt(np.mean(y[np.abs(y)>.01]**2))
for t,s,e in[(.05,63.5,66.95),(3.85,105.42,106.32),(5.25,131.84,134.62)]:y=cut(a,s,e);add(o,t,y,.13/rms(y))
add(o,OFF,b,.13/rms(b))
r=np.random.default_rng(3);tt=lambda d:np.arange(int(sr*d))/sr
bp=lambda x,p,q:sosfilt(butter(2,[p,q],'band',fs=sr,output='sos'),x)
boom=lambda:np.sin(2*np.pi*(38*tt(1.6)+13*(1-np.exp(-tt(1.6)*9))))*np.exp(-tt(1.6)*3)
for t in(.1,.95,1.8):add(fx,t,np.sin(2*np.pi*52*tt(.25))*np.exp(-tt(.25)*16),.3)
for t,k in[(2.5,.5),(6.84,.45)]:add(fx,t,boom(),k)
y=cut(a,63.6,66.9)[::-1];n=int(sr*1.05);sp=np.interp(np.linspace(0,len(y)-1,n),np.arange(len(y)),y);add(fx,8.2,sp*np.linspace(.4,1,n),.35);t=tt(1.05);add(fx,8.2,bp(r.standard_normal(n),900,5000)*(.6+.4*np.sin(2*np.pi*17*t)),.1)
np.save('p4/voz.npy',o);wavfile.write('p4/v.wav',sr,(np.tanh(o+fx)*32767).astype(np.int16));print(len(o)/sr)
