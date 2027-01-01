import re,json,shutil,os,numpy as np
S='/tmp/claude-0/s/691884781064/scratchpad/'
f=open(S+'hf/op2/film.js').read()
i0=f.index('// ===== PARTE 2: gente nova');i1=f.index('const RES=()',i0);head=f[:i0];p2=f[i0:i1];tail=f[f.index('const NS=S5.length'):]
# tira recortes da parte 1 (O2,O3,O37) que nao sao usados
p2=p2[:p2.index('// recortes da parte 1')]
c1=open(S+'op2/c1.js').read();c2=open(S+'op2/c2.js').read()
def pega(src,n,m):
    x=src.index(f'\n// {n} ')+1;x=src.index('\n',x)+1;e=src.index(f'\n// {m} ',x);return src[x:e].strip().rstrip(',')
O='const O18=%s;\n'%pega(c1,18,19)
r=pega(c2,44,45);assert 'talk(t,137.05,140.5)' in r;O+='const O44=%s;\n'%r.replace('talk(t,137.05,140.5)','(T<5?talk(T,3.38,4.72):.4)')
O+='const O45=%s;\n'%pega(c2,45,46)
K=[0,3.3,4.78,9.45,10.9,13.1,16.5,18.35,25.15,28.55,33.35,37.2,41.95,44.6,50.4,52.1,56.9,62.05,65.3,69.6,71.6,75.75,81.75,85.6,91.6,95.35,100.45,106.05,109.2,115.2,123.25,125.5,128.0,134.6];END=134.3
assert len(K)==34
CAP=json.load(open('cap.json')) if os.path.exists('cap.json') else [[0,.01,'']]
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*32
assert len(TR)==32
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+json.dumps(CAP,ensure_ascii=False)+';\n')
x="else if(ty=='iris')";assert tail.count(x)==1
tail=tail.replace(x,"else if(ty=='disco'){const q=k<.5;paint(A,q?j:j+1,t);put(A,1,1);const r=q?eio(k*2)*1500:lerp(1500,122,eio(k*2-1));G.fillStyle='#020507';G.beginPath();G.arc(540,q?lerp(-300,560,eio(k*2)):552,r,0,7);G.fill();G.strokeStyle='rgba(150,185,200,.35)';G.lineWidth=8;G.stroke()}"+x)
o=S+'hf/op3/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op2/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op2/'+x,o)
open(o+'film.js','w').write(head+p2+O+open('d1.js').read()+open('d2.js').read()+tail)
h=open(S+'hf/op2/index.html').read();assert '153.2' in h;open(o+'index.html','w').write(h.replace('153.2',str(END)))
v=np.load('p3.npy');n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)])
open(o+'env.js','w').write('const ENV='+json.dumps([round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)])+';')
