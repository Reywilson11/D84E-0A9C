import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=116.4;N=int(sr*D);r=np.random.default_rng(13);T=np.arange(N)/sr
x=np.load('../sp3/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0, 2.15, 3.42, 8.8, 10.2, 13.45, 18.05, 19.75, 23.3, 26.1, 30.75, 33.4, 35.75, 39.2, 45.55, 50.25, 54.2, 58.1, 61.95, 65.55, 69.55, 72.05, 76.8, 84.05, 90.0, 93.85, 98.6, 105.3, 116.4]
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

M8={m[0]:m for m in json.load(open('../sp3/mapa.json'))}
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
# 1 quatro homens
imp(.03,1.3);imp(1.08,1.3);drone(0,2.3,[33,34,40],.4,440,.2);viol(.1,2.1,.15,[45,46,45,49],.13)
# 2 a gente volta
drone(2.1,1.5,[33,34],.34,420,.2);add(F,3.35,lp(hit(.4,60,900,9),700),1.2);imp(3.35,1)
# 3 zoologico
grilo(3.5,8.7,.014);drone(3.4,5.4,[33,34,45],.32,480,.15);ranger(4.0,1.3,.06);moo(4.6,.08,240,.5);moo(7.6,.1,88,1.1);imp(6.85,.5);sting(6.85,1.4,.06);heart(6.9,8.7,.5,.5)
# 4 fita
catraca(8.8,10.05,.06,.16);rise(8.8,1.2,.3);add(F,8.9,pop(),.3);add(F,9.2,pop(),.35);add(F,8.8,hit(.06,400,4000,60),.7)
# 5 plaquinha
[add(F,t,clank(f),k) for t,f,k in((10.3,1500,.12),(10.42,1900,.08),(10.9,1300,.07),(11.6,1600,.05),(12.3,1400,.04))];ranger(10.5,1.2,.03);drone(10.2,3.4,[33,45,52],.26,620,.1);P_([(10.35,57),(11.1,60),(11.85,64),(12.5,69)],.13);imp(w_('c5',1.6),.9)
# 6 fora da jaula
drone(13.4,4.8,[33,34,45],.34,460,.15);ranger(w_('c6',6.0),1.2,.1);resp(14.0,.1);resp(16.5,.2,.75);heart(14.2,17.9,.75,.45);imp(w_('c6',6.42),1)
# 7 titulo
imp(18.08,1.5);add(F,18.1,thunder(),.45);coro(18.05,[45,52,57,60],1.8,.28);moo(18.45,.1,74,1.3);[imp(t,.8) for t in(18.28,18.45)];zumb(18.6,1.1,.14);P_([(18.1,57),(18.4,60),(18.7,64),(19.1,69)],.14)
# 8 noite gostosa
grilo(19.8,33.95,.019);[add(M,t,bell(),.12) for t in(20.3,21.3,22.15)];add(M,19.9,pad([45,52,57,61],3.6,.5,.5,0,900),.28);P_([(20.0,69),(20.8,73),(21.5,76),(22.4,73)],.1);passaro(20.6);passaro(21.9);add(F,w_('c8',10.44),pop(),.3)
# 9 restaurante
festa(23.0,26.3,.5,900);riso(24.3,.07);riso(25.4,.08)
# 10 festa por dentro, depois longe
festa(26.1,28.3,.95,3200);palmas(26.2,28.2,.16,3000);riso(26.5,.1);riso(27.5,.1);ranger(27.9,.5,.04);festa(28.2,30.8,.32,420);add(M,28.6,pad([45,52,57,61],2.4,.6,.6,0,800),.2);[add(F,t,step(),.45) for t in np.arange(27.3,29.6,.38)]
# 11 cigarro
festa(30.7,33.9,.24,330);fosforo(30.85,.28);P_([(31.2,69),(31.9,68),(32.5,64)],.1);add(M,30.8,pad([45,52,57],2.8,.6,.6,0,700),.18)
# 12 os grilos param
drone(33.4,2.1,[33,34],.14,330,.1);P_([(33.8,57)],.1)
# 13 a cabeca
imp(35.85,.7);drone(35.95,3.4,[33,34,45],.34,440,.2);heart(36.2,39.1,.65,.45);imp(w_('c13',24.5),1.4);sting(w_('c13',24.5),1.6,.15)
# 14 em partes
corda(39.2,[45,46,52],6.3,.3);drone(39.2,6.4,[33,34],.26,420,.2);[imp(w_('c14',q),.55) for q in(26.44,28.2,30.0)];gota(w_('c14',27.5),.07);gota(w_('c14',28.9),.06);add(F,w_('c14',31.6),bp(nz(.35),2500,8000)*env_(.35,.03,.25),.07)
# 15 capacete
drone(45.5,4.8,[33,45,51],.24,560,.1);P_([(45.7,57),(46.3,60),(46.9,64)],.12);add(F,w_('c15',34.05),paperS(),.5);[add(F,w_('c15',35.5)+i*.09,tone(2300+i*310,.9,6),.05) for i in range(6)];imp(w_('c15',35.5),.9)
# 16 os olhos
imp(50.22,1.2);sting(50.2,1.5,.07);zumb(50.45,3.8,.13);drone(50.4,3.8,[33,34,40],.36,480,.3);motor(52.0,54.1,44,.08);freada(w_('c16',39.45),.05);heart(51,54.1,.45,.5)
# 17 a 19: quase sem musica
heart(54.4,65.4,.95,.62);zumb(54.3,7.6,.07);festa(54.5,62.0,.12,260)
fogoS(54.5,62,.07)
[add(F,w_('c17',q),boom(.6),.5) for q in(40.52,41.7,42.96)]
drone(58.1,4,[33,34],.16,360,.1);[add(F,t,tick(1500+i*60),.4) for i,t in enumerate(np.linspace(w_('c18',46.0),w_('c18',47.5)+.2,6)[:5])];imp(w_('c18',46.1),.5)
festa(62.0,65.6,.5,700);palmas(62.1,65.4,.14,800);riso(63.2,.06);zumb(62.0,3.5,.08)
# 20 dois meses
P_([(65.8,57),(66.5,64),(67.3,65),(68.1,64),(68.9,60)],.14,3.5);relogio(65.9,69.3,.5,.1);motor(66.9,68.9,40,.05);freada(67.7,.025);add(F,65.9,pop(),.25);heart(67.6,69.4,.6,.4)
# 21 apavorada
P_([(69.75,57),(70.4,56),(71.1,53)],.14,3.5);heart(69.8,72,.5,.42)
# 22 zoologico quieto
add(M,72.2,pad([45,52],4.8,.8,.6,0,600),.3);P_([(72.5,64),(73.4,60),(74.6,59)],.11,3.5);[add(F,t,step(),.5) for t in np.arange(72.4,75.1,.42)];passaro(72.8);passaro(73.6);add(F,w_('c22',60.55),clank(700),.25);add(F,w_('c22',60.75),clank(520),.16);add(F,w_('c22',60.6),lp(hit(.3,200,2000,14),1500),.5);add(F,w_('c22',58.58),pop(),.25)
# 23 cinco animais: um interruptor por nome
add(M,76.8,pad([45,52,57],7.2,.8,.9,0,700),.34)
for i,(q,n) in enumerate(zip((62.3,63.25,64.5,65.75),(69,68,64,60))):chave(w_('c23',q),.55);P_([(w_('c23',q)+.08,n)],.16,4)
P_([(w_('c23',66.3),57),(w_('c23',67.3),52)],.17,4);coro(w_('c23',66.1),[45,52,57,60],2.6,.2)
# 24 laboratorio
zumb(84.2,9.4,.035);arp(84.3,89.9,.3,[57,60,64,60,59,62],.09,8);drone(84.1,5.9,[33,45],.2,560,.1);add(F,w_('c24',69.3),paperS(),.5);imp(w_('c24',70.85),.9);add(F,w_('c24',70.88),hit(.2,200,2500,16),.4);[add(F,w_('c24',72.45)+i*.12,paperS(),.35) for i in range(4)];imp(w_('c24',73.38),.45);add(F,w_('c24',73.4),hit(.2,200,2500,16),.15);[gota(t,.05) for t in(85.2,86.1,87.4)]
# 25 veterinario
drone(90,3.9,[33,45,51],.22,520,.1);P_([(90.3,57),(91.6,60),(92.8,58)],.11)
# 26 barbante
drone(93.8,4.9,[33,34,45],.28,480,.15);ranger(w_('c26',78.0),1.0,.06);rise(w_('c26',78.2),.9,.16);add(F,w_('c26',79.12),tone(190,.3,9)+.6*hit(.3,1200,8000,40),.5);imp(w_('c26',79.15),1);[imp(w_('c26',q),.5) for q in(80.3,81.52)]
# 27 tema
add(M,98.5,pad([45,52,57,61,64],6.9,.6,.8,0,1100),.4);P_([(98.8,69),(100.0,73),(100.9,76),(102.1,81),(103.2,76),(104.2,73)],.13,4);[add(F,w_('c27',83.3)+i*.18,paperS(),.4) for i in range(4)];imp(w_('c27',83.05),.35);grilo(101.9,105.3,.012);luz(w_('c27',87.1),.9,.04,.6)
# 28 a sua vez
grilo(105.3,108.5,.01);heart(105.5,113.7,.8,.55);drone(105.2,8.8,[33,34,45],.22,430,.12);festa(105.3,108.4,.15,300);festa(w_('c28',91.55),w_('c28',94.1),.55,1100);riso(w_('c28',92.0),.1);riso(w_('c28',93.1),.09);imp(w_('c28',94.2),.7);zumb(w_('c28',94.1),3.6,.13);fogoS(105.5,113.5,.06);add(F,w_('c28',95.0),pop(),.3);add(F,w_('c28',97.05),lp(tick(500),900),.8)
imp(115.25,.9);add(F,115.3,hit(.7,2500,9000,7),.16);add(M,115.3,gt(33,2),.35)
# silencios de verdade
for a,b,k in((w_('c12',22.85),35.95,.05),(49.75,50.18,.15),(w_('c23',66.15)-.2,w_('c23',66.2),.2),(113.95,114.5,.15)):
    g_=1-(1-k)*np.clip((np.arange(len(M))/sr-a)/.15,0,1)*np.clip((b-np.arange(len(M))/sr)/.12,0,1);M*=g_;F*=g_
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
for i,(ty,*q) in enumerate(json.load(open('../sp3/tr.json'))):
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
for a in np.arange(0,115,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw13.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('sp3/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src,re.S).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
