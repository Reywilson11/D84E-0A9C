# divide a narracao em parte 3 e parte 4, usando voz.npy + emenda.mp3
import json,numpy as np
s=open('voz3.py').read();exec(s[:s.index('v1=np.load')])
V=np.load('voz.npy');M={str(n):(a,b) for n,a,b in json.load(open('mapa.json'))}
e=dec(['-i','emenda.mp3']);T=[0,7.833,9.843,12.235,19.19,25.477,len(e)/sr]
def E(i):
    y=tira(corta(tira(e[max(0,int((T[i]-.005)*sr)):int((T[i+1]-.005)*sr)])))
    if i==1:y=pit(y,2.6)
    return fade(nivel(y,-16.8 if i==1 else -17.3))
def Vv(n,a=0,b=None):
    p,q=M[str(n)];return fade(tira(V[int((p+a)*sr):int((q if b is None else p+b)*sr)]))
gap=lambda n:json.loads('0') if False else round(M[seq[seq.index(str(n))+1]][0]-M[str(n)][1],3)
seq=list(M)
def salva(L,f):
    out=[];mp=[];n=0
    for nome,y in L:
        if nome:mp.append((nome,round(n/sr,3),round((n+len(y))/sr,3)))
        out.append(y);n+=len(y)
    y=np.concatenate(out);np.save(f+'.npy',y);json.dump(mp,open(f+'-mapa.json','w'));wavfile.write(f+'.wav',sr,(np.tanh(y)*32767).astype(np.int16));print(f,n/sr,mp)
def corpo(a,b):
    L=[]
    for i in range(a,b+1):
        if i==5:continue
        L+=[(f'n{i}',Vv(i)),(None,z(gap(i)))]
    return L
q=Vv(33,5.33)
p3=[(None,V[:int(11.0*sr)]),('abre',Vv(0,0,5.62)),('titulo',z(1.9))]+corpo(1,19)+[('g0',E(0)),(None,z(.22)),('g1',E(1)),(None,z(.35)),('g2',E(2)),(None,z(.4)),('pergunta',q),(None,z(.2))]
rb=V[int(M['rebobina'][0]*sr):int(M['rebobina'][1]*sr)]
p4=[('r1',Vv(15)),(None,z(.18)),('r2',Vv(16,0,3.85)),(None,z(.2)),('r3',E(1)),(None,z(.2)),('rebobina',rb),(None,z(.22)),('abre',E(3)),('titulo',z(1.9))]+corpo(20,32)+[('g0',E(4)),(None,z(.4)),('pergunta',E(5)),(None,z(.2))]
salva(p3,'p3');salva(p4,'p4')
