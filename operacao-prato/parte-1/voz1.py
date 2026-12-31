import numpy as np,subprocess,json
from scipy.io import wavfile
sr=48000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','narr1.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=e<.006
P=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        P.append((i*.01,j*.01));i=j
    else:i+=1
TIT=min(P,key=lambda p:abs((p[0]+p[1])/2-12.01));print('titulo',TIT)
# pausa maxima .62 s; no titulo 1.9 s. mapa = tempo bruto -> final
out=[];mp=[(0,0)];c=0;n=0
for a,b in P:
    d=b-a;m=1.9 if (a,b)==TIT else (.62 if d>.62 else None)
    if m is None or a==0:continue
    k=a+min(d,m)/2;out.append(x[int(c*sr):int(k*sr)]);n+=len(out[-1]);
    if m>d:z=np.zeros(int((m-d)*sr));out.append(z);n+=len(z);c=k
    else:c=k+(d-m)
    mp.append((c,n/sr));print('%.2f-%.2f (%.2f)'%(a,b,d),end=' ')
out.append(x[int(c*sr):]);y=np.concatenate(out)
json.dump(mp,open('mapa.json','w'));y*=.13/np.sqrt(np.mean(y[np.abs(y)>.01]**2));np.save('voz.npy',y)
wavfile.write('v.wav',sr,(np.tanh(y)*32767).astype(np.int16));print('\nbruto',len(x)/sr,'final',len(y)/sr)
# iguala as vozes: alvo por fala, sussurro um pouco mais baixo
S=[0,3.887,5.643,12.013,24.041,36.781,48,55.974,68.601,70.858,80.773,89.104,94.262,97.015,113.503,123.762,126.672,141.459,147.178,153.842,158.108,171.224,175.23]
sh=lambda t:t+(1.39 if t>11.9 else 0)
G=np.ones(len(y))
for i in range(22):
    a,b=int(sh(S[i])*sr),min(len(y),int(sh(S[i+1])*sr));s=y[a:b];s=s[np.abs(s)>.008];v=20*np.log10(np.sqrt(np.mean(s**2)))
    alvo={0:-18.5,8:-16,15:-18.5,19:-18}.get(i,-17.3);G[a:b]=10**((alvo-v)/20);print(i,'%.1f'%(alvo-v),end=' ')
k=int(.03*sr);G=np.convolve(np.pad(G,k,'edge'),np.ones(k)/k,'same')[k:-k];y=y*G
np.save('voz.npy',y);wavfile.write('v.wav',sr,(np.tanh(y)*32767).astype(np.int16))
