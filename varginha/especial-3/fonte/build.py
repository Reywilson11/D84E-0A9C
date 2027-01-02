import re,json,shutil,os,numpy as np
def meio():
    D='../sp2/';L=lambda f:open(D+f).read()
    a=L('e7a.js');k="const DU=()=>K5[SI+1]-K5[SI]";assert k in a;a=a.replace(k,"let DUo=0;const DU=()=>DUo||K5[SI+1]-K5[SI]")
    c=L('e7b.js').replace('const S5=','const S7=').replace('K5[','K7[').replace("cz(F2,.3)","cz(SEN,.3)")
    M=json.load(open('mapa.json'));m='const M8='+json.dumps({x[0]:[x[1],x[3]] for x in M})+',K7='+json.dumps(json.load(open(D+'k.json'))[0])+';\n'
    return L('e6pre.js')+L('e6a.js')+L('e6b.js')+a+m+open('e8a.js').read()+c+open('e8b.js').read()
S='/tmp/claude-0/s/691884781064/scratchpad/';F=open(S+'hf/op5/film.js').read()
i=F.index('const NS=S5.length');head,tail=F[:i],F[i:]
assert head.count('const S5=S5b')==1;head=head.replace('const S5=S5b','const S5P=S5b')
head,n=re.subn(r'const MOV=\[\[.*?\]\];','const MOV='+(open('mov.json').read().strip() if os.path.exists('mov.json') else '[]')+';',head,flags=re.S);assert n==1
K,END=json.load(open('k.json'));N=28
assert len(K)==N+1
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*(N-1);assert len(TR)==N-1
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+open('cap.json').read().strip()+';\n')
o=S+'hf/sp3/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op5/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op5/'+x,o)
open(o+'film.js','w').write(head+meio()+tail)
h=open(S+'hf/op5/index.html').read();assert '119.5' in h;open(o+'index.html','w').write(h.replace('119.5',str(END)))
if os.path.exists('voz.npy'):
    v=np.load('voz.npy');n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)]);E_=[round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)]
else:E_=[round(.25+.4*abs(np.sin(j*.7)),2) for j in range(int(END*30)+1)]
open(o+'env.js','w').write('const ENV='+json.dumps(E_)+';')
