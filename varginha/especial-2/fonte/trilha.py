import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=108.7;N=int(sr*D);r=np.random.default_rng(12);T=np.arange(N)/sr
x=np.load('../sp2/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0, 2.2, 6.35, 7.7, 10.2, 12.6, 14.25, 18.65, 21.45, 25.1, 29.35, 33.6, 37.15, 41.05, 43.6, 47.25, 51.15, 53.45, 56.8, 58.6, 64.45, 69.65, 72.25, 77.4, 80.5, 86.0, 90.8, 97.9, 110.7]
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
def moo(t,k=.12,f=150,d=1.1):
    q=tt(d);fr=f*(1+.28*np.sin(np.pi*np.clip(q/d,0,1))-.12*q/d);s=np.sign(np.sin(2*np.pi*np.cumsum(fr)/sr))*.5+((np.cumsum(fr)/sr)%1-.5);add(F,t,(bp(s,250,520)+.5*bp(s,800,1300)+.4*lp(s,200))*env_(d,.15,.35),k)
def casco(a,b,n,k=.3):[add(F,t,lp(hit(.1,90,900,40),700),k*(.5+R_()*.6)) for t in np.sort(a+(b-a)*r.random(n))]
def relogio(a,b,st,k=.16):[add(F,t,tick(1700 if i%2 else 2100),k) for i,t in enumerate(np.arange(a,b,st))]

def caixa(seq,k=.09,tort=0):
    # caixinha de musica; tort desafina e balanca
    for i,(t,n) in enumerate(seq):
        q=tt(1.6);f=hz(n)*(1+tort*.012*np.sin(i*2.3));w=np.sin(2*np.pi*f*q+tort*.9*np.sin(2*np.pi*5*q))+.35*np.sin(2*np.pi*f*3.01*q)*np.exp(-q*6);add(M,t,w*np.exp(-q*3.2),k)
def fone(t,k=.12):add(F,t,ring(),k);add(F,t+.42,ring()[:int(.38*sr)],k)
def dimdom(t,k=.13):[add(F,t+a,np.sin(2*np.pi*f*tt(1.3))*np.exp(-tt(1.3)*3.2)+.3*np.sin(2*np.pi*2*f*tt(1.3))*np.exp(-tt(1.3)*5),k) for a,f in((0,660),(.34,523))]
def ranger(t,d=.9,k=.06):q=tt(d);add(F,t,bp(np.sign(np.sin(2*np.pi*np.cumsum(95+70*q+25*np.sin(q*21))/sr)),300,1800)*env_(d,.1,.2)*(.5+.5*np.sin(q*47)),k)
# 1 acorda
imp(.03,1.2);viol(.05,2.1,.13,[57,58,57,64,57,58,65,64],.13);[add(F,t,lp(hit(.16,120,800,18),700),.5) for t in(.15,.45,.75,1.4,1.7)];drone(0,2.3,[33,45],.25,520)
# 2 homens na porta
imp(2.25,1);drone(2.2,4.3,[33,34,40],.4,460,.2);[add(F,t,step(),.9) for t in np.arange(3.1,4.4,.18)];heart(3,6.2,.55,.45);dimdom(4.72);sting(5.1,1.2,.13)
# 3 fita
add(F,7.55,hit(.06,400,4000,60),.8);add(F,6.75,pop(),.25);add(F,7.0,pop(),.3)
# 4 etiqueta
drone(7.7,2.5,[33,45,52],.26,640,.1);add(F,8.05,bp(nz(.7),900,4200)*env_(.7,.2,.3),.06);add(F,8.6,tick(1300),.6);P_([(8.2,57),(8.6,64),(9.2,69)],.13);imp(8.95,.9)
# 5 envelope
drone(10.1,2.6,[33,34,45],.34,520,.15);add(F,10.5,bp(nz(.8),300,2500)*env_(.8,.2,.3),.07);imp(11.3,1);heart(10.6,12.5,.6,.4);add(M,11.3,gt(33,2),.4)
# 6 titulo
imp(12.64,1.5);add(F,12.64,thunder(),.4);coro(12.6,[45,52,57,60],1.7,.28);imp(12.98,1.1);imp(13.2,1.1);P_([(12.64,57),(12.95,60),(13.2,64),(13.6,69)],.14);zumb(12.6,1.7,.11)
# 7 reporteres
arp(14.3,18.6,.2,[57,60,64,67,64,60],.15,8);drone(14.3,4.5,[33,45],.18,620);[cam_(t,.18) for t in(14.7,15.3,15.9,16.6,17.1,17.7,18.2)];F[int(14.3*sr):int(18.5*sr)]+=bp(nz(5),300,1100)[:int(18.5*sr)-int(14.3*sr)]*.035*(.6+.4*np.sin(tt(4.2)[:int(18.5*sr)-int(14.3*sr)]*9));[add(F,t,paperS(),.45) for t in(15.13,16.01,16.89)]
# 8 noite
grilo(18.7,21.5,.02);relogio(18.9,20.4,.25,.16);drone(18.6,3,[33,45,46],.25,520,.1);add(M,20.4,bell(),.15);add(F,18.84,pop(),.25);add(F,20.4,pop(),.3);[bm(t,.6) for t in(20.1,20.5,20.9)]
# 9 quatro homens: tres batidas
ranger(21.45,.75,.07);imp(21.6,1.3);imp(22.77,1.3);imp(23.78,1.3);drone(21.5,3.8,[33,34,40],.38,440,.2);sting(21.65,1.4,.12)
# 10 entrando
[add(F,t,lp(step(),1200),1.1) for t in np.arange(25.2,29.2,.42)];drone(25.1,4.4,[33,34,45],.32,480,.15);heart(25.4,29.2,.6,.42);viol(26.8,29.2,.3,[45,46,45,48],.1);add(F,25.35,pop(),.25);ranger(27.7,1,.03)
# 11 particular
relogio(29.5,33.5,.5,.24);add(F,29.9,bp(nz(1),900,4000)*env_(1,.2,.3),.06);add(F,31.0,tick(900),.7);add(F,31.06,lp(hit(.2,80,600,16),500),.7);drone(29.4,4.3,[33,45,46],.24,480,.1)
# 12 falsa docura
caixa([(33.7+i*.24,n) for i,n in enumerate((76,79,84,79,77,81,84,81,76,79,83,79,77))],.07,1.2);drone(33.6,3.7,[45,46],.18,520,.2)
# 13 sonho
caixa([(37.2+i*.22,n) for i,n in enumerate((72,76,79,84,79,76,74,77,81,86,81,77,76,79,84,88,84))],.075);add(M,37.2,pad([48,55,60,64],3.9,.4,.3,0,1300),.4);[add(F,t,pop(),.25) for t in(37.2,37.65,38.1)];add(F,38.85,bp(nz(1.6),1500,6000)*env_(1.6,.3,.5)*np.abs(np.sin(tt(1.6)*22)),.03);passaro(39.1);passaro(40.2)
# 14 mao fecha
rise(41.0,.75,.16);imp(41.85,1.4);[add(F,41.85+i*.06,paperS(),.5) for i in range(4)];drone(41.9,1.9,[33,34],.35,420,.2);add(F,42.35,clank(900),.18);imp(42.35,.5)
# 15 frio
heart(43.8,47.1,.8,.55);drone(43.6,3.8,[33,34],.22,300,.1);add(M,45.1,bell(),.05)
# 16 balanca
ranger(47.5,1.2,.045);ranger(49.3,1.1,.045);drone(47.3,4,[33,45,52],.22,640,.1);P_([(47.9,57),(49.05,60),(50.35,58)],.14);imp(49.05,.9);imp(50.35,1.2);[add(F,47.95+i*.1,tone(3100+i*190,.2,18),.05) for i in range(5)];luz(50.3,1.1,.1,.55)
# 17 coracao
heart(51.2,53.4,.46,.62);drone(51.1,2.5,[33,34,40],.3,460,.25);P_([(51.4,57),(52.2,56),(52.9,52)],.12)
# 18 coragem
drone(53.5,1.5,[33,45],.2,420);P_([(53.7,57),(55.85,64),(56.0,69)],.13);heart(53.7,54.8,.55,.4)
# 19 a gente volta
drone(56.8,1.5,[33,34],.34,420,.2);imp(57.0,1.1);sting(57.4,.8,.13);add(F,58.3,lp(hit(.4,60,900,9),700),1.4);imp(58.3,1.1)
# 20 imprensa: orgulho
add(M,58.6,pad([45,52,57,61,64],5.8,.5,.5,0,1100),.42);arp(58.9,64.3,.22,[57,61,64,69,73,69,64,61],.13,8);[cam_(t,.22) for t in(58.7,59.2,59.9,60.5,61.3,62.0,62.6,63.3,63.9)];P_([(58.8,69),(60.1,73),(61.0,76),(62.0,81),(63.6,76)],.13);imp(61.95,.5);add(F,61.9,paperS(),.35);add(F,61.02,pop(),.3);F[int(58.7*sr):int(64.3*sr)]+=bp(nz(6),300,900)[:int(64.3*sr)-int(58.7*sr)]*.025
# 21 professor: piano
P_([(64.6,57),(65.1,64),(65.6,69),(66.2,68),(66.8,64),(67.4,65),(68.0,64),(68.6,60),(69.1,57)],.15,3.5);add(M,64.5,pad([45,52,57,60],5,.6,.6,0,800),.3);[lapis(t,.3,.08) for t in(65,65.5,66,66.5,67)];add(F,64.75,pop(),.25);add(F,66.05,pop(),.25)
# 22 telefone
[fone(t,.075) for t in(69.75,70.75,71.65)];viol(69.8,72.2,.15,[57,58,57,60,57,58,61,58],.13);drone(69.6,2.8,[33,34,46],.3,520,.25);[add(F,t,pop(),.3) for t in(69.95,70.55,71.2)];heart(69.9,72.2,.4,.4)
# 23 tristeza
add(M,72.3,pad([45],5.2,.6,.8,0,560),.4);P_([(72.5,69),(73.4,68),(74.4,64),(75.5,60),(76.7,57)],.14,4);imp(76.72,.6);add(F,76.7,hit(.2,200,2500,16),.3);gota(73.8,.06);gota(75.2,.05)
# 24 seguida
grilo(77.4,80.5,.012);[add(F,t,step(),.7) for t in np.arange(77.5,80.4,.36)];[add(F,t,lp(step(),700),1.5) for t in np.arange(77.68,80.4,.36)];drone(77.3,3.3,[33,34,40],.4,460,.2);viol(77.5,80.4,.18,[45,46,45,49],.13);heart(78,80.4,.5,.45)
# 25 sem prova
F[int(80.5*sr):int(86*sr)]+=bp(nz(6),350,1000)[:int(86*sr)-int(80.5*sr)]*.05*(.6+.4*np.sin(np.linspace(0,11,int(86*sr)-int(80.5*sr))));drone(80.5,5.5,[33,45,51],.2,560,.1);[(imp(t,.42),add(F,t,hit(.2,200,2500,16),.25)) for t in(81.47,82.5,83.72)];P_([(80.8,57),(84.5,60),(85.1,64)],.12)
# 26 tema das meninas
add(M,85.9,pad([45,52,57,61,64],5,.5,.6,0,1200),.44);arp(86.1,90.6,.25,[57,61,64,69,73,69,64,61],.1,8);P_([(86.2,69),(87.4,73),(88.1,76),(89.0,81),(89.9,76),(90.3,73)],.14,4);luz(87.3,.9,.025,1.5);passaro(86.5);passaro(88.9);add(F,88.0,pop(),.25);add(F,89.45,pop(),.25)
# 27 zoologico
grilo(90.9,97.9,.014);drone(90.8,7.1,[33,34,45],.32,480,.15);ranger(91.5,1.4,.06);moo(92.3,.07,240,.5);moo(95.3,.1,88,1.2);[add(F,t,tone(1500-i*90,.16,14),.04) for i,t in enumerate((93.0,93.2,93.4))];imp(94.35,1);sting(94.35,1.5,.13);heart(94.4,97.7,.55,.45);add(F,96.2,pop(),.3);imp(96.5,1)
# 28 cheque
dimdom(98.12,.16);imp(98.15,.9);drone(97.9,5,[33,45,46],.26,460,.1);add(F,100.4,bp(nz(1.4),1200,6000)*env_(1.4,.15,.6),.08);imp(101.95,1.1);heart(99.5,105.3,.85,.45);coro(102,[33,34,45,52],3.4,.24)
[add(F,t,tick(1100),.4*(1-i*.08)) for i,t in enumerate(103.35+np.cumsum([0,.16,.17,.19,.21,.24,.28,.33]))];P_([(103.3,57),(105.1,58)],.12);imp(106.05,1.5);add(M,106.1,bell(),.13);[add(F,t,tick(1500),.3) for t in(107,107.5,108)];imp(106.4,.7);drone(106,2.7,[33,34],.3,360,.1)
# silencios de verdade
for a,b,k in((54.95,55.7,.12),(56.35,56.95,.1),(58.05,58.55,.15),(105.35,106.0,.15)):
    g_=1-(1-k)*np.clip((np.arange(len(M))/sr-a)/.15,0,1)*np.clip((b-np.arange(len(M))/sr)/.12,0,1);M*=g_;F*=g_
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
for i,(ty,*q) in enumerate(json.load(open('../sp2/tr.json'))):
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
for a in range(0,105,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,107,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw12.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('sp2/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src,re.S).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
