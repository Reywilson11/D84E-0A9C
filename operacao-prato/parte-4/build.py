import re,json,shutil,os,numpy as np
S='/tmp/claude-0/s/691884781064/scratchpad/'
f=open(S+'hf/op3/film.js').read();d1=open(S+'op3/d1.js').read();d2=open(S+'op3/d2.js').read()
i0=f.index('// ===== PARTE 3: gente nova');i1=f.index("// recortes da parte 2 (O18",i0);head=f[:i1];tail=f[f.index('const NS=S5.length'):]
head=re.sub(r'const O(18|44|45)=',r'const Ox\1=',head)
def pega(src,n,m):
    x=src.index(f'\n// {n} ')+1 if not src.startswith(f'// {n} ') else 0;x=src.index('\n',x)+1;e=src.index(f'\n// {m} ',x);return src[x:e].strip().rstrip(',')
O=''.join(f'const Q{n}=%s;\n'%pega(d2,n,n+1) for n in(20,21,31))
K=[0,1.64,5.62,7.72,9.15,11.15,13.85,16.05,17.9,22.45,25.98,33.7,36.8,40.35,45.55,52.45,58.2,64.95,69.95,78.35,86.2,92.55,96.95,99.45,103.6,108.35,111.4,117.85,121.4,123.75,132];END=130.9
assert len(K)==31
CAP=json.load(open('cap.json'))
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*29
assert len(TR)==29
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+json.dumps(CAP,ensure_ascii=False)+';\n')
def ren(h):
    for n in('rio','mata','corridor','stamp','etq','drama'):
        assert h.count(f'function {n}(')==1,n;h=h.replace(f'function {n}(',f'function {n}_0(')
    for n in('noite','estr','quart'):
        k=len(re.findall(rf'(?<![\w.]){n}=\(',h));assert k==1,(n,k);h=re.sub(rf'(?<![\w.]){n}=\(',f'{n}_0=(',h)
    i=h.index('function cam(');j=h.index('\n',i);return h[:i]+h[j+1:]
head=ren(head);x="else if(ty=='disco')";assert x in tail
tail=tail.replace("if(ty=='whip')","if(TX[ty])TX[ty](j,k,t,TR[j]);else if(ty=='whip')",1)
assert 'g=ctx;' in tail;tail=tail.replace('g=ctx;','g=ctx;SI=i;',1)
o=S+'hf/op4/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op3/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op3/'+x,o)
open(o+'film.js','w').write(head+open('prof.js').read()+O+open('e1.js').read()+open('e2.js').read()+tail)
h=open(S+'hf/op3/index.html').read();assert '134.3' in h;open(o+'index.html','w').write(h.replace('134.3',str(END)))
v=np.load(S+'op3/p4f.npy');n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)])
open(o+'env.js','w').write('const ENV='+json.dumps([round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)])+';')
