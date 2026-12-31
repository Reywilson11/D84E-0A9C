import numpy as np,subprocess,json,os
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=48000
def dec(a):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).astype(float)
S=[0,8.539,18.782,19.852,21.922,23.303,24.95,28.741,31.651,33.184,41.353,42.631,52.362,53.722,55.19,59.407,61.188,71.139,80.903,89.528,103.99,119.826,122.75,131.358,143.772,153.091,155.244,163.322,177.309,181.556,183.662,192.4,194.064,195.051]
x=dec(['-i','narr3.mp3']);S.append(len(x)/sr);cm=dec(['-i','cmd3.mp3'])[:int(2.2*sr)]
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
v1=np.load('../op2/voz.npy');out=[];mapa=[];n=0
def poe(y,nome=None):
    global n
    if nome is not None:mapa.append((nome,round(n/sr,3),round((n+len(y))/sr,3)))
    out.append(y);n+=len(y)
# resumo com o audio original da parte 2
for nm,a,b in(('r1',45.6,48.98),('r2',139.03,140.56),('r3',140.8,145.5)):poe(fade(nivel(tira(v1[int(a*sr):int(b*sr)]),-17.3)),nm);poe(z(.16))
d=1.25;t=np.arange(int(d*sr))/sr;r=np.random.default_rng(3).standard_normal(len(t))
rw=sosfilt(butter(2,[900,5200],'band',fs=sr,output='sos'),r)*(.5+.5*np.sin(2*np.pi*17*t))*.045+.02*np.sin(2*np.pi*np.cumsum(420+1500*t)/sr)*(np.sin(2*np.pi*13*t)>0)
poe(fade(rw*np.clip(t/.1,0,1)*np.clip((d-t)/.15,0,1)),'rebobina');poe(z(.22))
CAPITAO={3,8,13,31};COMANDANTE={2,4,29};AGENTE={10,15,25}
P={**{k:-2.6 for k in CAPITAO},**{k:-3.0 for k in COMANDANTE},**{k:1.2 for k in AGENTE},7:3.2,12:1.6,21:2.6,32:-1.5}
G={0:0,1:.18,2:.22,3:.2,4:.45,6:.3,7:.28,8:.45,9:.4,10:.6,11:.25,12:.18,13:.45,14:.3,15:.55,16:.35,17:.4,18:.45,19:.5,20:.3,21:.35,22:.4,23:.4,24:.35,25:.5,26:.55,27:.45,28:.3,29:.5,30:.4,31:.35,32:.45,33:.2}
NV={15:-18.2,25:-18.2,32:-18}
for i in range(34):
    if i==5:continue   # fala extra, fora do roteiro aprovado
    y=cm if i==29 else x[max(0,int((S[i]-.005)*sr)):int((S[i+1]-.005)*sr)]
    if not (np.abs(y)>.012).any():print("vazio",i,len(y));raise SystemExit
    y=tira(corta(tira(y)))
    if i in P:y=pit(y,P[i])
    if i==32:y=sosfilt(butter(3,[380,3100],'band',fs=sr,output='sos'),y)
    y=fade(nivel(y,NV.get(i,-16.8 if i in P else -17.3)))
    poe(y,i)
    if i==0:poe(z(1.9),'titulo')
    else:poe(z(G[i]))
y=np.concatenate(out);np.save('voz.npy',y);json.dump(mapa,open('mapa.json','w'))
wavfile.write('v.wav',sr,(np.tanh(y)*32767).astype(np.int16));print(len(y)/sr);print(mapa)
