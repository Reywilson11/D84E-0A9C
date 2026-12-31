import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=153.2;N=int(sr*D);r=np.random.default_rng(12);T=np.arange(N)/sr
x=np.load('../op2/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0,2.17,3.93,6.87,8.25,10.3,12.65,14.42,16.36,18.95,21.95,26.7,30.0,32.95,35.95,39.6,42.7,45.58,48.95,52.35,56.35,60.05,62.25,67.45,73.12,75.55,78.5,81.5,85.4,88.3,91.25,93.0,96.15,101.45,103.77,107.3,110.85,114.4,116.9,120.75,127.0,130.55,135.17,137.0,140.66,145.45,147.7,153.6]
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
def tecla(t,k=.32):add(F,t,hit(.05,1200,8000,90)+.5*tone(320,.05,70),k)
def lapis(t,d=.22,k=.12):q=tt(d);add(F,t,bp(nz(d),2200,7500)*(.5+.5*np.sin(2*np.pi*17*q))*env_(d,.02,.06),k)
def riso(t,k=.1):[add(F,t+i*.15,lp(hit(.11,300,900,18)+.6*tone(230-i*9,.11,16),700),k) for i in range(4)]
# 1 resumo
drone(0,2.2,[33,45,46],.34,700,.3);[add(F,.1+i*.17,panela(520+R_()*300),.1) for i in range(11)];fogoS(0,2.1,.3);grilo(0,2.1);imp(.03,.7)
# 2 pavor
imp(2.17,1);sting(2.2,1.3,.38);heart(2.3,3.9,.38,.42);luz(2.2,1.7,.12)
# 3 gancho
drone(3.93,2.95,[33,34,45],.36,680,.4);luz(4.4,2.4,.15);heart(4,6.5,.6,.38);cam_(6.62,.6);rise(6.1,.75,.25)
# 4 rebobina
q=tt(1.3);add(F,6.9,(bp(nz(1.3),1500,6000)*.8+.3*np.sin(2*np.pi*np.cumsum(500+1500*q+240*np.sin(q*60))/sr))*env_(1.3,.04,.1)*(.6+.4*np.sin(2*np.pi*19*q)),.17);add(F,8.17,hit(.06,400,4000,60),.8)
# 5 PARTE 2
imp(8.25,1.3);add(F,8.25,thunder(),.3);drone(8.25,2.1,[33,45,52,57],.44,1300);sting(8.3,1,.2);luz(8.4,1.8,.1);P_([(8.3,69),(8.75,76),(9.3,75)],.13)
# 6 carro na ilha
motor(10.3,12.6);arp(10.4,12.6,.2,[45,52,57,52,45,51,57,51],.18,4);drone(10.3,2.4,[33,45,52],.24,800);[add(F,10.5+i*.24,panela(540+R_()*280),.09) for i in range(8)]
# 7 sem dormir
grilo(12.65,13.7,.02);P_([(12.75,57),(13.2,56)],.12);luz(12.9,1.5,.13);imp(13.86,.95);sting(13.88,.7,.3)
# 8 titulo
cam_(14.42,.95);q=tt(.8);add(F,14.5,np.sin(2*np.pi*np.cumsum(3200+3600*q)/sr)*env_(.8,.05,.3),.018);rise(14.5,.62,.28);imp(15.12,1.3);add(F,15.12,thunder(),.3);drone(14.6,1.8,[33,45,52,57],.44,1400);sting(15.14,1.1,.22);P_([(15.12,69),(15.4,76),(15.75,75)],.14);[gota(t) for t in(14.7,15.0,16.1)]
# 9 fichas
drone(16.4,2.6,[33,45,51],.28,650,.2);arp(16.5,18.9,.24,[45,45,52,45,51,45],.15)
for t in(16.5,17.15,17.8):add(F,t,paperS(),.4);add(F,t+.05,boom(.8),.85)
# 10 farda cracha
drone(18.95,3,[33,45,52],.22,620);add(F,19.15,hit(.2,300,2500,18),.45);add(F,19.95,hit(.2,200,1800,18),.6);[lapis(t,.3,.14) for t in(20.9,21.25,21.55)];arp(19,21.9,.24,[45,52,51,45,57,51],.14)
# 11 guerrilha
drone(22,4.7,[31,43,46],.3,640,.3);P_([(22.2,67),(23.2,66),(24.3,63)],.09);lapis(24.55,.18,.2);lapis(24.76,.18,.2);rise(25.0,.7,.22);imp(25.7,1);sting(25.72,.9,.24)
# 12 casa do primo: brincalhao
for i,t in enumerate(np.arange(26.8,29.9,.19)):add(M,t,gt([57,64,61,64,52,64,61,64,50,62,57,62,52,64,59,64][i%16],.6),.22)
[add(F,t,np.sin(2*np.pi*np.cumsum(620+260*np.sin(tt(.11)*30))/sr)*env_(.11,.01,.05),.045) for t in(28.02,28.16,29.72,29.84)];add(F,28.15,panela(900),.08)
# 13 equipamento
for t in(30.02,31.35,32.1):add(F,t,boom(.8),.9);add(F,t,hit(.1,300,3000,30),.5)
cam_(30.75,.35);add(F,31.8,tick(),.2);q=tt(.75);add(F,32.2,(bp(nz(.75),900,3500)*.25+.2*np.sin(2*np.pi*140*q))*env_(.75,.1,.1),.14);arp(30.1,32.9,.2,[45,45,52,45,53,52],.17,4);drone(30,2.95,[33,45,52],.22,760)
# 14 dia e noite
viol(33,34.2,.2,[60,64,67,72,67,64],.2);[passaro(t) for t in(33.05,33.3,33.75)]
for t in(33.35,33.95):q=tt(.45);add(F,t,lp(np.sign(np.sin(2*np.pi*(62+14*np.sin(q*8))*q)),420)*env_(.45,.12,.15),.09)
whk=whoosh(.5);add(F,34.05,whk,.25);grilo(34.3,39.5,.02);drone(34.3,1.7,[33,45,46],.26,560,.2);add(F,34.45,boom(1.2),.7)
# 15 caderno
drone(35.95,3.65,[33,45,51],.24,560,.1);[lapis(t,d) for t,d in((36.4,.4),(37.45,.45),(38.0,.45),(38.6,.35),(39.0,.4))];q=tt(3.2);add(F,36.1,np.sin(2*np.pi*np.cumsum(610+50*np.sin(q*5))/sr)*(.4+.6*np.sin(q*2.1)**2)*env_(3.2,.4,.4),.011);P_([(37.5,69),(38.05,68),(38.65,64)],.08)
# 16 20h15
drone(39.6,3.1,[33,34],.26,420,.15);[add(F,t,tick(2300 if i%2 else 1900),.17) for i,t in enumerate(np.arange(39.7,42.6,.5))];grilo(39.6,41.2,.018);heart(41.2,42.6,.62,.4);rise(41.9,.75,.25)
# 17 fotografa
imp(42.72,.8);heart(42.75,45.4,.4,.45);drone(42.7,2.9,[33,45,46],.32,900,.6);luz(42.8,2.8,.1);[cam_(t,.35) for t in(44.62,44.85,45.08,45.3)];arp(42.75,45.5,.14,[57,58,57,52],.1)
# 18 cruza o ceu
q=tt(3.1);fz=520*np.exp(-q*.42);add(F,45.7,(np.sin(2*np.pi*np.cumsum(fz)/sr)+.5*np.sin(2*np.pi*np.cumsum(fz*1.5)/sr))*np.sin(np.pi*q/3.1)**1.4*(.7+.3*np.sin(2*np.pi*6.5*q)),.13);add(F,46.3,whoosh(1.4),.22);add(M,45.7,pad([45,52,57,61],3.1,.5,1,.1,1700),.3);add(F,47.2,boom(1.5),.8)
# 19 velocimetro
add(F,49.05,paperS(),.45);add(F,49.75,boom(.8),.9);add(F,49.75,hit(.1,200,2000,30),.6);q=tt(1.9);fz=60+260*(q/1.9)**1.6;add(F,50.25,lp(np.sign(np.sin(2*np.pi*np.cumsum(fz)/sr)),900)*env_(1.9,.2,.15),.075);rise(50.6,1.4,.26);imp(51.95,1.1);drone(48.95,3.3,[33,45,51],.28,700,.3)
# 20 corrida
F[:N]+=bp(nz(D),300,1500)[:N]*.10*np.clip((T-52.4)/.4,0,1)*np.clip((56.2-T)/.3,0,1)*(.7+.3*np.sin(T*3));motor(52.4,56.1,58,.045);arp(52.5,56.1,.16,[45,52,57,60,57,52],.13,8);luz(52.5,1.9,.12);add(F,53.9,whoosh(.7),.45);imp(54.35,.9);coro(54.4,[45,52,57,64],1.9,.24)
# 21 so medo?
[add(F,t,tick(2100 if i%2 else 1700),.17) for i,t in enumerate(np.arange(56.5,59.9,.5))];drone(56.35,3.7,[33,45,52],.24,520,.05);P_([(56.6,57),(57.5,60),(58.4,63)],.12,3.2);add(F,58.65,boom(1.6),.95);add(M,58.65,pad([57,63],1.4,.1,.7,.3,1300),.2)
# 22 medicos
[add(F,t,step(),.5) for t in np.arange(60.2,62.1,.36)];arp(60.1,62.2,.25,[45,52,56,52],.15,4);drone(60.05,2.2,[33,45,52],.2,620,0)
# 23 estetoscopio
heart(62.35,64.6,.62,.75);drone(62.25,5.2,[33,45,51],.22,520,.1);P_([(62.6,69),(63.6,68)],.07);add(F,64.55,paperS(),.45);[lapis(64.7+i*.3,.24,.12) for i in range(4)];imp(65.85,.85);add(M,65.85,pad([57,58,64],1.4,.02,.9,.3,1600),.2)
# 24 corpo
drone(67.45,5.7,[33,40,45],.28,800,.2);imp(67.6,.75);sting(67.62,.5,.14)
for i in range(12):add(M,68.65+i*.09,pizz(57+i,.4),.13)
rise(68.6,1.2,.18);heart(70.05,71.15,.34,.8);q=tt(.8);add(F,71.2,np.sin(2*np.pi*330*q)*(.5+.5*np.sin(2*np.pi*17*q))*env_(.8,.05,.2),.09);add(F,72.03,clank(500),.22);add(F,72.03,boom(1),.9)
# 25 boca em boca
[sussurro(73.15+i*.13,.045+.002*i,5+i%4) for i in range(17)];drone(73.12,2.4,[33,45,46],.3,800,.4);[add(M,73.2+i*.15,pizz(52+i,.4),.13) for i in range(14)];rise(74.6,.9,.2)
# 26 medo x queimadura
add(F,75.7,whoosh(.4),.4);imp(76.12,1.15);sting(76.14,.9,.2);drone(75.6,2.9,[33,45,52],.26,700,.1);P_([(76.6,64),(77.3,69),(77.9,68)],.12)
# 27 anos depois
drone(78.5,3.1,[31,43,46],.32,460,.1);P_([(78.7,55),(79.8,58),(80.8,54)],.14,3.4);[add(F,t,tone(1350,.5,9)*np.linspace(0,1,int(sr*.5))[:len(tone(1350,.5,9))],.018) for t in(79,80.1,81)]
# 28 caixas
drone(81.5,3.9,[33,34,45],.32,650,.3)
for t in(81.6,82.1,82.6,83.2,83.6,84.0):add(F,t,bp(nz(.3),200,1400)*env_(.3,.05,.08),.22);add(F,t+.3,boom(.6),.75);add(F,t+.3,hit(.09,200,1800,35),.45)
# 29 eu vi: silencio e coragem
P_([(85.6,57),(86.4,60),(87.25,64)],.13,3.4);coro(87.2,[45,52,57,60],1.2,.2);heart(85.7,88.1,.8,.3);add(F,87.25,boom(1.2),.7)
# 30 perseguicao
grilo(88.3,91.1,.018);[add(F,t,step(),.45) for t in np.arange(88.5,91.1,.38)];drone(88.3,3,[33,34,46],.34,560,.5);heart(88.4,91.1,.5,.4);imp(89.95,.9);sting(89.97,.8,.16)
# 31 relato dela
cam_(91.2,.6);add(F,91.6,paperS(),.4);P_([(91.5,57),(92.1,60),(92.6,64)],.11,3);coro(91.3,[45,52,57],1.7,.14)
# 32 teste
add(F,93.05,paperS(),.6);add(F,93.6,paperS(),.45);arp(93.1,96.1,.2,[45,52,57,52,46,53,58,53],.15,4)
for i in range(16):t=94.3+1.85*(i/16)**.62;add(F,t,lp(hit(.16,60,700,22),500),.35+.02*i)
# 33 helicoptero
helice(96.05,101.4,.35,.6);drone(96.15,5.2,[33,45,46],.28,700,.3);P_([(100.2,69),(100.8,70)],.09);add(F,100.1,boom(1.2),.6)
# 34 moco!
helice(101.4,103.75,.2,.17);[add(M,t,gt(n,.5),.24) for t,n in((103.0,60),(103.18,64),(103.36,67),(103.54,72))];add(F,103.54,pop(),.25)
# 35 outra luz
helice(103.75,105.6,.2,.01);viol(103.85,105.1,.21,[45,52,57,52],.17);luz(105.35,2.1,.15);coro(105.3,[45,46,57],2,.2);add(F,105.4,boom(1.6),.95);heart(105.9,107.2,.62,.35)
# 36 foto
[gota(t,.11) for t in(107.5,107.95,108.7,109.3,109.9,110.4)];add(M,107.3,pad([45,52,57,61,64],3.6,1.5,.8,.05,1700),.34);P_([(107.6,69),(108.2,73),(108.8,76),(109.6,81)],.11,3);rise(109.0,.6,.12)
# 37 venus: murcha
q=tt(1.5);add(M,112.9,sum(np.sin(2*np.pi*np.cumsum(hz(n)*np.exp(-q*.32))/sr) for n in(57,61,64))/3*env_(1.5,.04,.6),.2);drone(110.9,2,[45,52],.2,560,0);P_([(111.1,64),(111.9,62)],.1);add(F,112.95,boom(.8),.6);[add(M,113.45+i*.22,gt(n,.6),.17) for i,n in enumerate((60,59,58,57))]
# 38 duvida
for i in range(9):add(M,114.5+i*.24,pizz([64,63,62,61,60,59,58,57,56][i],.6),.2);add(F,114.5+i*.24,pop(),.1)
drone(114.4,2.5,[33,45,51],.22,560,.2)
# 39 piada
arp(117,118.4,.17,[45,51,46,52],.17,3);drone(116.9,3.9,[33,45,46],.24,640,.2);[lapis(t,.2,.09) for t in(117.1,117.5,117.9)];[riso(118.6+i*.33,.085) for i in range(6)];P_([(118.6,57),(119.4,56),(120.1,52)],.11,3)
# 40 maquina
[tecla(t) for t in np.sort(np.concatenate([np.arange(121.0,122.8,.17)+r.random(11)*.05,np.arange(123.0,126.9,.13)+r.random(31)*.05]))];add(F,122.86,bell()*0+tone(2100,4,5)[:sr*4],.05);heart(122.9,126.9,.85,.42);drone(120.75,6.3,[33,45,52],.26,700,.1);luz(122.4,4.2,.1)
P_([(123.05,69),(123.95,72),(125.3,76),(126.2,77)],.12,3);imp(126.1,.6);coro(123,[45,52,57,60],4,.13)
# 41 conclusao
add(F,127.05,hit(.35,1500,8000,9),.4);P_([(127.2,64),(127.9,60),(128.6,57),(129.4,59),(130.0,52)],.15,3.6);coro(127.1,[45,52,57],3.5,.13)
# 42 capitao
for i,t in enumerate((130.65,131.3,131.95,132.6,133.25,133.9,134.55)):add(M,t,boom(.9),.8);add(M,t+.32,boom(.4),.35)
[add(F,t,lp(hit(.2,100,1400,16),900),.6) for t in(130.75,131.4,132.05)];drone(130.55,4.7,[33,40,45],.32,620,.1);imp(133.25,.85);grilo(130.6,135,.012)
# 43 cetico
fogoS(135.1,140.7,.3);add(F,135.7,paperS(),.6);add(F,135.75,boom(.8),.75);P_([(135.3,45),(136.3,52)],.12,3)
# 44 prova
drone(137,3.7,[33,45,52],.24,560,0);grilo(137,140.4,.014);P_([(138.0,64),(139.1,57)],.09,3);add(F,139.1,boom(1.4),.7)
# 45 coisa enorme
add(F,140.62,hit(.5,300,3000,8),.35);luz(140.9,4.6,.17,.5);luz(141.5,4,.09,1);add(M,141,pad([21,33,34,40],4.4,1.6,.2,.4,700),.62);heart(141.2,145.2,.72,.45);rise(144.6,.85,.32);imp(143.42,1);sting(143.45,1.9,.15)
# 46 PARTE 3
imp(145.47,1.35);add(F,145.47,thunder(),.32);P_([(146.2,69),(146.6,76),(147.05,75)],.12);luz(146,1.6,.09)
# 47 pergunta
add(M,147.7,pad([33,45,52],5.4,.5,1.2,.15,640),.36);P_([(147.9,69),(148.6,72),(149.3,76),(150.1,77),(150.6,72),(151.6,64),(152.35,81)],.12);fogoS(147.8,152.8,.18);heart(148,152.6,.9,.32);[add(F,t,pop(),.26) for t in(148.75,150.55,151.6)];add(F,151.62,boom(1.2),.7)
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
F[:N]+=wat*(.04*e(8.3,10.3)+.045*e(10.3,14.4)+.04*e(45.6,48.9)+.05*e(60.1,62.2)+.03*e(93.6,96.1))
for i,(ty,*q) in enumerate(json.load(open('../op2/tr.json'))):
    c=Kc[i+1];d=q[0] if q else .1
    if ty in('whip','drop'):add(F,c-d/2,whoosh(d),.42)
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
for a in range(0,150,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,152.8,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw7.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('op2/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
