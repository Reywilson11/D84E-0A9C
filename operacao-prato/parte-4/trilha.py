import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=130.9;N=int(sr*D);r=np.random.default_rng(12);T=np.arange(N)/sr
x=np.load('../op3/p4f.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0,1.64,5.62,7.72,9.15,11.15,13.85,16.05,17.9,22.45,25.98,33.7,36.8,40.35,45.55,52.45,58.2,64.95,69.95,78.35,86.2,92.55,96.95,99.45,103.6,108.35,111.4,117.85,121.4,123.75,132]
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
drone(0,1.7,[33,34],.3,360,.2);heart(.05,1.5,.7,.5);rise(1.1,.5,.24)
imp(1.68,1.5);add(F,1.68,thunder(),.35);zumb(1.6,4.1,.15);add(M,1.7,pad([21,33,34,40],3.9,.4,.3,.3,700),.6);coro(1.8,[45,46,52,57],3.7,.22);imp(3.3,.7);imp(4.05,.9);heart(2.4,5.5,.8,.45)
imp(5.62,1.1);sting(5.64,2,.2);heart(5.75,7.6,.38,.45);luz(6.1,1.6,.12)
# 4 rebobina
q=tt(1.35);add(F,7.74,(bp(nz(1.35),1500,6000)*.8+.3*np.sin(2*np.pi*np.cumsum(500+1500*q+240*np.sin(q*60))/sr))*env_(1.35,.04,.1)*(.6+.4*np.sin(2*np.pi*19*q)),.17);add(F,9.07,hit(.06,400,4000,60),.8)
# 5 PARTE 4
imp(9.2,1.3);add(F,9.2,thunder(),.3);drone(9.2,2.1,[33,45,52,57],.42,1300);luz(9.3,1.9,.13);P_([(9.25,69),(9.8,76),(10.4,75)],.12);mar(9.2,11.2,.06)
# 6 filmou
catraca(11.2,13.8,.077,.12);drone(11.15,2.8,[33,45,52],.28,700,.1);luz(12.1,1.7,.13,1);coro(12.1,[57,61,64,69],1.7,.2);arp(11.3,13.6,.15,[57,61,64,69,64,61],.1,0)
# 7 PARE
drone(13.85,2.1,[33,34],.28,420,.1);heart(13.95,14.9,.45,.5);imp(14.92,1.5);add(F,14.92,hit(.35,200,2500,10),1.1);add(F,15.0,hit(.3,1500,8000,12),.5);sting(14.95,1,.25);[add(F,15.05+i*.07,tick(1600-90*i),.18) for i in range(10)]
# 8 titulo
imp(16.1,1.35);add(F,16.1,thunder(),.32);zumb(16.1,1.8,.1);drone(16.1,1.85,[33,45,52,57],.44,1400);P_([(16.15,69),(16.5,76),(16.9,75),(17.3,81)],.13);mar(16.05,17.9,.09);[gota(t,.12) for t in(16.6,17.0,17.45)]
# 9 quartel
add(F,17.6,panela(160),.25);chuva(17.9,22.3,.02);[add(F,t,step(),.55) for t in(18.1,18.5,18.9,19.3)];[tecla(t,.15) for t in np.sort(17.95+1.5*r.random(16))];drone(17.9,4.5,[33,45,46],.25,560,.1);[add(F,t,tick(1700),.1) for t in np.arange(19.6,22.3,.5)];P_([(18.1,57),(19.6,60),(20.4,58)],.11);add(F,20.25,pop(),.25)
# 10 rede
grilo(22.5,26.2,.02);mar(22.5,26,.04);arp(22.6,25.9,.25,[45,52,57,60,57,52],.14,6);drone(22.5,3.5,[33,45],.18,520,0);[add(F,t,lp(hit(.5,200,700,6),600),.3) for t in(23.3,24.6)]
# 11 desceu
imp(26.05,1);luz(26.0,7.7,.14,1);zumb(26.0,7.7,.09);add(F,26.1,bp(nz(7.4),400,2400)*env_(7.4,.3,.4),.03);add(F,27.9,lp(whoosh(.8),1800),.5);imp(28.0,.8);coro(28.0,[45,52,57,61],5.6,.24);rise(28.4,.8,.2);imp(29.2,1.1);heart(29.3,33.5,.75,.45);P_([(29.3,69),(30.3,70),(31.65,76),(32.72,75)],.12)
# 12 palma
drone(33.75,1.6,[33,45,46],.26,520,.2);heart(33.85,35.3,.42,.45);imp(35.37,1.3);sting(35.4,1.3,.25);luz(35.4,1.4,.14,.5)
# 13 corre e rio
[add(F,t,step(),.9) for t in np.arange(36.85,38.05,.185)];arp(36.85,38.0,.12,[45,46,45,51],.2,4);riseq=0
add(F,38.08,bp(nz(.9),300,3000)*np.exp(-tt(.9)*5),1.1);add(F,38.08,boom(1),.9);mar(38.2,40.4,.1);heart(38.5,40.3,.6,.55);luz(38.3,2,.11);[gota(t,.09) for t in(38.6,39.0,39.35,39.7)]
# 14 dez horas
drone(40.35,5.2,[33,45,51],.24,560,.1);grilo(40.4,45.4,.018);mar(41,45.6,.09);[add(F,t,tick(1900+(i%2)*350),.2) for i,t in enumerate(np.arange(42,45.2,.16))];P_([(40.5,57),(42.3,60),(43.3,58),(44.3,57)],.11);[add(F,t,lp(bp(nz(.7),120,500)*np.sin(np.pi*tt(.7)/.7),500),.25) for t in(42.9,44.4)]
# 15 a coisa
add(M,45.77,bell(),.1);mar(45.6,52.4,.06);rise(46.0,.9,.25);imp(46.95,1.2);zumb(46.3,6.2,.17);add(M,46.9,pad([21,33,34,40],5.6,.8,.6,.25,700),.6);coro(47.5,[45,46,52],4.9,.2);heart(47,52.2,.8,.42);[add(M,51.0+i*.1,pizz([69,73,76,81][i%4],.4),.07) for i in range(12)];imp(50.23,.7)
# 16 bola
add(F,52.5,whoosh(.9),.3);arp(52.6,55.2,.18,[57,61,64,61,57,64,69,64],.14,8);drone(52.5,2.9,[33,45],.18,520,0);add(F,55.0,pop(),.3);imp(55.38,.8);catraca(55.4,58.3,.077,.13);add(M,55.45,pad([45,52,57,61,64],2.8,.3,.5,.1,1900),.34);P_([(55.5,69),(56.1,73),(57.1,76),(57.4,81)],.13);imp(57.1,1)
# 17 volta azul
add(M,58.4,bell(),.09);luz(58.9,6.1,.15,1.1);zumb(58.9,6.1,.1);imp(60.38,1);coro(60.3,[45,52,57,61],4.6,.22);mar(58.2,65,.05);P_([(61.2,69),(62,70),(63.05,76)],.11);add(F,63.1,lp(hit(.15,80,600,20),500),1);add(F,63.1,whoosh(.9),.2)
# 18 tres minutos
luz(65,4.9,.12,1.1);drone(65,4.9,[33,34],.24,400,.2);[add(F,t,tick(2300),.24) for t in np.arange(65.1,67.6,.5)];heart(65.1,69.8,.75,.5);sting(67.65,1.9,.13)
# 19 apaga, de pe, estrondo
add(F,70.3,hit(.06,600,6000,70),.9);q=tt(.9);add(F,70.3,np.sin(2*np.pi*np.cumsum(190*np.exp(-q*3))/sr)*env_(.9,.01,.5),.4);grilo(70.8,72.9,.014);drone(71.5,5,[21,33,34],.4,420,.3);imp(72.83,1.2);imp(73.71,1.4);add(F,73.71,thunder(),.3);zumb(72.5,4,.15);rise(75.2,1.25,.45);imp(76.44,1.5);add(F,76.44,thunder(),.55);add(F,77.75,thunder(),.5);add(F,76.44,hit(1.6,40,500,3),.6);[gota(t,.05) for t in np.linspace(76.9,78.1,6)]
# 20 palpite
fogoS(78.5,81.05,.32);grilo(78.5,81,.014);P_([(78.6,57),(79.1,61),(79.8,64),(80.5,62)],.14,3.4);coro(78.5,[45,52,57],2.6,.13)
add(F,81.05,lp(whoosh(.7),1800),.4);arp(81.2,86.1,.3,[57,64,69,64,61,64],.13,6);coro(81.2,[45,52,57,61],5,.16);passaro(81.6);passaro(82.6);passaro(83.2);add(F,83.7,bp(nz(2.3),900,4500)*(.5+.5*np.sin(2*np.pi*2.2*tt(2.3)))*env_(2.3,.2,.3),.05);[gota(t,.07) for t in np.arange(83.8,86,.28)]
# 21 inverte
add(F,86.2,whoosh(1.0),.35);luz(86.8,2.5,.12,.75);coro(86.3,[45,52,56,61],3,.2);P_([(87,69),(87.7,68),(88.4,64)],.12);drone(89.25,3.3,[33,45],.2,440,0);P_([(89.4,57),(90.1,56)],.12);imp(91.03,.6);imp(91.55,.9)
# 22 auditorio
catraca(92.5,97,.09,.11);drone(92.5,4.5,[33,45,46],.26,520,.1);luz(92.7,4.2,.06);P_([(92.8,57),(93.7,60),(94.9,58),(95.8,57)],.12);add(F,95.2,lp(hit(.3,150,800,9),700),.3)
# 23 ordem
add(F,96.95,hit(.08,500,6000,50),1);imp(97.0,.8);drone(97,2.5,[33,34],.3,420,0);add(F,97.5,paperS(),.6);imp(98.46,1.6);add(F,98.46,hit(.3,200,2500,12),1);[add(M,98.5,gt(n,1),.2) for n in(45,51,57)]
# 24 chuva
chuva(99.45,103.7,.05);add(M,99.5,pad([45,52,57,60],4.2,.6,.8,0,900),.42);P_([(99.7,69),(100.5,67),(101.3,64),(102.0,62),(102.8,57)],.15,3.6);add(F,101.55,hit(.1,200,1500,35),.5);add(F,100.95,thunder(),.14)
# 25 latas
[add(F,t,step(),.5) for t in np.arange(103.8,107.2,.56)];[add(F,t,clank(1100+150*R_()),.1) for t in np.arange(103.9,107.2,.56)];drone(103.6,4.7,[33,45,46],.24,500,0);P_([(103.8,57),(104.9,56),(106.0,52)],.12);add(F,106.0,paperS(),.6);rise(107.3,.6,.15);imp(107.93,1.5);add(F,107.93,panela(140),.5);add(F,107.93,hit(.7,80,1500,5),.9)
# 26 anos
[add(F,t,tick(1800),.14) for t in np.arange(108.5,110.2,.25)];P_([(108.5,64),(109.05,62),(109.6,60)],.13);coro(108.4,[45,52,57],1.9,.16);add(F,110.35,hit(.06,1500,8000,70),.5);add(F,110.75,clank(1500),.35);add(F,110.85,hit(.15,150,1500,20),.9)
# 27 vaza
drone(111.4,6.5,[33,45],.22,480,.1);luz(112.6,5.2,.1,.75);rise(113.5,.95,.25);coro(114.4,[57,61,64,69],3.5,.24);add(F,114.5,paperS(),.6);imp(116.42,1.3);add(F,116.42,thunder(),.3);P_([(116.45,69),(116.8,76),(117.2,75)],.12)
# 28 telefone
add(F,118.05,ring()[:int(.95*sr)],.07);drone(119.1,2.3,[33,34],.22,360,.1);heart(119.2,121.4,.8,.42);imp(120.35,.9);add(F,121.35,hit(.08,400,3500,45),.9)
# 29 linha
add(F,121.45,bp(nz(2.3),700,2600)*env_(2.3,.1,.2),.012);drone(121.4,2.4,[33,45],.18,400,0);P_([(121.7,57),(122.6,56)],.1)
# 30 a resposta
add(M,123.75,pad([33,45,52],7,.5,1.2,.15,640),.32);P_([(124,69),(124.5,72),(125.5,70),(126.3,69),(127.2,64),(128.4,57)],.12,3.6);add(F,125.72,hit(.2,200,2500,18),.8);imp(125.75,.9);heart(125.9,130.4,.85,.38);add(F,128.35,pop(),.35);[add(F,t,tick(2600),.16) for t in np.arange(128.7,130.5,.87)]
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
for i,(ty,*q) in enumerate(json.load(open('../op4/tr.json'))):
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
for a in range(0,126,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,130.2,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw9.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('op4/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
