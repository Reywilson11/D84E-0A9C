import re,json,shutil,os,numpy as np
S='/tmp/claude-0/s/691884781064/scratchpad/';F=open(S+'hf/sp3/film.js').read()
i=F.index('const NS=S5.length');head,tail=F[:i],F[i:]
j=head.index('const PAPS=some(');l=head.index('\n',j)+1;head=head[:l]
head,n=re.subn(r'const MOV=\[\[.*?\]\];','const MOV='+(open('mov.json').read().strip() if os.path.exists('mov.json') else '[]')+';',head,flags=re.S);assert n==1
M=json.load(open('mapa.json'));K,END=json.load(open('k.json'));N=27;assert len(K)==N+1
mid='const M9='+json.dumps({x[0]:[x[1],x[3]] for x in M})+';\n'+open('v1a.js').read()+open('v1b.js').read()
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*(N-1);assert len(TR)==N-1
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+open('cap.json').read().strip()+';\n')
o=S+'hf/vb1/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op5/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op5/'+x,o)
open(o+'film.js','w').write(head+mid+tail)
h=open(S+'hf/op5/index.html').read();assert '119.5' in h;open(o+'index.html','w').write(h.replace('119.5',str(END)))
v=np.load('voz.npy');n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)])
open(o+'env.js','w').write('const ENV='+json.dumps([round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)])+';')
