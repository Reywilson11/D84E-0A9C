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
