import re,json,shutil,os,numpy as np
S='/tmp/claude-0/s/691884781064/scratchpad/';F=open(S+'hf/op4/film.js').read()
i=F.index('const NS=S5.length');head,tail=F[:i],F[i:]
assert head.count('const S5=[')==1;head=head.replace('const S5=[','const S4=[')
head,n=re.subn(r'const MOV=\[\[.*?\]\];','const MOV='+(open('mov.json').read() if os.path.exists('mov.json') else '[]')+';',head,flags=re.S);assert n==1
assert "m=='choro'?-3:9" in head;head=head.replace("m=='choro'?-3:9","m=='choro'||o.ri?-3:9")
K=[0,3.55,6.25,7.6,10.55,12.9,15.08,16.5,18.92,23.69,27.1,31.84,33.58,35.38,41.3,45.25,48.72,51.64,56.28,60.44,64.68,68.62,72.0,74.49,79.77,83.18,86.28,89.28,97.0,99.69,104.35,107.7,112.5,121];END=119.5;N=33
assert len(K)==N+1
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*(N-1);assert len(TR)==N-1
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+open('cap.json').read().strip()+';\n')
o=S+'hf/op5/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op4/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op4/'+x,o)
open(o+'film.js','w').write(head+open('e5.js').read()+tail)
h=open(S+'hf/op4/index.html').read();assert '130.9' in h;open(o+'index.html','w').write(h.replace('130.9',str(END)))
v=np.load('p5.npy');n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)])
open(o+'env.js','w').write('const ENV='+json.dumps([round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)])+';')
