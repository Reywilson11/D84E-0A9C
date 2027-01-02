import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=106.3;N=int(sr*D);r=np.random.default_rng(12);T=np.arange(N)/sr
x=np.load('../sp1/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0,4.5,5.95,8.0,10.84,12.55,16.75,19.85,23.6,26.95,30.85,33.1,37.35,40.5,42.95,47.95,51.0,54.6,58.3,63.1,66.0,69.6,71.2,76.9,82.2,85.15,89.6,95.5,108]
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
# 1 flashback: muro
imp(.05,1.3);add(F,.05,thunder(),.35);zumb(0,4.5,.12);add(M,0,pad([33,34,40,45],4.6,.2,.2,.3,800),.55);viol(.1,4.4,.16,[45,46,45,52,45,46,53,52],.15);heart(.3,4.4,.42,.5);imp(2.6,1);sting(2.62,1.7,.16)
# 2 rebobina
add(F,5.9,hit(.06,400,4000,60),.8)
# 3 porteira
add(M,5.95,pad([45,52,57,61],2.3,.2,.5,0,1100),.42);P_([(6.05,69),(6.5,73),(6.9,76)],.13);imp(6.15,.9);q=tt(.9);add(F,7.15,bp(np.sign(np.sin(2*np.pi*np.cumsum(95+70*q+25*np.sin(q*21))/sr)),300,1800)*env_(.9,.1,.2)*(.5+.5*np.sin(q*47)),.07);passaro(6.3);passaro(7.6)
# 4 relogio para tras
relogio(8.1,10.7,.13,.17);drone(8,2.9,[33,45,46],.3,560,.1);P_([(8.2,69),(8.8,65),(9.4,62),(10.1,57)],.13);rise(9.9,.85,.17)
# 5 titulo
imp(10.95,1.5);add(F,10.95,thunder(),.4);zumb(10.9,1.7,.12);coro(10.9,[45,52,57,60],1.7,.26);P_([(10.95,57),(11.2,69),(11.45,72),(11.75,76)],.14);imp(11.4,.8);luz(11.6,1,.07,.7)
# 6 estrada
motor(12.6,19.0,46,.06);arp(12.6,16.7,.22,[57,61,64,69,64,61],.15,8);add(M,12.5,pad([45,52,57,61],4.4,.4,.5,0,1000),.34);P_([(12.7,69),(13.7,73),(15.4,76)],.12);passaro(13.5);passaro(15);add(F,12.72,pop(),.3);add(F,13.02,pop(),.25)
# 7 queda
q=tt(2.2);add(F,16.95,(np.sin(2*np.pi*np.cumsum(1150-760*(q/2.2)**1.5)/sr)*.5+bp(nz(2.2),600,4000)*.7)*np.linspace(.1,1,len(q))**1.6,.11);drone(16.7,2.5,[33,34,45],.32,520,.2);viol(17,19,.14,[45,46,48,49],.13);imp(19.12,1.1);add(F,19.3,thunder(),.4);fogoS(19.55,20.2,.3)
# 8 aluminio
drone(19.9,3.8,[45,46,57],.22,900,.1);[add(F,20.3+i*.12,clank(2600+180*i),.1) for i in range(7)];P_([(20.4,81),(21,84),(21.9,80),(22.6,85)],.08);heart(21.5,23.5,.6,.38);add(F,21.82,pop(),.25)
# 9 soldado
imp(23.62,1.3);[add(F,t,step(),.9) for t in(23.6,23.78,23.96)];drone(23.6,3.4,[33,34,40],.4,460,.2);heart(24,26.8,.5,.48);bm(25.2,.8);sting(25.25,1.4,.1)
# 10 ufologos
arp(27.1,30.7,.24,[45,52,57,60,57,52],.15,8);drone(27,3.9,[33,45],.16,560);[add(F,t,beep(1250),.04) for t in np.arange(27.3,29,.45)];passaro(27.6);imp(29.25,1.1);P_([(29.3,57),(29.8,53),(30.2,50)],.12)
# 11 sete dias
relogio(30.95,32.5,.07,.14);rise(31.1,1.35,.2);imp(32.45,1);add(M,32.5,bell(),.14);drone(30.9,2.4,[33,45,52],.25,700)
# 12 gado
grilo(33.1,42.9,.012);casco(33.3,37.4,95,.55);moo(33.55,.22,165);moo(35.2,.2,140);moo(36.5,.17,185,.8);viol(33.2,37.3,.15,[45,46,45,52,45,48,46,53],.15);drone(33.1,4.3,[33,34],.3,420,.2);imp(34.94,.9);imp(36.12,.9)
# 13 janela
drone(37.4,3.1,[33,45,46],.24,480,.1);P_([(37.6,57),(38.4,56),(39.0,52)],.13);add(F,38.05,paperS(),.4);rise(38.9,.7,.15);imp(39.64,1.4);sting(39.65,1.3,.3);heart(39.8,42.9,.38,.46)
# 14 acorda
viol(40.6,42.9,.13,[57,58,57,64,57,58,65,64],.13);[add(F,t,lp(hit(.16,120,800,18),700),.55) for t in(40.7,41.0,41.3,42.0,42.3)]
# 15 objeto
zumb(42.8,11,.13);coro(43,[33,45,46,52],4.9,.34);imp(44.5,1.1);add(M,44.5,bell(),.1);luz(44.8,2.8,.06,.55);imp(46.45,.9);grilo(43,53.0,.009)
# 16 casal
viol(48.1,50.9,.34,[45,52,57,52,46,53],.14);drone(48,3.1,[33,45],.18,520);add(F,48.12,pop(),.35);P_([(49.1,64),(49.6,63)],.11)
# 17 fumaca e silencio
F[int(51.0*sr):int(54.4*sr)]+=bp(nz(4),1500,6000)[:int(54.4*sr)-int(51.0*sr)]*.03;coro(51,[45,46,52,57],2.3,.28);add(M,53.95,bell(),.07)
# 18 jornais
passaro(54.9);passaro(55.9);arp(54.8,57.7,.25,[57,60,64,60],.13,8);add(F,55.5,pop(),.25);[add(F,t,paperS(),.5) for t in(54.9,55.2,56.6)];imp(57.95,1.1);drone(54.6,3.8,[33,45],.17,560)
# 19 14 horas
relogio(58.4,63,.19,.16);arp(59.5,63,.19,[45,52,57,61,64,61,57,52],.14,8);drone(58.3,4.9,[33,45,52],.22,700);rise(59.9,.9,.13);imp(60.85,1.2);P_([(60.9,69),(61.4,73),(62.1,76)],.13);add(F,61.42,pop(),.3)
# 20 pedreiro
passaro(63.4);passaro(64.3);[add(F,t,hit(.16,900,5000,20),.22) for t in(63.5,64.0,64.5,65.0)];add(M,63.1,pad([45,52,57,61],2.1,.3,.2,0,900),.3);P_([(63.3,69),(64,73),(64.7,71)],.12);bm(65.2,.9);sting(65.25,.8,.12);add(F,65.35,pop(),.3)
# 21 bombeiros
drone(66,3.7,[33,34,40],.38,460,.2);heart(66.2,69.4,.55,.46);viol(66.1,69.5,.27,[45,46,52,46],.13);[add(F,t,step(),.5) for t in np.arange(66.3,69.4,.38)];add(F,66.25,pop(),.25);q=tt(1);add(F,68.2,lp(np.sign(np.sin(2*np.pi*np.cumsum(70+18*np.sin(q*19))/sr)),420)*env_(1,.2,.4),.14)
# 22 negado
imp(70.35,1.6);add(F,70.35,hit(.2,200,2500,16),.9);drone(69.6,1.7,[33,45],.25,480)
# 23 marcas
add(M,71.3,pad([45,52,57,60],3.9,.5,.5,0,900),.36);P_([(71.5,64),(72.4,67),(73.3,69),(74.1,72),(74.7,71)],.13);grilo(71.4,76.8,.008);[bm(t,.7) for t in(72.95,73.15,73.35)];luz(75.3,1.8,.13,1);coro(75.3,[57,61,64,69],1.7,.3);P_([(75.9,76),(76.15,81),(76.4,85)],.1)
# 24 enxada: humor
viol(77,81.9,.27,[45,52,48,52,46,53,49,53],.17);drone(76.9,5.3,[33,45],.14,560,0);catraca(78.3,78.85,.05,.14);imp(79.95,1.1);add(F,79.95,clank(900),.45);P_([(80.5,64),(80.75,63),(81.0,62),(81.25,57)],.13);add(F,81.02,pop(),.35)
# 25 janelas
[add(F,t,tick(1300),.5) for t in(82.35,82.6,82.9)];drone(82.2,3,[33,45,52],.26,640,.1);P_([(82.4,57),(82.65,60),(82.95,64)],.13);imp(84.5,1.4);add(F,84.5,hit(.2,200,2500,16),.7)
# 26 meninas
add(M,85.2,pad([45,52,57,61,64],4.3,.5,.7,0,1100),.4);arp(85.3,89.4,.25,[57,61,64,69,73,69,64,61],.14,8);[add(F,t,tick(900),.45) for t in(86.02,86.37,86.72)];P_([(86.9,69),(87.4,73),(88,76),(88.8,73)],.13,4);passaro(86.5);passaro(88.3);add(F,88.32,pop(),.25)
# 27 homens de terno
drone(89.7,5.7,[33,34,40],.4,460,.2);[add(F,t,step(),1) for t in np.arange(90.5,91.8,.18)];heart(90.4,95.3,.6,.45);q=tt(.7);[add(F,t,np.sin(2*np.pi*f*tt(.9))*np.exp(-tt(.9)*4),.12) for t,f in((92.1,660),(92.42,523))];sting(92.5,1.6,.16);imp(93.95,1.5);imp(94.28,1);add(F,93.95,thunder(),.35)
# 28 fecho
grilo(95.5,97.7,.02);grilo(99.6,104.8,.006);add(M,95.6,pad([33,45,52],2.2,.4,.1,.1,640),.28);moo(96.5,.13,135,1);bm(97.72,1);heart(98.3,104.9,.72,.5)
for i in range(6):bm(98.95+i*.24,.55);add(M,98.95+i*.24,gt(45+i,1.2),.14)
zumb(99.6,5.9,.17);coro(99.8,[33,34,45,46,52],5.4,.36);imp(100.3,1.4);sting(101.15,1.6,.16);add(M,102.8,bell(),.09);add(F,102.78,pop(),.4);P_([(102.9,57),(103.7,58),(104.5,52)],.12,3.5);rise(104.3,1.1,.13);imp(105.6,1.5);moo(105.15,.07,95,1)
# silencios de verdade
for a,b,k in((53.35,54.45,.06),(97.8,98.85,.12)):
    g_=1-(1-k)*np.clip((np.arange(len(M))/sr-a)/.15,0,1)*np.clip((b-np.arange(len(M))/sr)/.12,0,1);M*=g_;F*=g_
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0

F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
for i,(ty,*q) in enumerate(json.load(open('../sp1/tr.json'))):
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
for a in np.arange(0,105.6,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw11.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op2/film.js').read() if 0 else open('sp1/film.js').read();CAP=json.loads(re.search(r'const CAP=(\[\[.*?\]\]);',src,re.S).group(1))
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
