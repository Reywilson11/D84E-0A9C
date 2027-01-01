# parte 5: flashback da 4 + narracao nova, pausas curtas
import json,sys,os,numpy as np
os.chdir('../op3');s=open('voz3.py').read();exec(s[:s.index('v1=np.load')]);os.chdir('../op5')
V=np.load('../op3/p4f.npy');M={m[0]:m for m in json.load(open('../op3/p4f-mapa.json'))}
x=dec(['-i','n5.mp3'])
S=[0,8.532,19.799,24.733,26.417,31.781,37.906,48.705,53.495,57.777,66.388,78.17,88.197,96.291,103.937,112.463,len(x)/sr]
MX=.30;TP=float(sys.argv[1]) if len(sys.argv)>1 else 1.04
def tempo(y):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(sr),'-i','-','-af',f'atempo={TP}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True);return np.frombuffer(r.stdout,np.float32).astype(float)
def X(i,mx=MX):return tempo(tira(corta(tira(x[max(0,int((S[i]-.005)*sr)):int((S[i+1]-.005)*sr)]),mx)))
def C(a,b):return fade(tira(V[int(a*sr):int(b*sr)]))
rb=V[int(M['rebobina'][1]*sr):int(M['rebobina'][2]*sr)]
L=[('r1',C(71.5,75.1)),(None,z(.15)),('r2',C(M['n31'][1],M['n31'][2])),(None,z(.25)),('r3',C(M['n32'][1],M['n32'][2])),(None,z(.15)),('rebobina',rb),(None,z(.15))]
def primeira(y):
    # so a primeira frase: corta na primeira pausa depois de .7 s
    h=480;q=np.array([np.sqrt(np.mean(y[k:k+h]**2)) for k in range(0,len(y)-h,h)])<.008;k=70
    while not q[k:k+12].all():k+=1
    print('corte n4 em',k*.01);return y[:int((k*.01+.06)*sr)]
P={3:-2.6,7:2.4}
G={0:1.5,1:.3,2:.2,3:.25,4:.35,5:.45,6:.2,7:.22,8:.28,9:.35,10:.28,11:.32,12:.35,13:.3,14:.3,15:.9}
for i in range(16):
    y=X(i,.5 if i in(5,15) else MX)
    if i==4:y=primeira(y)
    if i in P:y=pit(y,P[i])
    L+=[(f'n{i}',fade(nivel(y,-16.8 if i in P else -17.3))),('titulo' if i==0 else None,z(G[i]))]
out=[];mp=[];n=0
for k,y in L:
    if k:mp.append([k,round(n/sr,3),round((n+len(y))/sr,3)])
    out.append(y);n+=len(y)
y=np.concatenate(out);np.save('p5.npy',y);json.dump(mp,open('p5-mapa.json','w'));wavfile.write('p5.wav',sr,(np.tanh(y)*32767).astype(np.int16));print(n/sr,mp)
