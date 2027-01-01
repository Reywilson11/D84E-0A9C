import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=119.5;N=int(sr*D);r=np.random.default_rng(12);T=np.arange(N)/sr
x=np.load('../op5/p5.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0,3.55,6.25,7.6,10.55,12.9,15.08,16.5,18.92,23.69,27.1,31.84,33.58,35.38,41.3,45.25,48.72,51.64,56.28,60.44,64.68,68.62,72.0,74.49,79.77,83.18,86.28,89.28,97.0,99.69,104.35,107.7,112.5,121]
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
def bm(t,k=1):add(F,t,boom(1.3),k)
# 1-2 resumo
imp(.05,1.4);add(F,.05,thunder(),.3);zumb(0,3.6,.15);add(M,0,pad([21,33,34,40],3.7,.3,.3,.3,700),.6);coro(.1,[45,46,52,57],3.4,.22);imp(1.26,.8);imp(2.13,1.1);heart(.6,3.5,.75,.45)
imp(3.6,.9);sting(3.62,1.6,.18);heart(3.8,5.2,.5,.42);add(F,5.62,clank(1500),.35);add(F,5.75,hit(.15,150,1500,20),.9)
# 3 rebobina
q=tt(1.25);add(F,6.28,(bp(nz(1.25),1500,6000)*.8+.3*np.sin(2*np.pi*np.cumsum(500+1500*q+240*np.sin(q*60))/sr))*env_(1.25,.04,.1)*(.6+.4*np.sin(2*np.pi*19*q)),.17);add(F,7.5,hit(.06,400,4000,60),.8)
# 4 parte 5
imp(7.64,1.4);add(F,7.64,thunder(),.3);add(F,7.64,clank(240),.6);drone(7.6,3,[33,45,52,57],.42,1200);P_([(7.7,69),(8.5,76),(9.79,75)],.12);imp(9.79,.9)
# 5 cofre
[add(F,t,tick(700+60*i),.3) for i,t in enumerate(np.arange(10.7,11.5,.1))];add(F,11.35,lp(hit(1.3,70,420,2.2),420),.9);coro(11.4,[57,61,64,69],1.7,.26);luz(11.5,1.4,.08,.75);P_([(11.6,69),(12.0,73),(12.4,76)],.12)
# 6 poeira
drone(12.9,2.3,[33,34],.28,420,.1);heart(13,14.2,.6,.42);bm(14.28,1);sting(14.3,.9,.08);bm(15.0,.5)
# 7 titulo
imp(15.15,1.35);add(F,15.15,thunder(),.32);zumb(15.1,1.6,.1);drone(15.1,1.8,[33,45,52,57],.44,1400);P_([(15.2,69),(15.5,76),(15.9,75),(16.2,81)],.13);add(F,15.1,bp(nz(1.3),900,5000)*env_(1.3,.1,.8),.06)
# 8 silencio
drone(16.5,2.7,[33,45,46],.25,480,.1);[add(F,t,tick(1700),.14) for t in np.arange(16.7,18.9,.25)];P_([(16.7,57),(17.7,56)],.13);imp(18.1,1);add(F,18.1,hit(.2,200,2500,18),.7)
# 9 revista
passaro(19.1);passaro(19.7);arp(19.1,23.5,.25,[45,52,57,60,57,52],.14,8);drone(19,4.8,[33,45],.18,560,0);imp(19.95,.6);add(F,21.25,paperS(),.9);add(F,21.45,paperS(),.6);add(F,21.65,paperS(),.5);imp(21.5,1.1);P_([(21.5,69),(22.3,70),(23,76)],.12)
# 10 sargento
add(F,23.75,panela(160),.25);drone(23.7,3.5,[33,34,40],.3,440,.25);heart(23.9,27,.8,.45);sting(24.35,1.5,.13);imp(26.0,.8);add(F,23.8,np.sin(2*np.pi*120*tt(3.2))*env_(3.2,.2,.3),.012)
# 11 capitao 97
grilo(27.3,31.7,.012);add(M,27.1,pad([45,52,57,60],4.8,.6,.8,0,900),.38);P_([(27.3,69),(28.4,67),(29.5,64),(30.3,62),(31.1,57)],.14,3.5);[add(F,t,tick(1800),.13) for t in np.arange(27.5,31.7,.5)]
# 12 gravador
add(F,31.85,hit(.05,800,6000,70),.9);F[int(31.85*sr):int(35.3*sr)]+=bp(nz(4),2500,7000)[:int(35.3*sr)-int(31.85*sr)]*.006;drone(31.8,1.9,[33,45],.2,440,0);imp(32.0,.7)
# 13 fita
coro(33.55,[45,52,57,61,64],2,.28);luz(33.7,1.6,.12,1);mar(33.5,35.4,.09);arp(33.6,35.3,.13,[57,61,64,69,73,69],.13,6);rise(34.6,.7,.14)
# 14 cadeira: so piano e noite
grilo(35.5,41.2,.01);add(M,35.4,pad([45,52,57],6,1,1.2,0,640),.34);P_([(35.6,69),(36.6,67),(37.4,64),(38.5,60),(39.7,62),(40.6,57)],.16,4);add(M,37.05,bell(),.07)
# 15 filho
arp(41.5,45.1,.25,[57,61,64,61,57,64],.13,8);drone(41.3,4,[33,45],.18,560,0);add(F,42.25,pop(),.3);add(F,43.35,pop(),.25);P_([(41.6,64),(43.2,66),(44.5,69)],.11)
# 16 quartinho
drone(45.3,6.3,[33,45,46],.22,480,0);viol(45.5,51.5,.38,[45,52,57,52,46,53,58,53],.14);[gota(t,.11) for t in np.arange(45.6,48.6,.43)];[tecla(t,.16) for t in np.sort(48.85+2.6*r.random(26))];imp(50.2,.8);[add(F,t,lp(hit(.2,120,700,14),600),.5) for t in(50.3,50.75,51.2)]
# 17 ampliador
add(F,51.8,tick(1500),.4);arp(51.8,54,.17,[57,61,64,66],.13,8);q=tt(2.1);add(F,53.1,np.sin(2*np.pi*np.cumsum(220+260*(q/2.1)**2+10*np.sin(q*34))/sr)*env_(2.1,.3,.2),.07);imp(55.25,.8);P_([(55.25,69),(55.45,73),(55.65,76),(55.85,81)],.13);luz(55.2,1.1,.12,1.2)
# 18 livro
add(F,56.6,paperS(),.9);arp(56.5,60.3,.2,[57,61,64,69,64,61],.13,8);P_([(57.3,69),(58,73),(58.6,71)],.1);imp(59.05,.7);riso(59.15,.16);riso(59.8,.16)
# 19 varal
drone(60.45,4.3,[33,34],.24,420,.1);P_([(60.6,57),(61.3,56)],.14);imp(62.28,1.1);[add(F,62.95+i*.13,paperS(),.45) for i in range(4)];heart(62.5,64.6,.8,.42)
# 20 arraia
add(M,64.8,bell(),.1);zumb(64.8,3.8,.12);luz(65,3.5,.09,.7);coro(65,[45,46,52],3.6,.2);imp(66.95,1);heart(65,68.5,.75,.45)
# 21 arquivo nacional
[add(F,t,step(),.45) for t in np.arange(68.8,72,.45)];[add(F,t,clank(1500+150*R_()),.05) for t in np.arange(68.9,71.9,.3)];arp(68.8,74.4,.28,[45,52,57,61,64,61],.14,8);drone(68.6,5.9,[33,45,52],.2,700,0);imp(69.05,.7)
for t in(72.1,72.28,72.46):add(F,t,paperS(),.7)
imp(72.5,.8);P_([(72.5,69),(73.2,73),(73.9,76)],.12)
# 23 folhas
drone(74.5,5.3,[33,45,46],.24,560,.1);P_([(74.7,57),(75.6,60),(76.4,64)],.12);add(F,75.3,paperS(),.6);rise(75.9,1.1,.2);imp(77.0,.9);heart(77.2,78.6,.55,.45);bm(78.52,.7);add(F,78.55,hit(.12,200,1800,35),.5);coro(78.6,[57,61,64,69],1.3,.12)
# 24 caixa
add(F,80.3,clank(2600),.3);add(F,80.5,clank(2900),.18);imp(80.62,1);add(F,80.62,hit(.2,200,2500,16),.8);drone(79.8,3.4,[33,34],.28,420,.1);heart(81.4,82.3,.5,.4);bm(82.6,.7)
# 25 quadros
drone(83.2,6.1,[33,45,46],.24,520,.1);[add(F,t,pop(),.25) for t in(83.55,84.1,84.65)];catraca(83.5,86.2,.09,.09);luz(84,2.3,.07);P_([(83.4,57),(84.4,60),(85.4,58)],.12);catraca(86.4,88,.12,.07);rise(87.3,.95,.1);bm(88.34,.9);sting(88.4,.9,.07)
# 27 cubo
arp(89.5,92.6,.25,[57,60,64,60],.13,8);[add(F,t,pop(),.3) for t in(90.35,91.15,92.15)];drone(89.3,7.6,[33,45],.18,520,0);add(F,92.68,whoosh(.45),.35);add(M,92.9,pad([45,52,57,60],2.2,.3,.5,0,900),.34);P_([(92.9,64),(93.8,62),(94.5,60)],.13);add(F,94.95,whoosh(.45),.35);luz(95.0,1.2,.09);bm(96.22,.6)
# 28 colares
mar(97,99.8,.05);grilo(97.4,99.7,.014);arp(97.1,99.6,.25,[57,64,69,64,61,64],.13,0);coro(97.1,[45,52,57,61],2.6,.18);luz(98.6,1.1,.1)
# 29 varginha
q=tt(1.6);add(F,99.8,np.sin(2*np.pi*np.cumsum(900-620*(q/1.6))/sr)*env_(1.6,.3,.1)*.6+bp(nz(1.6),900,5000)*env_(1.6,.8,.1)*.4,.11);imp(101.35,1.6);add(F,101.35,thunder(),.45);zumb(101.4,3,.13);coro(101.5,[45,46,52,57],2.9,.24);add(M,101.55,bell(),.09);heart(102,104.3,.7,.45);imp(103.1,.9);grilo(102.4,104.4,.01)
# 30 corredor
[add(F,t,step(),.6) for t in np.arange(104.55,107.7,.45)];drone(104.35,8.2,[33,34,40],.27,480,.15);P_([(104.6,57),(105.6,56),(106.9,52)],.13)
# 31 gavetas
for i,t in enumerate((108.3,109.4,110.28,111.2)):add(F,t-.06,clank(900+120*i),.14);add(F,t-.05,hit(.1,150,1200,40),.5);bm(t-.03,.6);add(M,t,gt(45+[0,1,6,7][i],1.2),.14)
# 32 a chave
add(M,112.5,pad([33,45,52],7.2,.5,1.2,.15,640),.32);heart(112.8,118.9,.85,.42);P_([(112.8,69),(113.6,72),(114.95,70),(115.8,69),(116.6,64),(117.7,57)],.12,3.6)
for t in(114.6,115.3,116.1,116.9):add(F,t,clank(2300),.14);add(M,t,pizz(81,.5),.07)
[add(F,t,clank(2600+200*R_()),.035) for t in np.arange(117.5,119.2,.16)];luz(117.6,1.8,.06,1)
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
for i,(ty,*q) in enumerate(json.load(open('../op5/tr.json'))):
    c=Kc[i+1];d=q[0] if q else .1
    if ty in('whip','drop','trav','flip','cubo'):add(F,c-d/2,whoosh(d),.42)
    elif ty=='disco':rise(c-d/2,d/2,.4)
    elif ty in('in','out','iris','rosto'):add(F,c-d/2,lp(whoosh(d),1800),.4)
    elif ty=='agua':mar(c-.5,c+.5,.35);add(F,c-d/2,lp(whoosh(d),900),.9)
    elif ty=='porta':add(F,c-d/2,lp(whoosh(d),1400),.5);add(F,c-d/2,panela(150),.2)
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
for a in range(0,115,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,118.8,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw10.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('op5/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
