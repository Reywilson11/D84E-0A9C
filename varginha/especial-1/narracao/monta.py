# especial 1: flashback da parte 4 de Varginha + narracao nova
import json,os,sys,numpy as np
TK=int(sys.argv[1])
os.chdir('../op3');s=open('voz3.py').read();exec(s[:s.index('v1=np.load')]);os.chdir('../sp1')
V4=np.load('../p4/voz2.npy');P5=np.load('../op5/p5.npy');M={m[0]:m for m in json.load(open('../op5/p5-mapa.json'))}
x=dec(['-i','n.mp3']);R=dec(['-i','r.mp3'])
S=[0,5.15,16.015,19.281,22.944,32.428,34.738,39.429,42.224,45.713,53.851,61.719,72.371,79.581,85.039,len(x)/sr]
fb=nivel(fade(tira(V4[int(129.58*sr):int(134.0*sr)])),-17.3)
t=np.arange(int(1.2*sr))/sr;rv=fb[::-1];n=len(t)
sp=np.interp(np.linspace(0,len(rv)-1,n),np.arange(len(rv)),rv)*np.linspace(.3,1,n)*.45
ns=sosfilt(butter(2,[900,5000],'band',fs=sr,output='sos'),np.random.default_rng(3).standard_normal(n))*(.6+.4*np.sin(2*np.pi*17*t))*.05
rb=fade(sp+ns)
L=[('r1',fb),(None,z(.2)),('rebobina',rb),(None,z(.2))]
SOL=slice(int((0 if TK==1 else 12.95)*sr),int((3.386 if TK==1 else 16.5)*sr))
P={2:-2.4,7:1.2}
G={0:1.7,1:.25,2:.35,3:.5,4:.25,5:.45,6:.2,7:.35,8:.4,9:.5,10:.4,11:.45,12:.4,13:.7,14:1.2}
for i in range(15):
    y=corta(tira(x[int(S[i]*sr):int(S[i+1]*sr)]),.75 if i==14 else .48)
    if i==2:y=corta(tira(R[SOL]),.48)
    if i==14:y=corta(tira(R[int(3.39*sr):int(12.95*sr)]),.8)
    if i in P:y=pit(y,P[i])
    L+=[(f'n{i}',fade(nivel(y,-16.8 if i in(2,5,7) else -17.3))),('titulo' if i==0 else None,z(G[i]))]
out=[];mp=[];n=0
for k,y in L:
    if k:mp.append([k,round(n/sr,3),round((n+len(y))/sr,3)])
    out.append(y);n+=len(y)
y=np.concatenate(out);np.save('voz.npy',y);json.dump(mp,open('mapa.json','w'));wavfile.write('voz.wav',sr,(np.tanh(y)*32767).astype(np.int16));print(n/sr,np.abs(y).max(),mp)
