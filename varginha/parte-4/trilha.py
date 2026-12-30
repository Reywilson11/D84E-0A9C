import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=155.4;N=int(sr*D);r=np.random.default_rng(7);T=np.arange(N)/sr
x=np.load('../p4/voz2.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
R_=r.random

def drone(a,d,ns,k,c=620,tr=.2):add(M,a,pad(ns,d,min(.7,d/4),min(.6,d/4),tr,c),k)
def imp(t,k=1):add(F,t,boom(1.6),k);add(F,t,hit(.25,200,3000,18),k*.5)
def sting(t,d=1.4,k=.42):add(M,t,pad([57,58,64,70],d,.005,d*.6,.4,3400),k)
def rise(t,d,k=.25):n=int(sr*d);add(F,t,bp(nz(d),600,5000)[:n]*np.linspace(0,1,n)**2.4,k)
def music(t0,seq,k,d=2.5):P_([(t0+a,n) for a,n in seq],k,d)
# resumo
drone(0,2.6,[33,45,46],.38,700,.4);heart(.1,2.4,.55,.45);rise(1.7,.8);imp(2.52,1);sting(2.52,1.1,.5)
P_([(3.85,69),(3.85,57),(4.5,64)],.15,3);add(F,4.2,hit(.6,900,4500,6),.1)
drone(5.1,3.1,[33,45,52],.34,800);[add(F,5.2+i*.24,paperS(),.28) for i in range(5)];imp(7.02,1.05);sting(7.02,1.1,.4)
q=M[int(5*sr):int(8*sr)][::-1].copy();q=np.interp(np.linspace(0,len(q)-1,int(sr*1.05)),np.arange(len(q)),q);M[int(8.15*sr):int(9.3*sr)]*=.1;add(M,8.18,q,.8);t=tt(1.05);add(F,8.18,bp(nz(1.05),900,5500)*(.6+.4*np.sin(2*np.pi*17*t)),.2);add(F,8.18,np.sin(2*np.pi*np.cumsum(500+1700*t)/sr)*(.5+.5*np.sign(np.sin(2*np.pi*13*t))),.045);add(F,9.26,hit(.2,200,3000,20),.6)
# 5 torre: curiosidade acelerando
ts=9.4;gap=.34
while ts<14.7:add(F,ts,paperS(),.24+.06*R_());ts+=gap;gap=max(.085,gap*.94)
arp(9.5,14.8,.22,[45,52,57,60,64,60,57,52],.15,8);drone(9.3,5.6,[33,45,52],.28,700);add(F,10.65,pop(),.25)
# 6 queda e silencio
add(F,14.9,hit(1.3,150,2600,3),.5);add(F,14.9,boom(1.5),.8);[add(F,14.95+i*.07,paperS(),.25) for i in range(12)];drone(15.6,2.3,[33,45,51],.24,520);P_([(16.2,76),(16.95,75)],.1);add(F,17.0,pop(),.18);rise(17.3,.7,.3)
# 7 titulo
add(F,18.02,thunder(),.5);imp(18.15,1.05);drone(18.05,1.9,[33,45,52,57],.44,1300);P_([(18.15,69),(18.6,76),(19.1,75)],.12);sting(18.55,1,.24)
# 8 imprensa
arp(19.8,25.8,.2,[45,57,52,57,48,60,55,60],.17,4);[add(F,t,tick(1700+300*(i%3)),.12) for i,t in enumerate(np.arange(19.8,22,.13))];add(F,20.25,whoosh(.45),.5);drone(19.8,6,[45,52,57],.2,900);[add(F,t,paperS(),.25) for t in(22.2,23.6,24.9)]
# 9 aberto
drone(25.85,2.1,[33,45,48],.34,700);[add(M,t,boom(.5),.32) for t in(25.95,26.25,26.55)];imp(27.05,1.15);add(F,27.05,tone(180,.3,14),.3)
# 10 interrogatorio
drone(27.85,3.2,[33,34,45],.34,600,.4);[add(F,t,tick(2300 if i%2 else 1900),.2) for i,t in enumerate(np.arange(27.95,31,.25))];[add(F,t,hit(.1,400,3000,30),.5) for t in(27.9,28.9,29.6)];t=tt(3.1);add(F,27.9,bp(nz(3.1),300,900)*(.6+.4*np.sin(2*np.pi*3*t)),.05)
# 11 caminhoes
en=lp(np.sign(np.sin(2*np.pi*(34*T+.6*np.sin(T*2)))),240);F[:N]+=en*.07*np.clip((T-31.1)/.3,0,1)*np.clip((33.5-T)/.4,0,1);arp(31.1,33.4,.2,[52,59,57,59],.14,4);[add(F,t,tick(2600),.12) for t in(31.4,31.8,32.2,32.6)];add(F,32.6,pop(),.25)
# 12 gaveta
add(F,33.5,hit(.4,200,2000,8),.45);[add(F,33.6+i*.245,paperS(),.4) for i in range(9)];drone(33.45,4.2,[33,45,51],.32,650);arp(33.6,35.8,.245,[45,52,57,52],.14);add(F,35.8,pop(),.2);imp(36.65,1.05)
# 13 14 revelacao
drone(37.65,6,[33,34,45],.38,650,.4);heart(37.8,43.2,.8,.42);P_([(38.0,75),(38.8,76),(39.4,75),(40.2,70),(41.2,69),(42.2,68)],.08);rise(42.2,1.1,.32);imp(43.6,1.15);add(M,43.6,pad([45,52,57,60],1.6,.05,.9,0,1500),.36)
# 15 ternura
def gt(n):return pizz(n,1.4)
for i,t in enumerate(np.arange(44.7,49.8,.31)):add(M,t,gt([53,60,65,69,64,60,52,59,64,67,64,59,50,57,62,65,62,57][i%18]),.17)
add(M,44.6,pad([53,57,60,64],5.4,1,.6,0,900),.17);[add(F,t,np.sin(2*np.pi*(2700*tt(.14)+4200*tt(.14)**2))*np.exp(-tt(.14)*22),.035) for t in(44.9,45.15,46.8,48.3)]
# 16 duvida
drone(49.95,3.7,[33,45,51],.34,700,.3);P_([(50.1,68),(51,69),(51.9,63)],.09);add(F,50.15,boom(1),.8);add(F,51.9,pop(),.3);add(F,51.9,boom(1),.5)
# 17 liliane: quase sem musica, depois cresce
add(M,53.6,pad([45,52],2.6,.6,.4,0,420),.18);heart(53.8,56.2,.7,.4);imp(56.4,.95);add(M,56.4,pad([41,53,57,60,64],2.9,.05,.9,.1,1700),.4);P_([(56.4,69),(56.9,72),(57.5,76),(58.3,77)],.13)
# 18 cochichos
drone(59.3,8.4,[33,45,46],.3,650,.3);arp(59.5,67.4,.4,[57,60,63,60,56,59,62,59],.11);t=tt(5)
for k in range(9):
    d=.5;a=62.4+k*.55;s_=bp(nz(d),1800,5200)*np.abs(np.sin(2*np.pi*(5+k%3)*tt(d)))*np.sin(np.pi*tt(d)/d);add(F,a,s_,.09)
[add(F,62.5+i*.55,pop(),.24) for i in range(5)];add(F,64.75,boom(1.1),.6)
# 19 fio
drone(67.75,4,[33,45,51],.32,750,.3);[add(M,t,pizz(n,.5),.17) for t,n in zip(np.arange(67.9,70.2,.29),[45,52,57,52,44,51,56,51])];t=tt(2.3);add(F,68,np.sin(2*np.pi*np.cumsum(180+90*t)/sr)*np.sign(np.sin(2*np.pi*31*t))*np.linspace(0,1,len(t)),.03);add(F,70.32,tone(520,.5,8)+tone(790,.5,11),.3);add(F,70.32,hit(.1,900,7000,40),.7);add(F,70.75,boom(1),.6);add(F,71.1,hit(.3,150,1800,10),.4)
# 20 arquivado: fim falso
drone(71.8,3.1,[33,45,52],.3,620);imp(73.68,1.15);add(F,73.68,tone(150,.4,10),.45);add(F,73.98,tone(150,.3,14),.25);imp(75.23,.95);add(F,75.8,hit(.7,150,1200,3)*np.linspace(.3,1,int(sr*.7)),.35);imp(76.42,1.1);add(F,76.42,clank(420),.12)
# 21 reabre
t=tt(1.2);add(F,77.75,np.sin(2*np.pi*np.cumsum(260+130*np.sin(2*np.pi*1.1*t)+30*np.sin(2*np.pi*23*t))/sr)*np.sin(np.pi*t/1.2),.09);drone(77.6,4.2,[33,45,52,57],.4,1100);rise(77.9,1.6,.24);[add(F,77.95+i*.075,tick(),.11) for i in range(20)];imp(79.55,.9);add(M,79.55,pad([45,57,60,64],2.2,.1,1.1,0,1900),.34);P_([(79.6,69),(80.1,72),(80.6,76),(81.1,81)],.12)
# 22 estudio
drone(81.75,5.1,[33,45,46],.32,600,.25);add(F,82.42,hit(.12,700,7000,38),1);F[:N]+=np.sin(2*np.pi*120*T)*.012*np.clip((T-81.9)/.3,0,1)*np.clip((86.8-T)/.3,0,1);P_([(83.2,69),(84.2,68),(85.2,63)],.09);[add(F,t,tick(2100),.08) for t in np.arange(82.8,86.8,.5)]
# 23 vergonha
P_([(87.0,57),(88.55,60),(89.6,56),(90.2,52)],.13,3.5);drone(86.85,3.9,[33,45],.2,400,0);add(F,88.5,boom(1.2),.7)
# 24 dinheiro
arp(90.8,94.6,.25,[45,51,57,51,44,50,56,50],.15,4);[add(F,91.9+i*.09,tone(3000+400*(i%3),.22,20),.06) for i in range(9)];add(F,91.85,whoosh(.45),.5);drone(90.75,5.2,[33,45,51],.28,700);imp(94.55,1);add(F,94.55,hit(.15,300,3500,25),.4)
# 25 luzes apagando
drone(96,7.5,[41,53,57,60],.24,700,0);P_([(96.1,72),(96.9,69),(97.7,65),(98.6,64),(99.4,60),(100.3,57),(101.6,52)],.12,3.2);[add(F,a,hit(.07,900,6000,60),.7) or add(F,a,boom(.7),.35) for a in(98.1,98.9,99.7,100.5,101.3)]
# 26 virada
[add(F,a,hit(.05,1500,8000,70),.3) for a in(103.65,103.95,104.2,104.5)];F[:N]+=np.sin(2*np.pi*120*T)*.018*np.clip((T-103.6)/.3,0,1)*np.clip((106.8-T)/.4,0,1);add(F,104.55,boom(1.6),.9);drone(104.5,2.5,[33,45,52],.4,900);[add(M,t,boom(.6),.45) for t in(105.2,105.7,106.2)]
# 27 corredor
drone(106.85,6.9,[33,34,45],.38,700,.5);heart(107,113.5,.7,.42);imp(109.1,1);sting(109.1,1.4,.42);[add(F,t,step(),.45) for t in(110.9,111.15,111.4)];P_([(107.4,70),(108.2,69),(111.5,68),(112.5,69)],.08)
# 28 tema das meninas
add(M,113.75,pad([53,57,60,64],2.4,.6,.5,0,1500),.32);add(M,115.8,pad([48,55,60,64],1.5,.3,.4,0,1500),.32);add(M,117,pad([45,52,57,60,64],1.7,.2,.7,0,2000),.38);P_([(113.9,72),(114.4,76),(114.9,79),(115.4,76),(115.9,72),(116.4,76),(117.0,81),(117.6,79)],.15,3);[add(F,t,tick(2000),.07) for t in np.arange(115.1,116.7,.13)];add(F,117.0,boom(1.4),.7)
# 29 a foto
drone(118.3,3.3,[41,53,57],.24,650,0);P_([(118.5,69),(119.3,65),(120.1,64),(121.0,65)],.11);add(F,121.45,hit(.06,1500,8000,60),.5);add(M,121.5,pad([45,52,57,60,64,69],2.9,.4,.9,0,2200),.4);P_([(121.6,76),(122.1,77),(122.6,81),(123.2,84)],.14,3)
# 30 sem prova
[imp(a,1.1) for a in(125.2,126.9,128.6)];[add(F,a,whoosh(.25),.4) for a in(124.25,126.0,127.7)];[add(M,t,boom(.35),.25) for t in np.arange(124.3,129.3,.425)];drone(124.2,5.3,[33,40,45],.26,650)
# 31 correm
arp(129.5,133.2,.17,[45,45,52,45,53,45,51,45],.2,4);drone(129.5,4.6,[33,45,46],.32,900,.5);[add(F,t,step(),.3) for t in np.arange(129.6,133.2,.17)];add(F,132.6,boom(1.8),1);sting(132.6,1.4,.4)
# 32 festa
for i,t in enumerate(np.arange(134.2,138.5,.2)):add(M,t,pizz([60,67,64,67,65,69,72,69,59,67,62,67,60,64,67,72][i%16],.5),.24);(i%2==0) and add(M,t,boom(.3),.3);(i%2) and add(M,t,hit(.06,3000,9000,60),.12)
add(M,134.1,pad([60,64,67],4.5,.2,.5,0,1700),.18);[add(F,a,boom(.9),.35) or add(F,a+.05,hit(.7,1500,8000,6),.12) for a in(134.6,135.9,137.2)];[add(F,a,hit(.05,2500,9000,60),.35) for a in(135.4,136.9)]
# 33 rio
drone(138.6,5.3,[31,43,50],.44,560,.2);t=tt(5);f=440*2**(np.interp(t,[0,1.6,3,5],[-5,2,1,3])/12);add(M,138.7,np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5*t)))/sr)*np.clip(t,0,1)*np.clip(5-t,0,1),.05)
for i in range(16):add(F,138.8+i*.31+.1*R_(),tone(2900+500*R_(),.09,35),.035)
for i in range(7):t=tt(.16);add(F,139+i*.7,np.sin(2*np.pi*170*t)*np.sign(np.sin(2*np.pi*34*t))*np.sin(np.pi*t/.16),.06)
[add(F,a,hit(.06,1500,8000,50),.7) for a in(142.42,143.04,143.66)]
# 34 prato
drone(143.85,5.6,[33,45,51],.4,800,.3);arp(144,146.5,.25,[45,52,57,51],.15,4);rise(145.7,1,.3);imp(146.75,1.25);sting(146.75,1.8,.5);P_([(148.2,76),(148.8,75)],.1)
# 35 pergunta
add(M,149.45,pad([33,45,52],5.7,.6,1.2,.15,640),.38);P_([(149.6,69),(150.4,72),(151.2,76),(152,75),(152.9,69),(153.7,80),(154.3,81)],.1);heart(149.6,154.6,.9,.36);add(F,150.45,boom(1.6),.85);[add(F,a,pop(),.24) for a in(152.2,153.2,154.05)];t=tt(5);f=440*2**(np.interp(t,[0,1.2,2.4,3.6,5],[0,3,7,6,0])/12);add(M,149.8,np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*t)))/sr)*np.clip(t,0,1)*np.clip(5-t,0,1),.035)
# ambiente
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)
F[:N]+=lp(w,500)[:N]*.035*(.6+.4*np.sin(T*.7))+bp(w,1500,7000)[:N]*(.03*e(18,19.7)+.03*e(39.8,44.5)+.055*e(49.95,53.6)+.045*e(59.3,67.7)+.03*e(129.5,134.1))+bp(w,300,1300)[:N]*.05*e(138.6,143.9)
for t in(19.55,25.7,27.7,33.3,37.5,49.8,67.6,81.6,90.6,95.8,106.7,113.55,118.1,124.05,133.9,143.7,149.2):add(F,t,whoosh(.42),.26)
ir=nz(1.8)*np.exp(-tt(1.8)*3.2);ir2=nz(1.8)*np.exp(-tt(1.8)*3.2)
def wet(i):
    i=lp(i,4500);w=fftconvolve(M,i)[:N];return w/np.sqrt(np.sum(i**2))*.35
duck=1-.62*np.clip(lp(np.abs(v),4)/.06,0,1)
lv=np.sqrt(np.clip(lp(v**2,1.2),1e-9,None));gn=np.clip((.11/np.maximum(lv,.02))**.65,.6,2.6);v=v*gn
vv=v/np.sqrt(np.mean(v[np.abs(v)>.01]**2))*.17
env=lambda x:np.sqrt(np.clip(lp(x*x,9),1e-10,None))
b0=duck*((M[:N]+wet(ir))*.62+F[:N]*.6);ev=env(vv);eb=env(b0);act=np.clip((ev-.035)/.03,0,1)
lim=np.minimum(1,ev*10**(-5/20)/eb);duck=duck*np.clip(lp(1-act*(1-lim),14),.05,1)
ch_=[]
for i in(ir,ir2):
    o=vv+duck*((M[:N]+wet(i))*.62+F[:N]*.6);ch_.append(np.tanh(o*np.clip((D-T)/.45,0,1)))
bed=duck*(M[:N]*.62+F[:N]*.6)
for a in range(0,155,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,155,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw5.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
