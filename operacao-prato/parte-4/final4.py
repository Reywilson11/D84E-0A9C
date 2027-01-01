# parte 4: troca a pergunta antiga pelo final do telefone
import json,numpy as np
s=open('voz3.py').read();exec(s[:s.index('v1=np.load')])
V=np.load('p4.npy');M=json.load(open('p4-mapa.json'));i=[m[0] for m in M].index('pergunta');fimg=M[i-1][2]
e=dec(['-i','fim4.mp3']);T=[0,2.361,4.303,len(e)/sr]
def E(k,mx=.62):return tira(corta(tira(e[max(0,int((T[k]-.005)*sr)):int((T[k+1]-.005)*sr)]),mx))
t=np.arange(int(.95*sr))/sr
toque=(np.sin(2*np.pi*1150*t)+np.sin(2*np.pi*1420*t))*(.5+.5*np.sign(np.sin(2*np.pi*21*t)))*np.clip((.95-t)/.3,0,1)*.045
cap=sosfilt(butter(3,[380,3100],'band',fs=sr,output='sos'),pit(E(1),-2.6))
L=[(None,z(.35)),('toque',fade(toque)),(None,z(.2)),('f1',fade(nivel(E(0),-17.3))),(None,z(.55)),('f2',fade(nivel(cap,-17))),(None,z(.5)),('f3',fade(nivel(E(2),-17.3))),(None,z(1.0))]
out=[V[:int(fimg*sr)]];n=len(out[0]);mp=M[:i]
for nome,y in L:
    if nome:mp.append([nome,round(n/sr,3),round((n+len(y))/sr,3)])
    out.append(y);n+=len(y)
y=np.concatenate(out);np.save('p4f.npy',y);json.dump(mp,open('p4f-mapa.json','w'));wavfile.write('p4f.wav',sr,(np.tanh(y)*32767).astype(np.int16));print(n/sr,mp[-5:])
