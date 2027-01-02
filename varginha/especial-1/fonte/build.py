import re,json,shutil,os,numpy as np
S='/tmp/claude-0/s/691884781064/scratchpad/';F=open(S+'hf/op5/film.js').read()
i=F.index('const NS=S5.length');head,tail=F[:i],F[i:]
assert head.count('const S5=S5b')==1;head=head.replace('const S5=S5b','const S5P=S5b')
head,n=re.subn(r'const MOV=\[\[.*?\]\];','const MOV='+(open('mov.json').read().strip() if os.path.exists('mov.json') else '[]')+';',head,flags=re.S);assert n==1
K=[0,4.5,5.95,8.0,10.84,12.55,16.75,19.85,23.6,26.95,30.85,33.1,37.35,40.5,42.95,47.95,51.0,54.6,58.3,63.1,66.0,69.6,71.2,76.9,82.2,85.15,89.6,95.5,108];END=106.3;N=28
assert len(K)==N+1
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*(N-1);assert len(TR)==N-1
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+open('cap.json').read().strip()+';\n')
o=S+'hf/sp1/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op5/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op5/'+x,o)
open(o+'film.js','w').write(head+''.join(open(x).read() for x in('e6pre.js','e6a.js','e6b.js'))+tail)
h=open(S+'hf/op5/index.html').read();assert '119.5' in h;open(o+'index.html','w').write(h.replace('119.5',str(END)))
v=np.load('voz.npy');v=v if v.ndim==1 else v[:,0];n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)])
open(o+'env.js','w').write('const ENV='+json.dumps([round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)])+';')
