import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=178.4;N=int(sr*D);r=np.random.default_rng(7);T=np.arange(N)/sr
x=np.load('../op1/voz.npy');v=np.zeros(N);v[:min(N,len(x))]=x[:N]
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
Kc=[0,3.72,5.5,7.9,11.6,13.3,19.9,25.3,27.95,32.0,38.0,42.85,49.25,57.2,61.65,68.6,72.1,75.6,82.05,87.75,90.35,95.5,98.25,105.85,114.75,119.15,122.1,125.0,127.9,131.9,136.95,142.7,148.45,150.05,155.05,159.35,169.4,172.4]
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
# 1 buraquinho
drone(0,3.7,[33,45,46],.36,650,.3);luz(.1,3.5,.17);heart(.3,3.5,.75,.42);rise(2.9,.8,.3)
# 2 panico
imp(3.72,1.1);sting(3.72,1.4,.45);heart(3.9,5.4,.38,.42)
# 3 ilha acesa
drone(5.5,2.4,[33,40,45],.34,800);[add(F,5.7+i*.17+.05*R_(),panela(520+R_()*300),.1) for i in range(12)];fogoS(5.6,7.8,.3);imp(5.55,.8)
# 4 carro
en=lp(np.sign(np.sin(2*np.pi*(38*T+.5*np.sin(T*2)))),240);F[:N]+=en*.07*np.clip((T-7.9)/.3,0,1)*np.clip((9.7-T)/.3,0,1)
arp(8,11.5,.22,[45,52,57,52,45,51,57,51],.17,4);drone(7.9,3.7,[33,45,52],.26,700);add(F,9.52,boom(1.2),.8);rise(10.8,.8,.3)
# 5 titulo
imp(11.62,1.25);add(F,11.6,thunder(),.35);drone(11.6,1.9,[33,45,52,57],.46,1300);P_([(11.65,69),(12.05,76),(12.5,75)],.14);sting(11.95,1.1,.22);luz(11.7,1.6,.12)
# 6 Colares: violao calmo
viol(13.5,19.8,.3,[45,57,60,64,69,64,60,57,41,53,57,60,65,60,57,53,43,55,59,62,67,62,59,55],.2);coro(13.4,[57,60,64],6.4,.16);add(F,15.0,pop(),.22);add(F,14.98,boom(1),.6);P_([(17.4,76),(18.2,74),(18.9,72)],.1)
# 7 dia e noite
viol(20,23.2,.22,[60,64,67,72,67,64,65,69,72,69,65,60],.2);coro(19.9,[60,64,67],3.4,.16);[passaro(t) for t in(20.2,20.45,21.1,22.0,22.2)];fogoS(20.2,25,.15);P_([(23.35,69),(24.1,64),(24.7,60)],.12)
# 8 a estrela
add(M,25.4,pad([57,58],2.5,1.2,.5,.4,900),.2);luz(25.8,2.1,.11,1.5);add(F,26.4,boom(1.6),.85);heart(26.6,27.9,.6,.35)
# 9 barco
drone(28,4,[31,43,46],.34,520,.1)
for a in(28.6,30.1,31.3):q=tt(.6);add(F,a,np.sign(np.sin(2*np.pi*np.cumsum(70+22*np.sin(q*7))/sr))*bp(nz(.6),200,900)*np.sin(np.pi*q/.6),.16)
P_([(28.2,67),(29.4,70),(30.6,66)],.1)
# 10 luto
P_([(32.15,57),(32.15,45),(33.3,60),(34.5,56),(35.4,53),(36.4,52),(37.2,45)],.16,3.6);coro(32,[45,52,57],5.9,.15);add(F,32.2,boom(1.6),.7)
# 11 laudo e cochichos
add(F,38.05,paperS(),.5);add(F,39.1,tone(150,.4,10),.4);drone(38,4.8,[33,45,51],.3,650,.3);[sussurro(39.9+i*.3,.1,5+i%3) for i in range(9)];luz(40.9,1.9,.12);P_([(40.2,68),(41.2,69),(42,75)],.08)
# 12 prensa
for i,t in enumerate(np.arange(42.95,49.1,.21)):add(F,t,hit(.09,150 if i%2 else 900,1200 if i%2 else 4000,35),.35);(i%4==0) and add(M,t,boom(.45),.42)
arp(43,49.1,.21,[45,45,52,45,53,45,51,45],.17);drone(42.85,6.4,[33,45,51],.26,800);[add(F,t,paperS(),.45) for t in(42.95,45.3,46.95)];imp(47.18,.8);imp(48.05,1.05);sting(48.05,1.1,.32)
# 13 os nomes
drone(49.3,7.9,[33,34,45],.32,600,.4);add(F,49.5,bp(nz(7),900,3500)*(np.sin(2*np.pi*.9*tt(7))>.2)*.5,.02);imp(50.35,.85);add(M,50.35,pad([57,58,64],1.3,.01,.9,.4,2000),.28);imp(51.95,.85);add(M,51.95,pad([64,65,71],1.3,.01,.9,.4,2600),.24)
[add(F,t,boom(.5),.9) for t in(54.3,54.75,55.2)];rise(55.0,.85,.32);imp(55.93,1.3);sting(56.5,.9,.32);luz(55.3,1.8,.15)
# 14 vila em vila
for i,t in enumerate(np.arange(57.4,61.5,.24)):add(M,t,pizz(45+i,.5),.18);(i%2==0) and add(M,t,boom(.35),.3)
drone(57.2,4.4,[33,45,46],.32,750,.4);[add(F,t,tone(330-40*i,.35,9),.16) or add(F,t,boom(.6),.45) for i,t in enumerate((58.3,59.3,60.3))];luz(57.4,4,.1);imp(60.75,1)
# 15 cores
drone(61.7,4.2,[45,52,57],.22,700);viol(61.8,63.3,.25,[57,60,64,60],.14)
for t,n in((63.38,[69,73,76]),(64.22,[64,68,71]),(64.98,[57,58,64])):add(M,t,pad(n,.8,.01,.5,.1,2400),.36);add(F,t,boom(.8),.6)
luz(66,2.4,.07,1.5);add(F,66.0,boom(1.2),.4)
# 16 pesca parou
P_([(68.7,57),(69.3,60),(69.9,56),(70.8,57),(71.5,52)],.14,3.2);drone(68.6,3.5,[33,45,52],.26,520);add(F,70.0,boom(1.2),.8)
# 17 fome
P_([(72.2,64),(72.8,60),(73.9,57),(74.5,56),(75.1,52)],.14,3);coro(72.1,[45,52,57],3.5,.15);[add(F,t,bp(nz(.35),1400,3800)*np.sin(np.pi*tt(.35)/.35),.09) for t in(74.0,74.5)]
# 18 casa cheia: reza
coro(75.7,[45,52,57,60],3.3,.26);coro(78.7,[41,53,57,60],3.4,.32);P_([(76,69),(76.9,67),(77.8,64),(79.7,65),(80.6,64),(81.4,60)],.11);[sussurro(75.9+i*.36,.06,3.2) for i in range(16)];add(F,79.76,boom(1.4),.75)
# 19 vigilia
for i,t in enumerate(np.arange(82.15,87.6,.175)):
    add(M,t,boom(.3),.5 if i%4==0 else .2);(t>85.3 or i%4==2) and add(F,t,panela(560 if i%2 else 700),.2 if t>85.3 else .1)
drone(82.05,5.7,[33,45,46],.3,900,.3);fogoS(82.2,87.7,.4);add(F,84.5,whoosh(.5),.4);add(F,86.55,hit(.6,120,5000,14),.75);add(F,86.62,boom(1.2),1);add(F,86.95,lp(hit(.8,120,2000,6),900),.5)
# 20 partida
P_([(87.9,72),(88.4,71),(88.9,67),(89.5,64),(90.0,60)],.16,3.2);coro(87.8,[48,55,60,64],2.7,.24)
# 21 posto
[add(F,t,tick(2100 if i%2 else 1800),.13) for i,t in enumerate(np.arange(90.5,95.4,.5))];[add(F,t,step(),.4) for t in(90.6,90.9,91.2,91.5)];arp(90.5,95.4,.25,[57,60,64,60,55,59,62,59],.13);drone(90.35,5.1,[45,52],.18,700,0);add(F,93.5,pop(),.25)
# 22 duvida
drone(95.5,2.8,[45,52,57],.18,560,0);P_([(95.6,64),(96.5,65),(97.3,60)],.1);add(F,97.35,boom(1),.7)
# 23 marcas
drone(98.3,7.6,[33,45,51],.3,650,.3);[add(F,t,beep(),.05) for t in(98.5,99.4,100.3,101.2,102.1,103)];add(F,98.4,paperS(),.4);imp(100.37,.7);imp(101.7,.8);add(M,101.7,pad([57,58,64],1.3,.02,.9,.4,2000),.24);[add(F,103.35+i*.18,paperS(),.45) for i in range(4)];P_([(103.4,69),(104.3,68),(105.1,63)],.1)
# 24 animais
drone(105.9,8.8,[31,32,43],.32,480,.2);P_([(106.1,60),(107.3,59),(110.9,56),(112.4,51),(113.4,52)],.1,3.6)
for t in(109.45,109.75):q=tt(.16);add(F,t,np.sign(np.sin(2*np.pi*np.cumsum(520-900*q)/sr))*bp(nz(.16),400,2500)*np.sin(np.pi*q/.16)+.4*np.sin(2*np.pi*np.cumsum(480-900*q)/sr)*np.sin(np.pi*q/.16),.22)
add(F,110.9,boom(1.6),.9);imp(112.37,1.05);sting(112.75,1.2,.14);heart(113,114.6,.75,.35)
# 25 padre
[add(F,t,lp(bell(),1800),.13) for t in(114.85,116.6,118.2)];coro(114.8,[45,52,57,60],4.3,.24);luz(116,3,.12);P_([(117.2,69),(118.2,70)],.09)
# 26 sombra
add(M,119.2,pad([33,34,45],2.9,2.4,.15,.3,900),.55);rise(120.3,1.8,.34);heart(119.4,122,.6,.4)
# 27 cilindro
imp(122.12,1.2);add(M,122.1,pad([41,53,57,60,64,71],2.9,.04,1,.1,1900),.46);add(F,122.2,lp(np.sign(np.sin(2*np.pi*55*tt(2.7))),300)*env_(2.7,.6,.8),.08);add(F,123.25,hit(.18,300,3000,22),.6)
# 28 eu vi
coro(125,[45,52,57],2.9,.13);P_([(125.2,69),(127.1,72),(127.5,76)],.12,3.4);heart(125.3,127.8,.85,.28)
# 29 apagao
drone(127.9,4,[33,45,51],.32,700,.2);F[:N]+=np.sin(2*np.pi*120*T)*.022*np.clip((T-128)/.3,0,1)*np.clip((129.7-T)/.2,0,1)
[add(F,129.6+i*.21,hit(.06,900,6000,70),.55) or add(F,129.6+i*.21,boom(.5),.35) for i in range(8)];q=tt(1.9);add(F,129.6,np.sin(2*np.pi*np.cumsum(240*np.exp(-q*1.3))/sr)*env_(1.9,.05,.5),.2);imp(131.25,.9)
# 30 prefeito
luz(133.6,2.2,.11);P_([(132.1,64),(133,65),(134,69),(134.8,76)],.1,3.4);drone(131.9,3.9,[45,52],.2,520,.1);add(F,135.9,boom(1.4),.5)
# 31 volta da abertura
coro(137,[45,52,57],3.2,.16);P_([(137.2,64),(138.3,60),(139.6,57)],.09);luz(139.9,2.9,.17);drone(139.8,2.9,[33,45,46],.36,650,.3);heart(140,142.6,.7,.45);rise(141.7,1,.34)
# 32 choque
imp(142.72,1.3);choque(142.72,.9,.2);sting(142.72,1.5,.5);drone(142.7,5.7,[33,34,45],.36,800,.6);heart(143,148.3,.42,.45);choque(144.6,1.6,.08);q=tt(1.8);add(F,144.5,np.sin(2*np.pi*np.cumsum(140+330*q)/sr)*env_(1.8,.3,.2),.07);imp(146.45,1)
# 33 cuidado
P_([(148.55,65),(149,69),(149.5,72)],.15,3);coro(148.5,[53,57,60,65],1.7,.28);[add(F,t,tick(),.12) for t in np.arange(148.6,150,.14)]
# 34 povoado
add(F,150.1,paperS(),.6);drone(150.05,5,[33,40,45],.28,520,.1);P_([(150.3,57),(151.5,60),(152.5,56),(153.6,52)],.13,3.4);imp(152.05,.75);[add(F,t,hit(.14,150,1500,24),.55) for t in(153.3,154.3)]
# 35 pergunta
drone(155.1,4.3,[33,45,51],.32,700,.3);[add(F,t,tick(2300 if i%2 else 1900),.2) for i,t in enumerate(np.arange(155.15,159.3,.25))];add(F,155.65,boom(1),.8);imp(156.95,.9);luz(157,2.3,.12);[sussurro(155.2+i*.3,.09) for i in range(5)]
# 36 missao
add(F,159.45,ring(),.1);arp(159.5,167.4,.2,[45,45,57,45,56,45,52,51],.18,4);drone(159.4,8,[33,45,52],.26,800);[add(F,161.7+i*.27,step(),.4) for i in range(8)];imp(161.6,.8);add(F,165.0,boom(1.2),.8)
[add(F,t+.2,hit(.16,150,2500,20),.75) or add(M,t+.2,boom(.6),.5) for t in(165,165.5,165.9,166.25)];rise(166.8,.7,.3);imp(167.95,1.35);sting(167.95,1.3,.3);add(M,167.95,pad([33,45,52,57],1.5,.03,.9,0,1500),.45)
# 37 terceira noite
drone(169.4,3,[33,45,46],.34,700,.4);luz(169.9,2.5,.18);heart(169.6,171,.6,.42);add(F,170.86,hit(.05,1500,9000,70),.9);add(F,170.94,hit(.05,1200,7000,80),.7);rise(171.6,.75,.16);add(M,171.0,pad([45,52,57,64],1.6,1,.4,0,1200),.26)
# 38 pergunta final
add(M,172.4,pad([33,45,52],5.6,.5,1.2,.15,640),.38);P_([(172.6,69),(173.3,72),(174,76),(174.75,77),(175.8,63),(176.4,69),(177.1,81)],.12);fogoS(172.5,177.5,.2);heart(172.7,177.4,.9,.32);[add(F,t,pop(),.26) for t in(173.45,174.7,176.75)];add(F,175.8,boom(1.4),.7)
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)

S_=lambda d,n=1:0
F[:N]+=lp(w,500)[:N]*.03*(.6+.4*np.sin(T*.7))
wat=bp(w,300,1400)[:N]*(.55+.45*np.sin(T*1.7))
F[:N]+=wat*(.045*e(17.2,28)+.05*e(28,38)+.03*e(68.6,72.1)+.055*e(87.8,90.3)+.02*e(131.9,136.9)+.045*e(172.4,178))
F[:N]+=bp(w,250,900)[:N]*(.6+.4*np.sin(T*.9))*(.07*e(105.8,114.7)+.08*e(150.1,155)+.04*e(119.2,125))
cr=np.sin(2*np.pi*4300*T)*(np.sin(2*np.pi*23*T)>0)*(np.sin(2*np.pi*1.35*T)>.15)
F[:N]+=cr*(.018*e(5.6,7.8)+.02*e(23.4,31.9)+.014*e(61.7,65.8)+.018*e(114.8,118.9)+.014*e(137.1,140)+.018*e(169.5,171))
for i,(ty,*q) in enumerate(json.load(open('../op1/tr.json'))):
    c=Kc[i+1];d=q[0] if q else .1
    if ty in('whip','drop'):add(F,c-d/2,whoosh(d),.42)
    elif ty in('in','out','iris'):add(F,c-d/2,lp(whoosh(d),1800),.4)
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
for a in range(0,175,5):
    s=slice(a*sr,(a+5)*sr);print(a,'dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
print()
for a in np.arange(0,176,.4):
    s=slice(int(a*sr),int((a+.4)*sr));rv=np.sqrt(np.mean(vv[s]**2));q=20*np.log10(rv/np.sqrt(np.mean(bed[s]**2)))
    if rv>.06 and q<3:print('%.1f:%.1f'%(a,q),end=' ')
wavfile.write('raw6.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
print('\nfaixa da fala:')
A1=bp(vv,300,4000);B1=bp(bed,300,4000)
import re
src=open('../op1/build.py').read();CAP=eval(src[src.index('CAP=[')+4:src.index('\nassert len(K)')])
for a,b,x in CAP:
    s=slice(int(a*sr),int(b*sr));q=20*np.log10(np.sqrt(np.mean(A1[s]**2))/np.sqrt(np.mean(B1[s]**2)));
    if q<9:print('%.1f %.1fdB %s'%(a,q,x))
