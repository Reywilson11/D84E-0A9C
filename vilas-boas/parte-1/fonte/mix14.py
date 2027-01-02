import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=117.5;N=int(sr*D);r=np.random.default_rng(14);T=np.arange(N)/sr
x=np.load('../vb1/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0, 2.97, 5.14, 9.18, 12.4, 14.24, 19.14, 20.84, 24.25, 29.15, 34.22, 39.66, 41.58, 45.74, 47.34, 53.2, 57.26, 60.16, 65.93, 69.56, 74.57, 78.41, 80.99, 85.43, 88.75, 93.7, 109.75, 117.5]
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

M8={m[0]:m for m in json.load(open('../vb1/mapa.json'))}
def w_(c,raw):return M8[c][1]+raw-M8[c][3]
def festa(a,b,k,cut=380):
    # festa do outro lado da parede: baile abafado
    d=b-a;L=np.zeros(int(sr*(d+2)));st=.24
    for i,q in enumerate(np.arange(0,d,st)):
        n=(45,52,57,52,43,50,55,50)[(i//2)%8];add(L,q,pizz(n,.5),.5 if i%2==0 else .25)
        if i%4==0:add(L,q,boom(.35),.7)
        if i%4==2:add(L,q,hit(.09,1200,6000,40),.35)
        m=(69,72,76,74,72,69,67,69,71,74,77,76,74,71,69,67)[(i)%16];add(L,q,pizz(m,.35),.3)
    F_=lp(L,cut)[:int(sr*d)];add(F,a,F_*env_(d,.4,.5),k)
def palmas(a,b,k,cut=900):
    for t in np.arange(a,b,.42):add(F,t,lp(hit(.12,600,5000,35),cut),k);add(F,t+.02,lp(hit(.1,500,3000,40),cut),k*.7)
def resp(t,k=.1,d=1.1):q=tt(d);add(F,t,bp(nz(d),160,700)*np.sin(np.pi*q/d)**2,k);add(F,t+d+.15,bp(nz(d),110,480)*np.sin(np.pi*q/d)**2,k*1.2)
def freada(t,k=.05,d=.9):q=tt(d);f=1250-350*q/d;add(F,t,(np.sin(2*np.pi*np.cumsum(f)/sr)+.5*np.sin(2*np.pi*np.cumsum(f*1.51)/sr)+.3*bp(nz(d),900,3000))*env_(d,.08,.4),k)
def fosforo(t,k=.3):add(F,t,hit(.5,1500,8000,9),k)
def chave(t,k=.5):add(F,t,tick(900),k);add(F,t+.03,lp(hit(.08,90,700,40),700),k*1.4);q=tt(.5);add(F,t,np.sin(2*np.pi*(120-90*q)*q)*np.exp(-q*9),k*.5)
def corda(a,ns,d,k):add(M,a,pad(ns,d,d*.45,d*.3,.35,1700),k)

W=w_
def morre(t,d=1.0,k=.16,f=40):
    q=tt(d);fr=f*(1-.75*(q/d)**1.5);ph=2*np.pi*np.cumsum(fr)/sr;add(F,t,lp(np.sign(np.sin(ph))*(.6+.4*(np.sin(ph*.25)>-.2)),300)*env_(d,.02,.2),k)
def partida(t,d=.55,k=.2):
    q=tt(d);add(F,t,bp(np.sign(np.sin(2*np.pi*(15*q)))*nz(d)[:len(q)]*.5+np.sign(np.sin(2*np.pi*(70+20*np.sin(2*np.pi*13*q))*q)),120,1600)*(.5+.5*np.sin(2*np.pi*13*q))*env_(d,.02,.12),k)
def grito(a,d,k,f0=620,f1=1500):q=tt(d);f=f0+(f1-f0)*(q/d)**2;add(F,a,(np.sin(2*np.pi*np.cumsum(f)/sr)+.5*np.sin(2*np.pi*np.cumsum(f*1.06)/sr))*(q/d)**1.6*env_(d,.1,.05),k)
def estranho(t,k=.09):q=tt(.4);add(F,t,bp(np.sign(np.sin(2*np.pi*np.cumsum(130+50*np.sin(2*np.pi*9*q))/sr)),200,1100)*env_(.4,.04,.15),k)
def terra_(t,k=.5):add(F,t,lp(hit(.12,90,1600,35),1100),k)
def vento_(a,b,k=.07):F[:N]+=bp(nz(D),200,900)[:N]*(.5+.5*np.sin(T*1.1))*k*np.clip((T-a)/.5,0,1)*np.clip((b-T)/.5,0,1)
# 1 susto: motor engasga, farol apaga
motor(0,.35,42,.12);morre(.3,.95,.2);imp(.5,.8);choque(1.75,.35,.1);imp(1.98,1.5);add(F,2.0,lp(hit(.3,80,900,14),600),.8);vento_(2.0,3.0,.08)
# 2 panico
[terra_(t,.8) for t in(2.98,3.14,3.3)];imp(3.02,1.1);sting(2.98,1.9,.13);viol(3.0,5.1,.13,[45,46,52,51],.14);heart(3.1,5.1,.36,.5);resp(3.3,.14,.4);ranger(3.5,.6,.05)
# 3 desamparo: a luz engole
luz(5.1,4.0,.12);drone(5.1,4.1,[33,40,45],.4,520,.2);coro(5.2,[57,60,64],3.8,.24);zumb(5.2,4,.12);rise(7.9,1.25,.26);[terra_(t,.35) for t in np.arange(5.3,8.4,.45)];imp(W('c3',7.84),1.1)
# 4 curiosidade: paginas
[add(F,W('c4',8.9)+i*.14,paperS(),.5*(1-i*.05)) for i in range(8)];P_([(9.4,57),(9.9,60),(10.4,64),(10.9,69)],.13);add(M,9.3,pad([45,52],3,.4,.6,0,700),.26);add(M,W('c4',10.92),bell(),.16);add(F,W('c4',10.35),pop(),.25)
# 5 lataria
imp(12.45,1);add(F,12.46,clank(700),.25);add(F,12.6,clank(520),.15);imp(13.2,.6);add(F,13.2,clank(430),.16);drone(12.4,1.9,[33,45],.3,560,.1)
# 6 arrepio: tres vezes
vento_(14.2,19.1,.1);drone(14.2,4.9,[33,34],.32,420,.15);[(imp(W('c6',14.48)+i*.53,.75),P_([(W('c6',14.48)+i*.53,n)],.15,3)) for i,n in enumerate((57,56,52))];heart(16.2,18.2,.7,.5);luz(W('c6',16.6),2.0,.05,.5);imp(W('c6',17.9),.9);rise(18.3,.8,.18)
# 7 titulo
imp(19.16,1.6);add(F,19.2,thunder(),.4);imp(19.4,.8);coro(19.14,[45,52,57,60],1.8,.32);motor(19.3,20.7,36,.1);viol(19.2,20.8,.15,[57,60,64,60],.17);luz(19.6,1.2,.07)
# 8 calma: viola caipira
V=[57,64,69,73,76,73,69,64];viol(20.9,24.3,.21,V,.15);add(M,20.9,pad([45,52,57,61],3.5,.5,.5,0,900),.24);passaro(21.3);passaro(22.6);add(F,W('c8',19.5),pop(),.3);gota(W('c8',20.2),.08)
# 9 carinho: familia
viol(24.3,29.2,.21,[62,69,74,78,74,69,57,64,69,73,69,64],.16);add(M,24.3,pad([50,57,62,66],2.5,.5,.5,0,1000),.26);add(M,26.7,pad([45,52,57,61],2.5,.5,.6,0,1000),.26);[add(F,t,panela(f),.06) for t,f in((24.7,900),(25.9,1200),(27.3,800),(28.4,1100))];[riso(t,.1) for t in(25.0,26.4,27.9)];add(F,W('c9',22.5),pop(),.25);passaro(27)
# 10 sossego: motor ritmado, dia e noite
motor(29.2,34.2,30,.1);viol(29.2,31.9,.25,[57,64,69,64],.14);P_([(32.0,69),(32.7,64),(33.4,61)],.12,3);add(M,31.6,pad([45,52,57,61],2.7,.7,.6,0,700),.26);grilo(32.0,34.3,.018);add(F,W('c10',29.4),pop(),.2)
# 11 estranheza: grilos param
grilo(34.3,W('c11',34.1),.022);P_([(34.6,64),(35.6,61),(36.6,57)],.1,3);add(M,34.3,pad([45,52],2.8,.6,.8,0,600),.2);luz(W('c11',34.2),2.9,.1,2);add(M,W('c11',34.2),pad([69,70,76],2.7,.5,.4,.3,2200),.12);imp(W('c11',34.3),.5);drone(W('c11',34.2),2.5,[33,34],.24,400,.2)
# 12 medo
luz(39.6,2.0,.08,2);drone(39.6,2,[33,34,40],.3,440,.3);ranger(39.8,.8,.05);heart(39.7,41.5,.55,.5);resp(39.7,.08,.4)
# 13 pavor: zumbido por cima
q=tt(4.1);add(F,41.6,(np.sin(2*np.pi*np.cumsum(150+70*np.sin(np.pi*q/4.1))/sr)+.5*np.sin(2*np.pi*np.cumsum(300+150*np.sin(np.pi*q/4.1))/sr))*(.6+.4*np.sin(2*np.pi*7*q))*env_(4.1,.5,.1),.13);luz(42.6,3.1,.1,2);drone(41.6,4.1,[33,34,45],.38,500,.4);corda(42,[69,70,75],3.7,.15);[add(F,W('c13',39.5)+i*.11,tone(1900+R_()*1600,.4,9),.04) for i in range(22)];heart(42,45.7,.45,.5);ranger(43.6,.6,.05)
# 14 silencio
imp(W('c14',42.02),1.1);add(F,46.95,pop(),.15)
# 15 alerta
motor(47.4,53.2,32,.1);viol(47.5,50.4,.25,[57,64,69,64],.11);grilo(47.4,50.5,.015);add(F,47.7,pop(),.25);imp(W('c15',46.14),1.1);luz(W('c15',46.1),2.6,.1);drone(W('c15',46.0),2.6,[33,34,45],.34,480,.3);sting(W('c15',46.1),2,.06)
# 16 coragem: perseguicao
viol(53.2,57.3,.115,[45,52,57,52,46,53,58,53],.17);[terra_(t,.65) for t in np.arange(53.3,57.2,.28)];[bm(t,.5) for t in np.arange(53.25,57.2,.56)];[(add(F,W('c16',q)-.05,whoosh(.45),.5),grito(W('c16',q),.3,.05,700,1700)) for q in(49.7,50.9)];luz(53.2,4,.07);drone(53.2,4,[33,45],.26,520,.1)
# 17 inquietacao
resp(57.5,.2,.4);resp(58.6,.17,.4);luz(57.3,W('c17',53.5)-57.25,.09);imp(W('c17',53.64),1);add(F,W('c17',53.5),lp(whoosh(.3),1500),.5);P_([(59.2,57),(59.7,52)],.13,3)
# 18 solidao
motor(60.3,65.9,26,.055);vento_(60.1,66,.09);P_([(60.6,64),(61.7,60),(62.8,57),(63.9,52)],.14,4);add(M,60.2,pad([45,52],5.7,1,.8,0,520),.26);add(M,W('c18',56.48),bell(),.13);imp(W('c18',58.7),.8);add(F,60.4,pop(),.2)
# 19 tensao subindo sem parar
grito(65.9,3.65,.07,300,1500);drone(65.9,3.7,[33,34,40,46],.4,700,.3);[imp(W('c19',q),k) for q,k in((60.0,.6),(61.1,.9),(62.1,1.3))];heart(66,69.5,.42,.6);luz(66.2,3.3,.1);viol(66.9,69.5,.14,[57,58,57,63],.12)
# 20 assombro
imp(69.62,1.4);zumb(69.6,5.1,.24);coro(69.6,[45,51,57,60,66],5,.36);luz(69.6,5,.1,.5);motor(69.6,74.5,34,.05);vento_(69.7,74.5,.14);imp(W('c20',66.0),.8);add(F,W('c20',66.0),pop(),.25)
# 21 susto: pes de metal e pouso
[add(F,W('c21',67.7)+i*.28,clank(f),.22) for i,f in enumerate((620,540,460))];q=tt(.9);add(F,W('c21',67.7),bp(np.sign(np.sin(2*np.pi*np.cumsum(70+90*q)/sr)),150,1500)*env_(.9,.1,.1),.09);zumb(74.5,2.6,.2);drone(74.5,3.9,[33,34,40],.4,480,.3);rise(W('c21',69.6),.8,.25);imp(W('c21',70.45),1.9);add(F,W('c21',70.45),thunder(),.5);add(F,W('c21',70.5),clank(300),.25)
# 22 desespero
[partida(t,.5,.22) for t in(78.45,79.1,79.75,80.35)];heart(78.5,80.95,.33,.6);viol(78.45,80.95,.11,[57,58,57,56],.15);drone(78.4,2.6,[33,34,45],.38,560,.4);luz(78.4,2.6,.08);morre(80.5,.5,.12,30)
# 23 panico
viol(81,W('c23',76.15),.11,[45,52,46,53],.18);[terra_(t,.75) for t in np.arange(81.05,83.9,.24)];[bm(t,.6) for t in np.arange(81.05,83.8,.48)];drone(81,4.4,[33,34,45],.34,560,.2);[add(F,t,step(),.5) for t in np.arange(82.4,83.9,.17)];imp(W('c23',76.2),1.6);sting(W('c23',76.2),1.5,.13);ranger(W('c23',76.3),.7,.07);estranho(W('c23',76.7),.08);heart(84.1,85.4,.36,.6)
# 24 luta perdida
add(F,W('c24',77.75),whoosh(.3),.6);imp(W('c24',78.0),1.5);terra_(W('c24',78.02),1.2);[imp(W('c24',78.95)+i*.24,1) for i in range(3)];[estranho(t,.09) for t in(86.9,87.4,88.0)];viol(85.5,88.7,.12,[45,46,51,46],.16);drone(85.4,3.4,[33,34,39],.42,560,.35);coro(87,[57,60,63],1.8,.24)
# 25 dedos soltando, porta
luz(88.7,2.4,.07);ranger(88.9,.9,.07);ranger(89.8,.5,.06);corda(88.8,[57,58,64],2.5,.26);drone(88.7,2.5,[33,34],.34,460,.3);a0=W('c25',81.72);[(add(F,a0+.25+i*.17,tone(420-i*45,.2,22)+.5*hit(.2,500,3000,50),.35),P_([(a0+.25+i*.17,64-i*3)],.14,1.5)) for i in range(4)];imp(W('c25',83.0),.35);add(F,W('c25',83.05),lp(hit(.5,90,1200,7),900),.3);imp(W('c25',83.85),1.6);add(F,W('c25',83.85),clank(260),.35)
# 26 convite
w6=lambda s:W('c26',200+s)
heart(w6(4.1),w6(6.1),.5,.6);drone(w6(3.9),2.5,[33,40],.3,460,.2);imp(w6(5.08),.7)
for s,n in((6.54,57),(7.48,58)):add(F,w6(s),paperS(1.2),.5);add(F,w6(s),clank(1500),.1);P_([(w6(s),n)],.16,3)
zumb(w6(6.2),2,.1);vento_(w6(8.2),w6(11.3),.16);motor(w6(8.3),w6(11.1),30,.05);[terra_(w6(s),.5) for s in np.arange(8.5,10.9,.42)];add(M,w6(8.2),pad([45,52,57],3.1,.5,.5,0,620),.24);P_([(w6(10.6),60)],.13,3.5)
imp(w6(11.26),.9);heart(w6(11.3),w6(12.3),.5,.8);rise(w6(11.9),.45,.16)
for a,b,q in((12.4,14.75,[45,52,57,52]),(17.68,19.9,[45,52,57,60])):
    for k,s in enumerate(np.arange(a,b,.22)):add(M,w6(s),pizz(q[k%4],.5),.3)
    [bm(w6(s),.55) for s in np.arange(a,b,.44)]
imp(w6(12.42),.9);add(F,w6(13.62),pop(),.45);add(F,w6(13.66),clank(700),.16);add(M,w6(13.62),pad([57,61,64,69],1.1,.05,.6,0,2200),.3)
imp(w6(14.84),.8);viol(w6(14.9),w6(17.5),.11,[57,58,57,56],.14);luz(w6(14.9),2.5,.06);add(F,w6(16.6),pop(),.45);sting(w6(16.62),1,.09)
add(F,w6(17.7),whoosh(.3),.4);[add(F,w6(17.9)+i/2.2,tick(1500),.3) for i in range(5)];imp(w6(18.6),.6);rise(w6(19.0),.9,.18)
# 27 gancho
zumb(109.77,7.2,.1);drone(109.77,7.1,[33,40,45],.28,520,.1);add(M,109.87,pad([69,76,81],6.9,1.5,.3,.15,2600),.09);imp(W('c27',90.4),.8);q=tt(1.9);add(F,W('c27',92.9),bp(nz(1.9)[:len(q)],300,2600)*env_(1.9,.4,.7),.16);add(F,W('c27',92.9),clank(380),.2);luz(W('c27',93.0),3.8,.08);imp(W('c27',93.8),.7);heart(113.2,116.4,.55,.55);grito(115.3,1.4,.05,500,1300);rise(115.6,1.2,.25);imp(116.8,1.6)
# silencios de verdade
for a,b,k in((W('c14',42.05)+.25,47.05,.02),(18.9,19.12,.15),(W('c17',53.9),W('c17',54.05)+.3,.3),(W('c21',70.2),W('c21',70.43),.1),(W('c25',84.25),93.45,.08),(117.15,117.5,.3)):
    g_=1-(1-k)*np.clip((np.arange(len(M))/sr-a)/.12,0,1)*np.clip((b-np.arange(len(M))/sr)/.12,0,1);M*=g_;F*=g_
w=nz(D);F[:N]+=lp(w,500)[:N]*.025*(.6+.4*np.sin(T*.7))
for i,(ty,*q) in enumerate(json.load(open('../vb1/tr.json'))):
    c=Kc[i+1];d=q[0] if q else .1
    if ty in('trav','flip','cubo'):add(F,c-d/2,whoosh(d),.42)
    elif ty in('iris','rosto'):add(F,c-d/2,lp(whoosh(d),1800),.4)
    elif ty=='porta':add(F,c-d/2,lp(whoosh(d),1400),.5);add(F,c-d/2,panela(150),.2)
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
for a in np.arange(0,116.8,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw14.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('vb1/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src,re.S).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
