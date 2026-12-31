import numpy as np,subprocess,json,os
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=48000
def dec(a):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
S=[0,6.387,16.72,29.459,32.322,35.102,45.826,56.787,64.787,74.494,77.295,81.826,90.136,92.358,95.826,105.093,118.61,124.917,128.392,135.24]
x=dec(['-i','narr2.mp3']);S.append(len(x)/sr)
def pit(y,st):
    f=2**(st/12);r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-af',f'asetrate={int(sr*f)},aresample={sr},atempo={1/f:.5f}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True)
    return np.frombuffer(r.stdout,np.float32).astype(float)
def corta(y,mx=.62):
    # limita pausas internas
    h=480;q=np.array([np.sqrt(np.mean(y[i:i+h]**2)) for i in range(0,len(y)-h,h)])<.006;o=[];c=0;i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)*.01>mx and i>0 and j<len(q):o.append(y[c:int((i*.01+mx/2)*sr)]);c=int((j*.01-mx/2)*sr)
            i=j
        else:i+=1
    o.append(y[c:]);return np.concatenate(o)
def tira(y,a=.04,b=.10):
    k=np.where(np.abs(y)>.012)[0];return y[max(0,k[0]-int(a*sr)):k[-1]+int(b*sr)]
def nivel(y,alvo):
    s=y[np.abs(y)>.008];return y*10**((alvo-20*np.log10(np.sqrt(np.mean(s**2))))/20)
def fade(y):
    y=y.copy();n=int(.02*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);return y
z=lambda d:np.zeros(int(d*sr))
v1=np.load('../op1/voz.npy');out=[];mapa=[];n=0
def poe(y,nome=None):
    global n
    if nome is not None:mapa.append((nome,round(n/sr,3),round((n+len(y))/sr,3)))
    out.append(y);n+=len(y)
# resumo com o audio original da parte 1
for nm,a,b in(('r1',5.55,7.82),('r2',3.82,5.52),('r3',169.45,172.36)):poe(fade(nivel(tira(v1[int(a*sr):int(b*sr)]),-17.3)),nm);poe(z(.16))
d=1.25;t=np.arange(int(d*sr))/sr;r=np.random.default_rng(3).standard_normal(len(t))
rw=sosfilt(butter(2,[900,5200],'band',fs=sr,output='sos'),r)*(.5+.5*np.sin(2*np.pi*17*t))*.045+.02*np.sin(2*np.pi*np.cumsum(420+1500*t)/sr)*(np.sin(2*np.pi*13*t)>0)
poe(fade(rw*np.clip(t/.1,0,1)*np.clip((d-t)/.15,0,1)),'rebobina');poe(z(.22))
G=[.3,.32,.4,.25,.25,.32,.3,.35,.25,.3,.42,.2,.25,.42,.4,.35,.2,.4,.45,.2]
for i in range(20):
    y=tira(corta(x[int(S[i]*sr):int(S[i+1]*sr)]))
    if i==4:y=pit(y,1.2)
    if i==17:y=pit(y,-2.6)
    y=fade(nivel(y,{4:-16.6,9:-16.8,12:-16.8,18:-18}.get(i,-17.3)))
    if i==0:
        poe(y,0);poe(z(1.9),'titulo')
    else:poe(y,i);poe(z(G[i]))
y=np.concatenate(out);np.save('voz.npy',y);json.dump(mapa,open('mapa.json','w'))
wavfile.write('v.wav',sr,(np.tanh(y)*32767).astype(np.int16));print(len(y)/sr);print(mapa)
