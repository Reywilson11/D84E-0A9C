# especial 2: flashback do especial 1 + narracao nova (sem cortes internos: palavra = tempo bruto + desvio)
import json,os,numpy as np
os.chdir('../op3');s=open('voz3.py').read();exec(s[:s.index('v1=np.load')]);os.chdir('../sp2')
V=np.load('../sp1/voz.npy');x=dec(['-i','n.mp3'])
def vale(t,w=.14):
    a=int((t-w)*sr);h=480;k=range(a,int((t+w)*sr),h);return min(k,key=lambda i:np.sum(x[i:i+2*h]**2))+h
def tr(y):
    k=np.where(np.abs(y)>.012)[0];a=max(0,k[0]-int(.04*sr));return y[a:k[-1]+int(.12*sr)],a
f1=fade(nivel(tira(V[int(40.58*sr):int(42.95*sr)]),-17.3));f2=fade(nivel(tira(V[int(89.70*sr):int(93.82*sr)]),-17.3))
t=np.arange(int(1.2*sr))/sr;n=len(t);rv=f2[::-1]
sp=np.interp(np.linspace(0,len(rv)-1,n),np.arange(len(rv)),rv)*np.linspace(.3,1,n)*.45
ns=sosfilt(butter(2,[900,5000],'band',fs=sr,output='sos'),np.random.default_rng(3).standard_normal(n))*(.6+.4*np.sin(2*np.pi*17*t))*.05
L=[('r1',f1,0),(None,z(.15),0),('r2',f2,0),(None,z(.2),0),('rebobina',fade(sp+ns),0),(None,z(.2),0)]
# cena, inicio, fim, pausa depois
B=[(4,0,2.35,.3),(5,2.35,5.02,0),(7,5.0,9.3,.35),(8,9.3,11.75,.3),(9,11.75,15.6,.35),(10,15.6,19.5,.3),(11,19.5,23.5,.45),(12,23.5,26.75,.3),(13,26.75,30.5,.3),(14,30.5,32.75,.5),(15,32.75,35.95,.55),(16,35.95,39.74,.3),(17,39.74,41.72,.45),(18,41.72,44.8,.45),(19,44.8,45.95,.7),(20,45.95,51.53,.3),(21,51.53,56.47,.35),(22,56.47,58.98,.25),(23,58.98,63.87,.35),(24,63.87,66.81,.4),(25,66.81,72.07,.3),(26,72.07,76.6,.45),(27,76.6,83.1,.7),(28,83.1,90.89,.45),(28.5,90.89,len(x)/sr,2.2)]
c=[0]+[vale(b[1]) for b in B[1:]]+[len(x)]
for i,(q,a,b,gp) in enumerate(B):
    y,o=tr(x[c[i]:c[i+1]]);off=(c[i]+o)/sr
    if q in(12,15,19):y=pit(y,-1.5)
    L.append((f'c{q}',fade(nivel(y,-16.9 if q in(12,15,18,19) else -17.3)),off));L.append(('titulo' if q==5 else None,z(1.7 if q==5 else gp),0))
out=[];mp=[];n=0
for k,y,o in L:
    if k:mp.append([k,round(n/sr,3),round((n+len(y))/sr,3),round(o,3)])
    out.append(y);n+=len(y)
y=np.concatenate(out);np.save('voz.npy',y);json.dump(mp,open('mapa.json','w'));wavfile.write('voz.wav',sr,(np.tanh(y)*32767).astype(np.int16))
print(round(n/sr,2),np.abs(y).max());[print(*m,round(m[2]-m[1],2)) for m in mp]
# volume nas emendas (deve ser baixo)
print([round(float(np.sqrt(np.mean(x[k-480:k+480]**2))),4) for k in c[1:-1]])
