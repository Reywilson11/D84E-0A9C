import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=134.3;N=int(sr*D);r=np.random.default_rng(12);T=np.arange(N)/sr
x=np.load('../op3/p3.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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

import json
Kc=[0,3.3,4.78,9.45,10.9,13.1,16.5,18.35,25.15,28.55,33.35,37.2,41.95,44.6,50.4,52.1,56.9,62.05,65.3,69.6,71.6,75.75,81.75,85.6,91.6,95.35,100.45,106.05,109.2,115.2,123.25,125.5,128.0,134.6]
def env_(d,a=.4,b=.4):t=tt(d);return np.clip(t/a,0,1)*np.clip((d-t)/b,0,1)
def luz(a,d,k=.12,o=1):
    # voz da luz: zumbido que ondula, sempre o mesmo som na temporada
    t=tt(d);f=o*(196+9*np.sin(2*np.pi*.7*t));ph=2*np.pi*np.cumsum(f)/sr
    add(F,a,(np.sin(ph)+.6*np.sin(ph*1.502)+.35*np.sin(ph*2.01))*(.65+.35*np.sin(2*np.pi*6.5*t))*env_(d,min(.5,d/3),min(.4,d/3)),k)
def gt(n,d=1.4):return pizz(n,d)
def viol(a,b,st,ns,k):[add(M,t,gt(ns[i%len(ns)]),k) for i,t in enumerate(np.arange(a,b,st))]
def coro(a,ns,d,k):add(M,a,pad(ns,d,min(1,d/3),min(1,d/3),0,800),k)
def panela(f=620):return tone(f,.25,20)+.7*tone(f*1.62,.25,26)+.5*tone(f*2.4,.25,34)+.6*hit(.25,1500,7000,90)
def fogoS(a,b,k=.3):[add(F,t,hit(.03,1200,7000,120),k*(.4+R_())) for t in np.sort(a+(b-a)*r.random(int((b-a)*9)))]
def passaro(t):q=tt(.14);add(F,t,np.sin(2*np.pi*(2700*q+4200*q**2))*np.exp(-q*22),.04)
def sussurro(a,k=.09,f=6):d=.5;add(F,a,bp(nz(d),1800,5200)*np.abs(np.sin(2*np.pi*f*tt(d)))*np.sin(np.pi*tt(d)/d),k)
def choque(t,d=.7,k=.16):q=tt(d);add(F,t,np.sign(np.sin(2*np.pi*60*q))*bp(nz(d),900,6000)*env_(d,.01,d*.6),k)

def cam_(t,k=.5):add(F,t,hit(.03,1800,9000,130),k);add(F,t+.07,hit(.05,900,6000,80),k*.8)
def grilo(a,b,k=.016):F[:N]+=np.sin(2*np.pi*4300*T)*(np.sin(2*np.pi*23*T)>0)*(np.sin(2*np.pi*1.35*T)>.15)*k*np.clip((T-a)/.3,0,1)*np.clip((b-T)/.3,0,1)
def motor(a,b,f=38,k=.07):F[:N]+=lp(np.sign(np.sin(2*np.pi*(f*T+.5*np.sin(T*2)))),240)*k*np.clip((T-a)/.3,0,1)*np.clip((b-T)/.3,0,1)
def helice(a,b,k0,k1,r=11.5):
    d=b-a;q=tt(d);p_=np.exp(-((q*r)%1)*7);add(F,a,(lp(nz(d)[:len(q)],420)*2.2+.35*np.sin(2*np.pi*46*q))*p_*np.linspace(k0,k1,len(q))*env_(d,.15,.25)[:len(q)],1)
def gota(t,k=.1):q=tt(.18);add(F,t,np.sin(2*np.pi*(900*q+2600*q*q))*np.exp(-q*30),k)
def tecla(t,k=.22):add(F,t,hit(.05,1200,8000,90)+.5*tone(320,.05,70),k)
def lapis(t,d=.22,k=.12):q=tt(d);add(F,t,bp(nz(d),2200,7500)*(.5+.5*np.sin(2*np.pi*17*q))*env_(d,.02,.06),k)
def riso(t,k=.1):[add(F,t+i*.15,lp(hit(.11,300,900,18)+.6*tone(230-i*9,.11,16),700),k) for i in range(4)]
def mar(a,b,k=.06):F[:N]+=bp(nz(D),250,1300)[:N]*(.5+.5*np.sin(T*1.5))*k*np.clip((T-a)/.4,0,1)*np.clip((b-T)/.4,0,1)
def zumb(a,d,k):q=tt(d);add(F,a,(np.sin(2*np.pi*55*q)+.6*np.sin(2*np.pi*82.6*q)+.4*np.sin(2*np.pi*110.7*q)+.25*lp(nz(d)[:len(q)],500)*3)*env_(d,min(.9,d/3),min(.5,d/3))*(.8+.2*np.sin(2*np.pi*1.1*q)),k)
def catraca(a,b,st=.077,k=.16):[add(F,t,tick(1900+300*(i%3))[:sr],k) for i,t in enumerate(np.arange(a,b,st))]
def chuva(a,b,k=.03):F[:N]+=bp(nz(D),2200,8000)[:N]*k*np.clip((T-a)/.3,0,1)*np.clip((b-T)/.3,0,1)
# 1-3 resumo
q=tt(3.2);fz=520*np.exp(-q*.42);add(F,.05,(np.sin(2*np.pi*np.cumsum(fz)/sr)+.5*np.sin(2*np.pi*np.cumsum(fz*1.5)/sr))*np.sin(np.pi*q/3.2)**1.2*(.7+.3*np.sin(2*np.pi*6.5*q)),.13);add(F,.5,whoosh(1.4),.25);imp(.03,.7);drone(0,3.3,[33,45,46],.32,800,.3)
fogoS(3.3,4.8,.3);imp(3.32,.8);drone(3.3,1.5,[33,45,52],.26,600,0)
add(F,4.8,hit(.5,300,3000,8),.3);luz(4.9,4.5,.17,.5);add(M,4.85,pad([21,33,34,40],4.6,1.2,.2,.4,700),.6);heart(5.2,9.3,.66,.45);rise(8.6,.8,.3);imp(7.47,1);sting(7.5,1.8,.15)
# 4 rebobina
q=tt(1.35);add(F,9.48,(bp(nz(1.35),1500,6000)*.8+.3*np.sin(2*np.pi*np.cumsum(500+1500*q+240*np.sin(q*60))/sr))*env_(1.35,.04,.1)*(.6+.4*np.sin(2*np.pi*19*q)),.17);add(F,10.82,hit(.06,400,4000,60),.8)
# 5 PARTE 3
imp(10.9,1.3);add(F,10.9,thunder(),.3);drone(10.9,2.3,[33,45,52,57],.42,1300);luz(11.0,2.1,.13);P_([(10.95,69),(11.5,76),(12.1,75)],.12);mar(10.9,13.1,.05)
# 6 viu
drone(13.1,3.4,[33,34],.3,420,.1);heart(13.3,15.7,.62,.45);luz(13.9,2.1,.09);rise(14.9,.9,.24);imp(15.9,.5);sting(16.18,.5,.2)
# 7 titulo
imp(16.5,1.35);add(F,16.5,thunder(),.32);zumb(16.5,2.1,.1);drone(16.5,2.1,[33,45,52,57],.44,1400);P_([(16.55,69),(16.9,76),(17.3,75),(17.75,81)],.13);[imp(t,.55) for t in(16.95,17.15)]
# 8 semana no mato
grilo(18.35,25.1,.02);chuva(18.35,25.1,.022);[add(F,t,step(),.35) for t in np.arange(18.6,23.9,.5)];drone(18.4,6.8,[33,45,51],.24,600,.1);arp(18.6,23.9,.25,[45,52,57,52,45,51,57,51],.14,8)
for i in range(6):lapis(21.27+i*.583,.14,.16);add(F,21.27+i*.583,paperS(),.2)
P_([(24.0,64),(24.5,69)],.12)
# 9 quartel
for t in np.arange(25.35,27.0,.507):add(F,t,step(),1.0);add(F,t+.03,hit(.14,150,900,20),.45)
drone(25.15,3.4,[31,43,46],.26,520,0);[add(F,t,tick(1700),.12) for t in np.arange(27.1,33.3,.5)];P_([(27.2,55),(27.9,54)],.12)
# 10 comandante
drone(28.55,3.25,[33,45,46],.24,480,0);imp(31.82,1);add(F,32.0,hit(.18,200,2500,20),.9);[add(M,31.84,gt(n,.9),.2) for n in(45,51,57)];add(F,29.66,boom(.9),.5);add(F,30.75,boom(.9),.5)
# 11-12 zoeira
fogoS(33.35,41.9,.28);grilo(33.35,41.9,.012)
for i,t in enumerate(np.arange(33.4,40.2,.2)):add(M,t,gt([57,64,61,64,52,64,61,64,50,62,57,62,52,64,59,64][i%16],.6),.21)
[riso(33.9+i*.62,.075) for i in range(5)];[add(F,t,panela(500),.13) for t in(33.7,35.5,36.6)]
q=tt(2.9);add(F,37.3,np.sin(2*np.pi*np.cumsum(420+170*np.sin(q*2.1))/sr)*(.6+.4*np.sin(2*np.pi*9*q))*env_(2.9,.2,.2),.03)
drone(40.3,1.7,[33,45,52],.26,520,0);add(F,40.3,boom(1.2),.8);P_([(40.45,57),(41.2,56)],.12)
# 13 caneca
q=tt(2.4);add(F,42.15,(tone(2600,2.4,0)+.5*tone(3900,2.4,0))*(np.sin(2*np.pi*13*q)>.3)*np.linspace(.2,1,len(q)),.02);luz(42.5,2.3,.13);rise(43.6,1.0,.28);heart(42.3,44.5,.45,.4);drone(41.95,2.7,[33,45,46],.28,600,.3)
# 14 luz azul
imp(44.62,1.1);luz(44.6,5.5,.17,1.1);q=tt(4.8);add(F,44.7,bp(nz(4.8),400,2600)[:len(q)]*(.35+.65*np.sin(q*1.4+.3)**2)*env_(4.8,.3,.3),.12);[choque(t,.4,.07) for t in(45.9,46.5,47.0)];arp(44.7,49.4,.15,[57,58,57,52,57,60,58,52],.12,8);coro(44.7,[45,52,57,61],4.8,.2);add(F,49.3,whoosh(.8),.28)
# 15 e agora, chefe?
[gota(50.45+i*.16,.06) for i in range(9)];drone(50.4,1.7,[45],.16,400,0);P_([(50.5,57),(51.1,54)],.12);add(M,51.55,gt(45,.9),.25)
# 16 baia do sol
imp(52.15,.7);drone(52.1,4.8,[33,45,51],.28,620,.2);[add(F,t,pop(),.13) for t in np.arange(52.5,54,.19)];luz(52.4,2,.06);mar(54.3,71.5,.06);motor(54.42,55.7,44,.07)
[add(M,55.6+i*.2,pizz([69,73,76,73][i%4],.3),.05) for i in range(7)]
# 17 servico secreto
for t in(57.05,57.6,58.2):add(F,t,hit(.22,400,3200,14),.5);add(F,t,step(),.5)
arp(56.95,59.9,.22,[45,52,46,52,45,53,46,52],.18,8);[add(F,t,tick(2200),.16) for t in np.arange(59.9,62,.5)];[add(M,60.05+i*.2,gt(n,.6),.18) for i,n in enumerate((60,59,58,57))];[add(F,t,step(),.25) for t in np.arange(60.4,62,.35)]
# 18 bonde
[add(F,t,tick(2300),.15) for t in np.arange(62.1,63.5,.5)];add(M,62.9,gt(57,.6),.16);add(M,63.05,gt(63,.6),.16);[add(F,t,tone(1650,.6,6)+.5*tone(2480,.6,8),.09) for t in(63.68,63.86)];add(F,64.15,hit(.3,120,2500,14),1.0);add(F,64.15,boom(.9),1.0)
# 19 cameras guardadas
drone(65.3,4.3,[33,45],.2,420,0);add(F,66.05,hit(.2,150,1500,18),.55);add(F,66.95,clank(1500),.28);add(F,66.95,hit(.05,1000,8000,80),.5);grilo(65.3,67.4,.018);zumb(67.6,4,.05);heart(67.9,69.5,.8,.35)
# 20 olha... quase silencio
heart(69.75,71.2,.7,.5);drone(69.6,2.1,[33,34],.2,360,.2);rise(70.9,.7,.3)
# 21 o disco
imp(71.68,1.5);add(F,71.68,thunder(),.35);zumb(71.6,10.4,.15);add(M,71.7,pad([21,33,34,40],4.6,.6,.6,.3,700),.62);coro(71.8,[45,46,52,57],4.1,.22);heart(72.4,75.6,.8,.45);imp(73.48,.8);imp(74.25,1)
# 22 tamanho
drone(75.75,6,[33,45,46],.3,640,.15);rise(76.3,.9,.18);imp(77.1,.8);P_([(76,57),(77.1,64),(78.7,58)],.12);add(F,78.45,whoosh(1.0),.4);imp(79.55,1)
# 23 ar-condicionado e catraca
q=tt(2.1);add(F,81.8,(lp(np.sign(np.sin(2*np.pi*58*q)),300)*.5+bp(nz(2.1),200,2200)[:len(q)]*.9+.2*np.sin(2*np.pi*116*q))*(.85+.15*np.sin(2*np.pi*3*q))*env_(2.1,.12,.15),.16);catraca(83.85,85.65);zumb(81.8,9.8,.1);drone(81.75,3.9,[33,45],.18,460,0)
# 24 respiracao da luz
for c in(87.3,89.3,91.3):
    d=2.0;q=tt(d);b=np.sin(np.pi*q/d)**2;add(F,c-1,(np.sin(2*np.pi*(130*q))+.5*np.sin(2*np.pi*196.5*q))*b,.16);add(F,c-1,bp(nz(d),300,1200)[:len(q)]*b,.13);add(M,c-1,pad([45,52,57,61],d,.9,.9,0,1500),.3)
heart(86,91.2,1.0,.4)
# 25 na caixa
imp(92.63,1);sting(92.65,.9,.22);heart(91.7,95.2,.4,.4);[add(F,t,clank(1300+200*R_()),.12) for t in(93.0,93.22,93.5,93.8,94.15,94.5)];[add(M,93.6+i*.22,gt(n,.6),.17) for i,n in enumerate((60,59,58,57))]
# 26 relato
zumb(95.35,2,.07);add(F,95.5,whoosh(1.3),.2);P_([(95.6,57),(96.3,60),(97.2,64),(98.2,62),(99.2,57)],.13,3.4);coro(95.5,[45,52,57],4.8,.14);add(F,97.1,paperS(),.5);[add(F,t,tick(1900),.1) for t in np.linspace(98.05,99.75,14)];add(F,99.8,boom(1),.7)
# 27 fotos pretas
drone(100.45,5.6,[33,45,51],.24,560,.1);[gota(t,.1) for t in(100.9,101.6,102.3,103.1,103.8,104.5,105.3)];[add(F,102.45+i*.333,paperS(),.28) for i in range(9)];add(F,105.45,boom(1.2),.85);P_([(102.6,57),(103.9,56),(105.45,52)],.12)
# 28 lanterna
heart(106.1,108,.55,.35);drone(106.05,3.1,[33,45,46],.24,560,.2);rise(107.2,.85,.25);add(F,108.0,hit(.05,1200,8000,90),.8);imp(108.05,.8);add(M,108.05,pad([45,52,57,61,64],3.6,.3,1,.1,1900),.34)
# 29 cilindro, 500
imp(109.35,1);luz(109.4,2.3,.1,.75);P_([(109.4,69),(110.1,73),(110.78,76)],.13);imp(110.78,.8)
[add(F,t,tick(1500+i*25),.09) for i,t in enumerate(np.linspace(111.95,113.9,26))];[add(M,111.9+i*.13,pizz(45+i,.4),.14) for i in range(16)];rise(112.9,1,.2);imp(114.0,1);coro(111.8,[45,52,57,64],3.3,.22)
# 30 dezembro
[tecla(t,.17) for t in np.sort(115.3+1.6*r.random(15))];chuva(115.3,123.3,.03);add(F,116.65,hit(.35,120,1500,9),.8);imp(116.7,.9);add(F,116.75,thunder(),.35);[add(F,t,step(),.45) for t in(116.9,117.25)];drone(117,6.3,[33,45,46],.28,600,.3);heart(118.7,123.1,.6,.38);P_([(118.8,57),(120,60),(121.4,58)],.11);luz(119.8,3.4,.1)
# 31 desceu alguem
imp(123.27,1.1);sting(123.3,2.1,.2);chuva(123.3,125.4,.02);heart(123.4,125.4,.38,.45);luz(123.8,1.7,.12)
# 32 PARTE 4
coro(125.5,[57,61,64,69],2.6,.26);luz(125.5,2.5,.13,1.5);imp(126.5,1.35);add(F,126.5,thunder(),.32);P_([(126.55,69),(126.9,76),(127.3,75)],.12)
# 33 pergunta
mar(128,134.2,.07);add(M,128,pad([33,45,52],6.2,.5,1.2,.15,640),.34);zumb(129.1,5,.08);P_([(128.3,69),(129.0,72),(129.7,76),(130.5,77),(131.4,72),(132.4,64),(133.2,81)],.12);heart(129.3,133.6,.85,.35);[add(F,t,pop(),.26) for t in(128.55,131.4,132.45)];imp(130.8,.7);add(F,132.45,boom(1.2),.6)
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
for i,(ty,*q) in enumerate(json.load(open('../op3/tr.json'))):
    c=Kc[i+1];d=q[0] if q else .1
    if ty in('whip','drop'):add(F,c-d/2,whoosh(d),.42)
    elif ty=='disco':rise(c-d/2,d/2,.4)
    elif ty in('in','out','iris'):add(F,c-d/2,lp(whoosh(d),1800),.4)
    elif ty=='foto':cam_(c-d/2,.3);add(F,c-d/2,whoosh(d),.18)
    elif ty=='luz':add(F,c-d/2,whoosh(d),.2);luz(c-d/2-.1,d+.3,.16,2)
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
for a in range(0,130,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,133.8,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw8.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('op3/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
