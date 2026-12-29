import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=143.4;N=int(sr*D);r=np.random.default_rng(7);T=np.arange(N)/sr
x=np.load('../p3/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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

def P_(seq,k=.11,d=3):
    for t,n in seq:add(M,t,piano(n,d),k)
def bell():return sum(tone(196*h,4,.9+h*.35)/(i+1) for i,h in enumerate((1,2,2.4,3,4.2)))
def beep(f=980):t=tt(.13);return np.sin(2*np.pi*f*t)*np.clip(t/.005,0,1)*np.clip((.13-t)/.02,0,1)
def paperS(k=1):return hit(.22,1800,8000,16)*k
def arp(a,b,st,ns,k,bs=0):
    for i,t in enumerate(np.arange(a,b,st)):add(M,t,pizz(ns[i%len(ns)],.45),k);bs and i%bs==0 and add(M,t,boom(.4),.2)
# resumo
add(M,0,pad([45,46,57],1.7,.05,.2,.7,1100),.24);heart(.05,1.5,.5,.45);add(F,1.55,boom(1.2),.9);add(F,1.55,whoosh(.3),.5);add(M,1.55,pad([57,58,64],1.8,.02,.3,.5,2500),.32)
add(F,3.4,boom(1.8),1);add(M,3.4,pad([56,57,63,64,70],.9,.005,.4,.4,4200),.55);add(M,4.2,pad([33,45,48],4.4,.3,.3,.2,600),.36);heart(4.4,8.4,.8,.4);P_([(4.4,76),(5.4,75),(6.4,72),(7.4,71)],.09);add(F,7.0,boom(1.4),.7)
# rebobinar
q=M[int(5*sr):int(8.5*sr)][::-1].copy();q=np.interp(np.linspace(0,len(q)-1,int(sr*1.05)),np.arange(len(q)),q);M[int(8.62*sr):int(9.7*sr)]*=.1;add(M,8.65,q,.8);t=tt(1.05);add(F,8.65,bp(nz(1.05),900,5500)*(.6+.4*np.sin(2*np.pi*17*t)),.22);add(F,8.65,np.sin(2*np.pi*np.cumsum(500+1700*t)/sr)*(.5+.5*np.sign(np.sin(2*np.pi*13*t))),.05);add(F,9.68,hit(.2,200,3000,20),.6)
# hospital
add(M,9.75,pad([33,45,52],3.9,.5,.2,cut=560),.34);[add(F,t,step(),.4) for t in np.arange(9.9,12.8,.6)];[add(F,t,beep(),.05) for t in(10.3,11.2,12.1,13.0)]
add(F,13.65,hit(.3,120,1500,14),.7);[add(F,t,hit(.12,900,5000,40),.4) or add(F,t,boom(.5),.4) for t in(13.95,14.25,14.55)];add(F,14.55,boom(2),.9);t=tt(.85);add(F,14.5,np.sin(2*np.pi*980*t)*np.clip((.85-t)/.4,0,1),.045)
# titulo
add(F,15.42,thunder(),.55);add(F,15.55,boom(1.5),.8);add(M,15.5,pad([33,45,52,57],1.9,.02,.5,cut=1300),.4);P_([(15.55,69),(16.0,76),(16.5,75)],.11)
# farda: quem ele era
add(M,17.25,pad([41,53,57,60],2.7,.5,.5,cut=700),.24);P_([(17.35,72),(17.9,69),(18.45,65),(19,64)],.13)
for i in range(13):add(F,19.95+1.95*(i/12)**.8,hit(.09,900,6000,40),.35)
add(M,19.8,pad([45,52,53],2.2,.6,.1,.4,1100),.24);add(F,21.92,boom(1.4),.85);t=tt(.55);add(F,22.2,bp(nz(.55),2000,7000)*(.6+.4*np.sin(2*np.pi*11*t)),.14)
# lembranca e terreno
add(M,23.4,pad([45,46,57],2.6,.3,.4,.4,1000),.24);P_([(23.5,81),(24.1,80),(24.7,81),(25.3,77)],.07);add(M,26,pad([33,45,51],3.6,.5,.5,.2,650),.32);[add(F,t,hit(.16,400,3500,20),.28) for t in np.arange(26.1,27.6,.42)];P_([(27.9,68),(28.5,69),(29,63)],.09);add(F,28.35,pop(),.2)
# cheiro
add(M,29.6,pad([46,47,58],2.7,.4,.2,.8,1000),.3);add(F,30.85,whoosh(.5),.5);heart(30.8,32.3,.6,.35)
t=tt(4);add(M,32.3,np.sin(2*np.pi*np.cumsum(330+40*np.sin(2*np.pi*.31*t)+4*np.sin(2*np.pi*5*t))/sr)*np.clip(t,0,1)*np.clip(4-t,0,1),.045);add(M,32.3,pad([34,46,52],4.1,.6,.4,.4,750),.32);add(F,32.3,bp(nz(4),300,1400)*np.sin(np.pi*tt(4)/4),.12);add(F,34.06,boom(1),.75);add(F,35.1,boom(.9),.55);add(F,35.1,pop(),.25)
# pegadas
add(M,36.4,pad([33,34,45],2.9,.5,.2,.5,700),.36);heart(36.5,38.2,.8,.35);P_([(36.7,75),(37.5,76)],.07);add(F,38.38,boom(1.6),1);add(M,38.38,pad([57,58,64,70],1,.005,.6,.4,3600),.45)
# tempestade
add(M,39.25,pad([33,40,45,51],5.9,.6,.5,.3,900),.36);arp(39.4,45,.225,[45,45,52,45,53,45,52,51],.18,4)
add(F,40.95,thunder(),.7);add(F,43.02,thunder(),.55)
t=tt(9.2);hs=np.zeros(len(t));ix=r.integers(0,len(t)-3000,620);kk=tone(2600,.06,70)+hit(.06,1800,8000,80)[:int(sr*.06)]
for i in ix:hs[i:i+len(kk)]+=kk*r.uniform(.15,.7)
add(F,41.5,hs*np.clip(t/.4,0,1)*np.interp(t,[0,3.4,3.8,9.2],[1,1,.35,.12]),.12)
add(F,42.62,bp(nz(.5),200,2500)*np.exp(-tt(.5)*4)*(1+np.sign(np.sin(2*np.pi*19*tt(.5)))),.35);add(F,43.12,boom(1.4),1);add(F,43.12,hit(.6,150,2500,7),.7)
for i in range(7):add(F,43.77+i*.17,hit(.07,500,3000,50),.35);add(F,43.77+i*.17,tone(420-i*40,.15,22),.12)
t=tt(1);add(F,44.0,np.sin(2*np.pi*np.cumsum(110*np.exp(-t*1.7))/sr)*(1-t),.3)
# carro
en=lp(np.sign(np.sin(2*np.pi*(36*T+.6*np.sin(T*2)))),240);F[:N]+=en*.08*np.clip((T-45.1)/.4,0,1)*np.clip((50.45-T)/.4,0,1);[add(F,t,hit(.35,250,1200,7),.13) for t in np.arange(45.4,50.2,.785)]
add(M,45.1,pad([33,45,48],5.3,.4,.4,cut=620),.34);arp(45.2,50.2,.3,[45,57,60,57,44,56,59,56],.15);add(F,48.2,whoosh(.4),.4);add(F,48.8,boom(1),.6);add(F,48.8,pop(),.2)
# casa: urgencia
add(F,50.62,hit(.3,150,1800,12),.6);[add(F,t,step(),.4) for t in np.arange(50.7,51.7,.26)];[add(F,t,tone(1300+200*(i%3),.08,45),.07) for i,t in enumerate(np.arange(51.6,53.8,.31))];add(F,52.8,whoosh(.45),.45);[add(F,t,step(),.45) for t in np.arange(53.9,54.7,.22)];add(F,54.72,hit(.3,120,1500,12),.8)
arp(50.6,54.8,.25,[45,48,52,48,45,47,53,47],.16,8);add(M,50.5,pad([33,45,52],4.5,.4,.3,.2,700),.24);[add(F,t,tick(2000),.1) for t in np.arange(50.6,54.9,.5)]
# esposa: aperto
add(M,54.9,pad([41,53,56,60],3.7,.7,.5,cut=680),.28);P_([(55.1,68),(55.65,72),(56.2,75),(56.75,72),(57.3,68)],.12);F[:N]+=en*.05*np.exp(-((T-57)/.8)**2);add(F,57.46,boom(1.3),.85);add(M,57.46,pad([57,58,64],1,.01,.5,.4,2600),.3)
# segunda criatura
add(M,58.5,pad([34,35,46],3.3,.6,.05,.6,800),.4);heart(58.7,61.5,.75,.42);n=int(sr*1.2);add(F,60.5,bp(nz(1.2),700,5000)*np.linspace(0,1,n)**3,.3);add(F,61.76,boom(2),1);add(M,61.76,pad([56,57,63,64,70],1.6,.005,.9,.5,4200),.6);[add(F,t,whoosh(.35),.12) for t in np.arange(58.9,63.2,.785)]
# morador
arp(63.5,65.8,.225,[57,60,64,60,56,59,64,59],.13);add(M,63.4,pad([33,45,51],2.6,.4,.1,.4,650),.3);n=int(sr*.8);add(F,65.15,bp(nz(.8),600,4000)*np.linspace(0,1,n)**2,.22);add(F,65.95,boom(1.7),1);add(M,65.95,pad([57,58,64,69],1,.005,.4,.5,3500),.5)
# negou x familia
for i in range(6):add(F,67.05+i*.16,paperS(),.25)
add(F,67.6,boom(.9),.9);add(F,67.6,hit(.2,300,3000,22),.5);add(M,67.0,pad([40,47,52],3.2,.3,.3,cut=900),.28);arp(68.1,70.1,.25,[52,59,64,59],.13);add(F,68.25,pop(),.2);add(F,70.2,whoosh(.45),.55)
[add(F,t,tick(2500 if i%2 else 2050),.24) for i,t in enumerate(np.arange(70.4,73.2,.2))];add(M,70.3,pad([38,50,53,57],3.1,.4,.4,.2,800),.3);P_([(70.4,69),(71.1,74),(71.8,77)],.09);add(F,72.6,bell()[:int(sr*1.2)]*np.linspace(1,0,int(sr*1.2)),.12)
# tv
add(M,73.38,pad([33,45,52],5.3,.7,.5,cut=520),.36);t=tt(4.5);add(F,73.5,np.sin(2*np.pi*np.cumsum(620+260*np.sin(2*np.pi*.8*t))/sr)*np.clip(t*2,0,1),.03);add(F,73.5,bp(nz(4.5),2500,8000),.025);P_([(73.6,69),(74.6,68)],.1)
add(F,78,hit(.08,500,5000,60),.9);t=tt(.5);add(F,78,np.sin(2*np.pi*np.cumsum(2800*np.exp(-t*9))/sr)*np.exp(-t*8),.18);add(F,78.02,boom(1),.5)
# ponto de taxi
add(M,78.7,pad([45,52,57,60],4.8,.5,.5,cut=900),.2);arp(78.9,83.3,.33,[57,64,69,64,56,64,68,64],.13);[add(F,t,np.sin(2*np.pi*(2700*tt(.14)+4200*tt(.14)**2))*np.exp(-tt(.14)*22),.035) for t in(79,79.25,80.3,81.6)];add(F,80.5,whoosh(.5),.5);add(F,80.6,hit(.4,400,2500,10),.2);add(F,81.0,hit(.3,150,900,14),.12)
# carocho e cirurgia
add(M,83.5,pad([33,34,45],3.8,.5,.3,.4,650),.34);[add(F,t,tone(1500,.1,38),.1) for t in np.arange(83.8,87,.77)];add(F,85.36,boom(1.2),.85);heart(85.4,87.1,.6,.4)
[add(F,t,beep(),.055) for t in np.arange(87.3,88.6,.55)];add(F,87.2,hit(.1,1000,6000,40),.4);add(M,87.15,pad([45,52,57],1.5,.2,.3,cut=1000),.22);add(F,87.9,clank(3100),.05)
# dor, febre, internado
arp(88.6,92.5,.2,[45,46,45,51,45,46,45,52],.2,4);add(M,88.6,pad([45,46,57],3.9,.2,.2,.7,1300),.3);add(F,89.55,boom(1),.8);t=tt(3.8);add(F,88.6,bp(nz(3.8),150,900)*(.6+.4*np.sin(2*np.pi*7*t)),.2);t=tt(.9);add(F,90.4,np.sin(2*np.pi*np.cumsum(300+700*t)/sr)*np.clip(t*5,0,1)*(1-t/.9),.06);add(F,91.45,hit(.4,120,2500,9),.8);add(F,91.45,boom(1.2),.7)
# antibioticos
add(M,92.5,pad([41,53,57],2.2,.3,.4,cut=800),.24);[add(F,t,beep(),.05) for t in np.arange(92.7,94.4,.8)];[add(F,t,tone(1700,.08,45),.08) for t in np.arange(92.9,94.3,.31)];add(F,94.35,whoosh(.55),.5);[add(F,94.6+i*.09,pop(),.06+.004*i) for i in range(17)];add(M,94.6,pad([45,46,58,64],1.55,1.2,.05,.6,1800),.36);add(F,96.11,boom(1.6),1);add(F,96.11,hit(.3,200,3000,14),.6)
# defesa cai
add(M,97.2,pad([33,45,48,51],4.3,.5,.6,.2,760),.36);[add(F,97.6+i*.088,tone(2400-i*55,.25,14),.05) for i in range(22)];t=tt(2.4);add(M,97.5,np.sin(2*np.pi*np.cumsum(440-110*t)/sr)*np.clip(t*3,0,1)*np.clip((2.4-t)*2,0,1),.05);add(F,99.95,boom(1.3),.7);heart(98,101.2,1,.35)
# 15 de fevereiro: silencio
P_([(101.65,69),(102.5,64),(103.3,60),(104.1,57),(105.0,64)],.15,4);add(M,101.6,pad([45,57,60],4.6,1.2,1,cut=520),.2);add(F,105.5,hit(.7,900,4500,6),.12);P_([(105.7,45),(105.7,57)],.16,5)
# luto
add(F,106.45,bell(),.13);add(F,108.6,bell(),.1);add(M,106.4,pad([41,53,57,60],2,.6,.5,cut=700),.24);add(M,108.2,pad([40,52,56,59],2.2,.5,.6,cut=700),.24);P_([(106.8,72),(107.5,69),(108.3,71),(109.2,68)],.11,4)
# laudo
add(M,110.2,pad([33,45,51],3.1,.4,.3,.2,650),.32);[add(F,110.3+i*.1,hit(.08,2500,8000,45),.12) for i in range(10)];add(F,111.6,boom(1.5),1);add(F,111.6,hit(.2,300,3000,22),.5)
[add(F,113.4+i*.075,tick(),.12) for i in range(24)];add(M,113.25,pad([45,52,56],2.7,.5,.1,.3,900),.26);P_([(113.5,76),(114.4,75),(115.2,71)],.08);add(F,115.95,boom(1.7),.95);add(M,115.95,pad([56,57,63],1.6,.01,.9,.4,2600),.36)
# demora, conta, pagina
[add(F,117.8+i*.15,paperS(),.3) for i in range(12)];arp(117.7,124.4,.25,[45,57,52,57,44,56,52,56],.14);add(M,117.6,pad([33,45,52],6.8,.5,.5,cut=600),.24);add(F,119.7,whoosh(.4),.4);add(F,120.65,boom(1),.85);add(F,120.65,hit(.2,300,3000,22),.45);[add(F,121+i*.11,tone(3000+300*(i%3),.2,22),.06) for i in range(5)];add(F,122.05,whoosh(.4),.4);[add(F,122.25+i*.2,paperS(),.35) for i in(0,1,3)];add(F,123.22,boom(1.1),.75)
# sem prova
add(M,124.5,pad([33,45,52],4.8,.8,.6,cut=560),.36);P_([(124.7,69),(125.6,72),(126.5,76),(127.4,75)],.11);heart(124.8,128,.95,.3);add(F,128.05,boom(1.4),.85);add(M,128.05,pad([57,58,64],1.2,.01,.7,.4,2400),.3)
# exercito
for i,t in enumerate(np.arange(129.45,133.3,.24)):
    add(M,t,hit(.1,1200,7000,32),[.17,.05,.09,.05,.17,.09,.09,.05][i%8]);(i%4==0) and add(M,t,boom(.5),.3)
add(M,129.4,pad([33,45,48],4,.3,.1,cut=700),.32);[add(F,130.65+i*.24,paperS(),.4) for i in range(5)];add(F,133.58,boom(1.8),1.05);add(F,133.58,hit(.3,150,2500,14),.8);add(F,134.98,boom(1.4),.9);add(F,134.98,hit(.2,300,3000,22),.5);add(M,134.98,pad([45,52,57,60],1.6,.01,.6,cut=1800),.36)
# pergunta
add(M,136.75,pad([33,45,52],6.6,.6,1.2,.15,620),.36);P_([(136.9,69),(137.9,72),(138.8,76),(139.6,75),(140.5,69),(141.4,80),(142.2,81)],.1)
t=tt(5.8);f=440*2**(np.interp(t,[0,1.2,2.4,3.6,4.8,5.8],[0,3,7,6,0,0])/12);add(M,137,np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*t)))/sr)*np.clip(t,0,1)*np.clip(5.8-t,0,1),.035);heart(137,142,.9,.36);add(F,139.4,bp(nz(3.4),300,1300)*np.sin(np.pi*tt(3.4)/3.4),.12);add(F,141.3,boom(1.7),1);add(M,141.3,pad([57,58,64],1.6,.01,1,.4,3000),.34);[add(F,t,pop(),.22) for t in(137.98,139.38,142.18)]
# ambiente
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)
F[:N]+=lp(w,500)[:N]*.04*(.6+.4*np.sin(T*.7))+bp(w,1500,7000)[:N]*(.016*e(0,1.5)+.03*e(4.2,8.6)+.034*e(15.4,17.2)+.035*e(39.6,41.5)+.055*e(41.4,45.1)+.05*e(45.1,50.5)+.018*e(50.4,54.9)+.035*e(54.9,58.5)+.035*e(58.5,63.4)+.012*e(101.4,105.6,1)+.016*e(136.7,143.2))
for t in(17.25,29.4,36.3,45,54.85,66.85,83.4,88.5,117.5,129.3):add(F,t,whoosh(.42),.26)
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
for a in range(0,140,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
wavfile.write('raw4.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
