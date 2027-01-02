# especial 3: flashback do especial 2 + narracao nova (sem cortes internos: palavra = tempo bruto + desvio)
import json,os,sys
os.chdir('../op3');s=open('voz3.py').read();exec(s[:s.index('v1=np.load')]);os.chdir('../sp3')
V=np.load('../sp2/voz.npy');x=dec(['-i','n.mp3'])
def vale(t,w=.14):
    a=int((t-w)*sr);h=480;k=range(a,int((t+w)*sr),h);return min(k,key=lambda i:np.sum(x[i:i+2*h]**2))+h
def tr(y):
    k=np.where(np.abs(y)>.012)[0];a=max(0,k[0]-int(.04*sr));return y[a:k[-1]+int(.12*sr)],a
fl=[fade(nivel(tr(V[int(a*sr):int(b*sr)])[0],-17.3)) for a,b in((21.55,23.68),(56.95,58.2),(90.95,96.28))]
t=np.arange(int(1.2*sr))/sr;n=len(t);rv=fl[2][::-1]
sp=np.interp(np.linspace(0,len(rv)-1,n),np.arange(len(rv)),rv)*np.linspace(.3,1,n)*.45
ns=sosfilt(butter(2,[900,5000],'band',fs=sr,output='sos'),np.random.default_rng(3).standard_normal(n))*(.6+.4*np.sin(2*np.pi*17*t))*.05
L=[('r1',fl[0],0),(None,z(.12),0),('r2',fl[1],0),(None,z(.15),0),('r3',fl[2],0),(None,z(.15),0),('rebobina',fade(sp+ns),0),(None,z(.2),0)]
# cena, inicio do silencio anterior -> corte, pausa depois
B=[(5,0,.35),(6,3.1,0),(8,7.9,.3),(9,11.53,.3),(10,14.22,.4),(11,18.74,.5),(12,21.06,.55),(13,23.02,.5),(14,26.2,.35),(15,32.39,.5),(16,36.85,.5),(17,40.43,.4),(18,44.05,.45),(19,47.7,.5),(20,51.02,.35),(21,54.85,.6),(22,56.99,.35),(23,61.5,.45),(24,68.52,.3),(25,74.24,.35),(26,77.73,.4),(27,82.26,.6),(28,88.6,2.6)]
c=[0]+[vale(b[1]) for b in B[1:]]+[len(x)]
for i,(q,a,gp) in enumerate(B):
    y,o=tr(x[c[i]:c[i+1]]);off=(c[i]+o)/sr
    if q in(11,16,21):y=pit(y,-2)
    if q==25:y=pit(y,1.3)
    L.append((f'c{q}',fade(nivel(y,-16.9 if q in(11,16,21,25) else -17.3)),off));L.append(('titulo' if q==6 else None,z(1.7 if q==6 else gp),0))
out=[];mp=[];n=0
for k,y,o in L:
    if k:mp.append([k,round(n/sr,3),round((n+len(y))/sr,3),round(o,3)])
    out.append(y);n+=len(y)
y=np.concatenate(out);np.save('voz.npy',y);json.dump(mp,open('mapa.json','w'));wavfile.write('voz.wav',sr,(np.tanh(y)*32767).astype(np.int16))
print(round(n/sr,2),np.abs(y).max());[print(*m,round(m[2]-m[1],2)) for m in mp]
print([round(float(np.sqrt(np.mean(x[k-480:k+480]**2))),4) for k in c[1:-1]])
