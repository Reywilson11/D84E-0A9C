import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=80.3;N=int(sr*D);r=np.random.default_rng(7);T=np.arange(N)/sr
x=np.load('../p2/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
def fl(x,a,k):return sosfilt(butter(2,a,k,fs=sr,output='sos'),x)
lp=lambda x,a:fl(x,a,'low');bp=lambda x,a,b:fl(x,[a,b],'band')
M=np.zeros(N+sr*6);F=np.zeros(N+sr*6)
def add(b,t,s,k=1):i=int(t*sr);b[i:i+len(s)]+=s[:len(b)-i]*k
tt=lambda d:np.arange(int(sr*d))/sr
hz=lambda n:440*2**((n-69)/12)
def piano(n,d=3):t=tt(d);f=hz(n);return sum(np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*(1.3+h*.9))/h**1.5 for h in range(1,7))*(1-np.exp(-t*400))
def pizz(n,d=.7):t=tt(d);f=hz(n);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(7+h*3))/h for h in range(1,5))
def pad(ns,d,a=.8,rl=.8,trem=0,cut=1200):
    t=tt(d);s=sum(((f*c*t+r.random())%1*2-1) for n in ns for f in[hz(n)] for c in(.997,1,1.004))/len(ns)/3
    s=lp(s,cut)*np.clip(t/a,0,1)*np.clip((d-t)/rl,0,1)
    return s*(1-trem*.5*(1+np.sin(2*np.pi*9*t)))
def boom(d=1.6):t=tt(d);return np.sin(2*np.pi*(38*t+13*(1-np.exp(-t*9))))*np.exp(-t*3)
def nz(d):return r.standard_normal(int(sr*d))
def hit(d,a,b,q):t=tt(d);return bp(nz(d),a,b)*np.exp(-t*q)
def whoosh(d=.4):n=nz(d);return bp(n,500,4000)*np.sin(np.pi*np.arange(len(n))/len(n))**2
def beat():t=tt(.25);return np.sin(2*np.pi*52*t)*np.exp(-t*16)
def heart(a,b,s,k):
    for t in np.arange(a,b,s):add(F,t,beat(),k);add(F,t+.19,beat(),k*.6)
def pop():t=tt(.12);return np.sin(2*np.pi*(380*t+1800*t*t))*np.exp(-t*28)
def thunder():t=tt(3);return lp(nz(3),220)*np.exp(-t*1.3)*(1+.6*np.sin(t*23))*3
def step(k=1):return hit(.09,250,1800,45)*k

def tone(f,d,q):t=tt(d);return np.sin(2*np.pi*f*t)*np.exp(-t*q)
def clank(f=1900):return tone(f,.4,16)+.6*tone(f*1.47,.4,20)+.4*tone(f*2.13,.4,26)
def siren(d,lo,hi,rate,k1=.6,k2=.8):t=tt(d);f=lo+(hi-lo)*(.5+.5*np.sin(2*np.pi*rate*t-1.57));w=np.sin(2*np.pi*np.cumsum(f)/sr);return (w+.3*np.sign(w))*np.clip(t/k1,0,1)*np.clip((d-t)/k2,0,1)
def ring():t=tt(.8);return (np.sin(2*np.pi*1150*t)+np.sin(2*np.pi*1420*t))*(.5+.5*np.sign(np.sin(2*np.pi*21*t)))*np.clip((.8-t)/.15,0,1)
def tick(f=2400):return tone(f,.05,90)+.5*hit(.05,3000,9000,120)
# resumo: medo, pavor, panico
add(M,0,pad([45,46,57],2.5,.1,.3,.7,1100),.22);heart(.1,2.2,.8,.4)
add(M,2.2,pad([47,48,59],1.4,.3,.05,.7,1100),.22);n=int(sr*1.1);add(F,2.44,bp(nz(1.1),700,5000)*np.linspace(0,1,n)**3,.3)
add(F,3.54,boom(2),.95);add(M,3.54,pad([57,58,63,64,70],1.3,.005,.7,.4,4200),.6)
for i,t in enumerate(np.arange(4.58,6.3,.1875)):add(M,t,boom(.4),.42 if i%2==0 else .22);add(M,t,hit(.08,2000,9000,40),.12);add(M,t,pizz([45,45,48,45,51,45,50,48][i%8],.4),.28)
add(M,4.58,pad([57,58,64],1.8,.02,.15,.6,2500),.26)
# rebobinar
q=M[int(4.58*sr):int(6.3*sr)][::-1].copy();q=np.interp(np.linspace(0,len(q)-1,int(sr*1.2)),np.arange(len(q)),q);M[int(6.35*sr):int(7.6*sr)]*=.1;add(M,6.35,q,.8)
t=tt(1.2);add(F,6.35,bp(nz(1.2),900,5500)*(.6+.4*np.sin(2*np.pi*17*t)),.22);add(F,6.35,np.sin(2*np.pi*np.cumsum(500+1500*t)/sr)*(.5+.5*np.sign(np.sin(2*np.pi*13*t))),.05);add(F,7.5,hit(.2,200,3000,20),.6)
# antes delas: misterio; sirene: urgencia
add(M,7.7,pad([33,45,52],7,.8,.8,cut=520),.36)
for i,k in enumerate([69,76,75,72]):add(M,7.9+i*.85,piano(k),.09)
add(F,9.35,boom(1),.5);add(F,9.2,hit(.7,2500,8000,5),.25)
for i in range(6):add(F,9.3+i*.09,hit(.06,900,4000,40),.25)
add(F,10.9,siren(4.0,620,1080,.75,.7,1.2),.05);en=lp(np.sign(np.sin(2*np.pi*46*tt(3.6))),300);add(F,11.05,en*np.clip(tt(3.6)/.4,0,1)*np.clip((3.6-tt(3.6))/.8,0,1),.08)
for i,t in enumerate(np.arange(11.1,14.4,.27)):add(M,t,pizz([45,52,57,52,48,55,60,55][i%8],.4),.2);add(M,t,hit(.05,5000,12000,80),.04)
add(F,14.6,boom(1.6),.85);add(F,14.95,boom(1),.45);add(M,14.55,pad([45,52,57,60],1.4,.01,.6,cut=1800),.38)
# manha normal: leve
c=[[60,64,67],[69,72,76],[65,69,72],[67,71,74]];k=0
for t in np.arange(15.8,19.6,.27):add(M,t,pizz(c[(k//6)%4][[0,1,2,1,2,1][k%6]]+12),.14);(k%6 in(0,3)) and add(M,t,pizz(c[(k//6)%4][0]-12,1),.18);k+=1
for i in range(9):add(F,15.8+i*.12,tick(),.18)
for t in(16.4,17.0,17.5,18.6):
    d=tt(.14);add(F,t,np.sin(2*np.pi*(2700*d+4200*d*d))*np.exp(-d*22),.045);add(F,t+.17,np.sin(2*np.pi*(3100*d+3000*d*d))*np.exp(-d*24),.04)
# moradores: vira medo
add(M,19.2,pad([45,46,52],3.2,.9,.2,.5,900),.3);add(F,19.4,hit(1.6,1500,6000,1.4),.12);add(F,20.2,boom(),.75);add(M,20.2,pad([57,58,63,64],1.5,.005,1.2,.3,3300),.45)
# orelhao: desespero
for i,t in enumerate(np.arange(22.3,25.9,.225)):add(M,t,pizz([57,57,60,57,63,57,62,60][i%8],.35),.19);(i%4==0) and add(M,t,boom(.4),.22)
add(M,22.3,pad([45,52,57],3.7,.3,.2,.4,1200),.2);add(F,24.05,boom(1),.4)
# barranco e cara a cara: tensao
add(M,25.95,pad([45,46,57],3.9,.5,.4,.6,1000),.2);add(M,29.6,pad([46,47,58,64],2.2,.4,.2,.7,1100),.2);add(M,31.7,pad([47,48,59,65],1.8,.01,.15,.8,1600),.3)
for t in np.arange(26.1,28,.42):add(F,t,hit(.14,200,1500,24),.4);add(F,t+.07,hit(.3,2000,7000,12),.1)
add(F,28.05,hit(.12,200,1500,24),.45);heart(28.2,31.6,.85,.36);heart(31.75,33.3,.52,.5);add(F,31.7,boom(1.2),.6)
# rede: captura, silencio, viva
add(F,33.6,whoosh(.5),.8);add(F,34.06,boom(1.5),.95);add(F,34.06,hit(.5,200,3500,9),.5);add(M,34.06,pad([57,58,64],1.1,.005,.5,.4,3000),.4)
for i in range(7):add(F,34.15+i*.13,hit(.1,1800,7000,30),.18*(1-i/9))
add(F,35.6,boom(2),1);add(M,35.6,pad([56,57,63,64,70],1.1,.005,.6,.4,4200),.55)
# hospitais: fofoca sombria
for i,t in enumerate(np.arange(36.4,41.8,.225)):add(M,t,pizz([57,60,64,60,56,59,64,59][(i)%8]-(12 if i%8==0 else 0)),.14)
add(M,36.4,pad([33,45,52],5.5,.5,.5,cut=600),.24);add(F,36.4,siren(2.6,560,820,1.1,.3,1.4),.035);add(F,39.5,siren(2,560,820,1.1,.4,.8),.028);add(F,38.05,boom(.8),.6);add(F,38.05,hit(.2,300,3000,22),.35)
# corredor: pavor
add(M,41.8,pad([34,35,46],2.7,.3,.3,.5,700),.4);t=tt(2.4);add(F,41.85,(np.sign(np.sin(2*np.pi*120*t))*.5+np.sin(2*np.pi*240*t))*(.6+.4*np.sign(np.sin(2*np.pi*3.7*t))),.018);heart(41.95,44.1,.7,.4);add(F,43.05,hit(.12,2500,9000,30),.25)
for i,k in enumerate([88,87]):add(M,42.95+i*.55,piano(k),.05)
# comboio: peso militar
for i,t in enumerate(np.arange(44.3,50.95,.24)):
    add(M,t,hit(.1,1200,7000,32),[.17,.05,.09,.05,.17,.09,.09,.05][i%8]);(i%4==0) and add(M,t,boom(.5),.28)
add(M,44.3,pad([33,45,48],2.9,.3,.3,cut=600),.36);add(M,47.15,pad([34,46,47],1.95,.1,.2,.4,900),.36);heart(47.3,49,.7,.3);add(M,49.05,pad([32,44,51],2,.2,.3,cut=700),.38);add(F,50.0,boom(1),.5)
en=lp(np.sign(np.sin(2*np.pi*(31*T+.6*np.sin(T*2)))),260);F[:N]+=en*.07*np.clip((T-44.2)/.5,0,1)*np.clip((51.1-T)/.4,0,1)
# negou / oficina
add(F,51.07,boom(1),.7);add(M,51.05,pad([40,47,52],1.9,.02,.3,cut=900),.3);add(F,52.1,boom(.8),.75);add(F,52.1,hit(.2,300,3000,22),.4)
for t in(51.25,51.9,52.5):add(F,t,hit(.05,2500,9000,70),.35);add(F,t+.07,hit(.05,3500,9000,70),.2)
k=0
for t in np.arange(52.95,56.1,.27):add(M,t,pizz([48,60,64,60,43,59,65,59][k%8]+(0 if k%4==0 else 12)),.15);k+=1
for t in np.arange(53.1,55,.449*2):add(F,t,clank(),.07);add(F,t+.22,clank(1500),.045)
# ligacao: suspense
for t in np.arange(56.52,58,.8696):add(F,t,ring(),.1)
add(F,58.1,hit(.09,400,3000,40),.6);add(M,56.2,pad([45,52,53],4,.8,.4,.2,700),.24);add(M,60,pad([45,46,53],3.6,.5,.3,.4,850),.24)
for t in np.arange(58.4,63.4,.5):add(F,t,tick(1900),.07)
add(F,62.1,boom(1.2),.6);add(M,62.1,pad([58,59,65],1.4,.02,.8,.3,2200),.25)
# espera: vazio
for i,t in enumerate(np.arange(63.6,66.1,.5)):add(F,t,tick(2400 if i%2 else 2000),.2)
for t,k in[(63.65,76),(64.3,72),(65.0,69),(65.6,64)]:add(M,t,piano(k,3.5),.13)
# policial: misterio e luto
add(M,66.2,pad([33,45,48],4,.5,.6,cut=560),.3);add(F,68.35,boom(1),.4);heart(68.6,69.9,.9,.28)
for i,(cc,t) in enumerate(zip([[57,60,64],[53,57,60],[52,56,59]],[69.95,71.25,72.5])):
    add(M,t,pad([cc[0]-12]+cc,1.6,.3,.5,cut=750),.2);add(M,t,piano(cc[0]-12,3.5),.15)
    for j,o in enumerate([0,1,2]):add(M,t+j*.42,piano(cc[o]+12,3),.12)
for i,k in enumerate([76,74,72,71]):add(M,66.5+i*.85,piano(k),.08)
add(F,71.6,hit(.5,1500,7000,7),.12);add(F,72.88,boom(1.4),.7)
# pergunta
add(M,73.95,pad([33,45,52],6.3,.5,1.2,cut=600),.36)
for t,k in[(74.1,69),(75.2,72),(76.2,76),(77.2,75),(78.4,69),(79,81)]:add(M,t,piano(k),.1)
t=tt(6);f=440*2**(np.interp(t,[0,1.2,2.4,3.6,4.8,6],[0,3,7,6,0,0])/12);add(M,74.1,np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*t)))/sr)*np.clip(t,0,1)*np.clip(6-t,0,1),.035);heart(74.2,78.5,.9,.36)
# ambiente
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)
F[:N]+=lp(w,500)[:N]*.045*(.6+.4*np.sin(T*.7))+bp(w,1500,7000)[:N]*(.02*e(0,6.3)+.014*e(14.5,15.7,.1)+.026*e(36.4,41.8)+.04*e(44.3,51)+.03*e(66.2,69.95)+.01*e(69.95,73.9)+.018*e(73.95,80))
for t,k in[(37.35,.5),(45.5,.45),(67.3,.4)]:add(F,t,thunder(),k)
for t in np.arange(4.6,6.3,.105):add(F,t,step(),.3)
for t in(16.35,37.5,49.95,61.05,74.2,75.88,77.45,78.75):add(F,t,pop(),.2)
for t in(11.0,17.45,39.75,52.75):add(F,t,whoosh(.34),.42)
for t in(15.55,22.05,29.5,36.15,41.65,56,63.35,66,73.75):add(F,t,whoosh(.45),.22)
ir=nz(1.8)*np.exp(-tt(1.8)*3.2);ir2=nz(1.8)*np.exp(-tt(1.8)*3.2)
def wet(i):
    i=lp(i,4500);w=fftconvolve(M,i)[:N];return w/np.sqrt(np.sum(i**2))*.35
duck=1-.62*np.clip(lp(np.abs(v),4)/.06,0,1)
lv=np.sqrt(np.clip(lp(v**2,1.2),1e-9,None));gn=np.clip((.11/np.maximum(lv,.02))**.65,.6,2.6);v=v*gn
vv=v/np.sqrt(np.mean(v[np.abs(v)>.01]**2))*.17
ch_=[]
for i in(ir,ir2):
    o=vv+duck*((M[:N]+wet(i))*.62+F[:N]*.6);ch_.append(np.tanh(o*np.clip((D-T)/.45,0,1)))
bed=duck*(M[:N]*.62+F[:N]*.6)
for a in range(0,80,4):
    s=slice(a*sr,(a+4)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
wavfile.write('raw3.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
