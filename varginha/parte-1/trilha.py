import numpy as np,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sr=48000;D=63.4;N=int(sr*D);r=np.random.default_rng(7);T=np.arange(N)/sr
raw=subprocess.run(['ffmpeg','-v','error','-i','narracao.mp3','-f','f32le','-ac','1','-ar',str(sr),'-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32);v=np.zeros(N);v[:len(x)]=x[:N]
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
# --- musica por emocao
add(M,0,pad([33,45,52],9,1,1.2,cut=500),.35)                                    # misterio
for i,n in enumerate([69,72,76,75,69,72,77,76]):add(M,.3+i*1.02,piano(n),.09)
for i in range(11):add(M,8.7+i*.33,pizz(45 if i%2==0 else 52),.13)                 # ponteiro
add(M,8.6,pad([45,52,57],6.2,.4,.8,cut=700),.16)
ch=[[60,64,67],[67,71,74],[69,72,76],[65,69,72]];b=.27;k=0                         # alegre
for t in np.arange(14.5,21.1,b):
    c=ch[(k//6)%4];pt=[0,1,2,1,2,1][k%6];add(M,t,pizz(c[pt]+12),.15)
    if k%6 in(0,3):add(M,t,pizz(c[0]-24+12,1),.2)
    if k%6==4:add(M,t,piano(c[2]+12,1.5),.06)
    add(M,t,hit(.05,6000,12000,90),.05 if k%2 else .025);k+=1
add(M,21.2,pad([45,46,52],2.3,.9,.1,.5,900),.3)                                     # tensao
add(F,23.42,boom(),.75);add(M,23.42,pad([57,58,63,64],1.5,.005,1.3,.3,3500),.5);add(F,23.42,hit(.5,200,3000,9),.35)
for a,d,ns,k_ in[(24.6,5.4,[45,46,57],.17),(29.6,3,[46,47,58,64],.22),(32.1,2.7,[47,48,59,65],.27)]:add(M,a,pad(ns,d,1,.5,.7,1100),k_)
heart(24.6,29.7,.95,.34);heart(29.8,34.5,.75,.4)
n=int(sr*1.3);add(F,34.6,bp(nz(1.3),700,5000)*np.linspace(0,1,n)**3,.3)              # silencio antes dos olhos
add(F,35.96,boom(2),1.0);add(M,35.96,pad([57,58,63,64,70],1.8,.005,1.2,.4,4200),.65)
for i,t in enumerate(np.arange(37.1,38.85,.1875)):                                   # fuga
    add(M,t,boom(.4),.45 if i%2==0 else .22);add(M,t,hit(.08,2000,9000,40),.12);add(M,t,pizz([45,45,48,45,51,45,50,48][i%8],.4),.3)
add(M,37.1,pad([57,58,64],1.8,.02,.2,.6,2500),.28)
for i,(c,t) in enumerate(zip([[57,60,64],[53,57,60],[60,64,67],[55,59,62]],[38.95,40.75,42.55,44.35])):  # triste -> acolhe
    add(M,t,pad([c[0]-12]+c,2.3,.5,.6,cut=750),.22);add(M,t,piano(c[0]-12),.13)
    for j,q in enumerate([0,1,2,1]):add(M,t+j*.45,piano(c[q]+12),.12)
for i,n in enumerate([76,74,72,72,76,79,77,76]):add(M,39.1+i*.9,piano(n+0),.09)
for i,t in enumerate(np.arange(46.1,49.3,.2)):add(M,t,pizz([57,60,64,60,56,59,64,59][i%8]),.15)   # fofoca
for i,t in enumerate(np.arange(49.4,54.3,.24)):                                      # militar
    add(M,t,hit(.1,1200,7000,32),[.2,.06,.1,.06,.2,.1,.1,.06][i%8])
    if i%4==0:add(M,t,boom(.5),.3)
add(M,49.4,pad([33,45,48],2.6,.3,.4,cut=600),.4);add(M,51.8,pad([32,44,47],2.7,.3,.3,cut=700),.42)
add(F,54.38,boom(1.6),.8);add(M,54.4,pad([45,52,57,60],2.1,.01,.9,cut=1800),.4)
add(M,56.4,pad([33,45,52],7,.6,1.5,cut=600),.36)                                     # misterio final
mel=[(57,69),(58.2,72),(59.2,76),(60.2,75),(61.4,69),(62.1,81)]
for t,n in mel:add(M,t,piano(n),.1)
t=tt(6.4);f=440*2**(np.interp(t,[0,1.2,2.4,3.6,5,6.4],[0,3,7,6,0,0])/12);add(M,56.6,np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.5*t)))/sr)*np.clip(t,0,1)*np.clip((6.4-t),0,1),.035)
heart(56.8,61.2,.9,.4);add(F,61.4,boom(1.5),.4)
# --- ambiente e efeitos
w=nz(D);e=lambda a,b,f=.3:np.clip((T-a)/f,0,1)*np.clip((b-T)/f,0,1)
F[:N]+=lp(w,500)[:N]*.05*(.6+.4*np.sin(T*.7))+bp(w,1500,7000)[:N]*(.02*e(3.6,8.6)+.012*e(21.3,29.7)+.024*e(26.8,37)+.035*e(37,38.9,.1)+.012*e(38.9,46)+.045*e(49.4,54.4)+.018*e(56.4,63.4))
for t,k_ in[(3.62,.6),(6.9,.35),(29.76,.55),(52.6,.5)]:add(F,t,thunder(),k_)
add(F,4.75,boom(1),.4);add(F,5.72,boom(),.6)
for i in range(9):add(F,8.75+i*.13,hit(.12,1500,8000,28),.3)
add(F,10,boom(.6),.35);add(F,12.65,boom(.6),.5)
for t in(14.75,15.45,16.25,16.9,46.5,47,47.65,48.2,57.72,59.2,59.95,61.42):add(F,t,pop(),.2)
for t in(8.45,18.55,38.7,49.23,54.26):add(F,t,whoosh(.32),.45)
for t in(12.1,14.3,26.7,31.9,42.4,45.85,56.25,61.1):add(F,t,whoosh(.45),.25)
for a,b_,s,k_ in[(0,3.6,.5,.12),(14.6,18.6,.47,.15),(21.4,23.3,.62,.2),(37.1,38.9,.105,.35),(39,39.8,.12,.3)]:
    for t in np.arange(a,b_,s):add(F,t,step(),k_);add(F,t,hit(.16,2500,8000,18),k_*.35)
add(F,38.86,hit(.35,120,1500,14),.7);add(F,50.52,boom(.8),.75);add(F,50.52,hit(.2,300,3000,22),.4)
en=lp(np.sign(np.sin(2*np.pi*(31*T+.6*np.sin(T*2)))),260);F[:N]+=en*.075*e(49.4,54.35,.7)
ir=nz(1.8)*np.exp(-tt(1.8)*3.2);ir2=nz(1.8)*np.exp(-tt(1.8)*3.2)
def wet(i):
    i=lp(i,4500);w=fftconvolve(M,i)[:N];return w/np.sqrt(np.sum(i**2))*.35
duck=1-.62*np.clip(lp(np.abs(v),4)/.06,0,1)
lv=np.sqrt(np.clip(lp(v**2,1.2),1e-9,None));gn=np.clip((.11/np.maximum(lv,.02))**.65,.6,2.6);v=v*gn
vv=v/np.sqrt(np.mean(v[np.abs(v)>.01]**2))*.17
ch_=[]
for i in(ir,ir2):
    o=vv+duck*((M[:N]+wet(i))*.62+F[:N]*.6);ch_.append(np.tanh(o*np.clip((D-T)/.45,0,1)))
bed=duck*(M[:N]*.62+F[:N]*.6)
for a in range(0,63,4):
    s=slice(a*sr,(a+4)*sr);print(a,'voz-cama dB %.1f'%(20*np.log10(np.sqrt(np.mean(vv[s]**2))/np.sqrt(np.mean(bed[s]**2)))),end=' | ')
wavfile.write('raw2.wav',sr,(np.stack(ch_,1)*.92*32767).astype(np.int16))
