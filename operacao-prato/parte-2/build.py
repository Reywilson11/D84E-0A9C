import re,json,shutil,os,numpy as np
S='/tmp/claude-0/s/691884781064/scratchpad/'
f=open(S+'hf/op1/film.js').read()
i0=f.index('// ===== OPERAÇÃO PRATO');head=f[:i0];tail=f[f.index('const NS=S5.length'):]
a=open(S+'op1/a.js').read();b=open(S+'op1/b.js').read();i=a.index('const S5=[');helpers=a[:i];sc=a[i:]
def pega(src,n,m):
    x=src.index(f'\n// {n} ')+1;x=src.index('\n',x)+1;e=src.index(f'\n// {m} ',x);r=src[x:e].strip().rstrip(',');return r
O=''
head="for(const m of['arc','ellipse']){const f=CanvasRenderingContext2D.prototype[m];CanvasRenderingContext2D.prototype[m]=m=='arc'?function(x,y,r,...a){return f.call(this,x,y,Math.max(0,r),...a)}:function(x,y,r,q,...a){return f.call(this,x,y,Math.max(0,r),Math.max(0,q),...a)}}\n"+head
x="else if(ty=='fade')";assert tail.count(x)==1;tail=tail.replace(x,"else if(ty=='foto'){const c=eio(cl(k/.4)),r=eio(cl((k-.35)/.65));if(k<.42){paint(A,j,t);put(A,1,1)}else{paint(B,j+1,t);put(B,1.06-.06*r,1)}G.fillStyle=`rgba(236,218,190,${k<.42?c:1-r})`;G.fillRect(0,0,W,H)}"+x)
x="else if(m=='tenso')limb([[mo-12,42]";assert x in head;head=head.replace(x,"else if(m=='tenso'||m=='serio')limb([[mo-12,42]")
for nm,src,n,m in(('O2',sc,2,3),('O3',sc,3,4),('O37',b,37,38)):
    r=pega(src,n,m)
    if nm=='O2':
        assert 'talk(t,3.8,5.5)' in r;r=r.replace('talk(t,3.8,5.5)','(T<5?talk(T,2.2,3.9):.4)')
    O+=f'const {nm}={r};\n'
K=[0,2.17,3.93,6.87,8.25,10.3,12.65,14.42,16.36,18.95,21.95,26.7,30.0,32.95,35.95,39.6,42.7,45.58,48.95,52.35,56.35,60.05,62.25,67.45,73.12,75.55,78.5,81.5,85.4,88.3,91.25,93.0,96.15,101.45,103.77,107.3,110.85,114.4,116.9,120.75,127.0,130.55,135.17,137.0,140.66,145.45,147.7,153.6];END=153.2
assert len(K)==48
CAP=[(.05,2.1,"Uma ilha inteira *parou de dormir.*"),(2.25,3.85,"— *Eu não consigo* me mexer!"),(4.0,5.25,"E na *terceira noite...*"),(5.55,6.75,"eles *também viram.*"),(8.4,10.1,"Essa é a *parte dois.*"),(10.45,12.45,"Eles foram pra ilha *acalmar o povo.*"),(12.8,14.4,"E acabaram *sem dormir também.*"),
(16.4,18.8,"*Três sargentos* da inteligência da *Aeronáutica.*"),(19.08,19.82,"*Sem farda,*"),(19.88,20.6,"*sem arma...*"),(20.78,21.85,"e com *nome falso.*"),(22.12,23.55,"Contam que, no começo, a suspeita"),(23.6,25.5,"nem era *disco voador.*"),(25.76,26.6,"Era *guerrilha.*"),
(26.88,28.05,"A *base secreta?*"),(28.2,29.9,"A casa do *primo* de um deles."),(30.08,31.35,"*Câmera* de longo alcance,"),(31.4,32.1,"*binóculo,*"),(32.12,32.9,"*gravador.*"),(33.08,34.2,"De dia, *dormiam.*"),(34.36,35.9,"De noite, *olho no céu.*"),(36.08,37.3,"E *anotavam tudo:*"),(37.48,37.95,"*hora,*"),(38.0,38.55,"*altura,*"),(38.6,39.45,"*direção.*"),
(39.83,41.1,"*Vinte e dois* de outubro,"),(41.2,42.6,"*oito e quinze* da noite."),(42.83,43.75,"— *Ali, ali!*"),(43.8,45.48,"— *Fotografa! Fotografa!*"),(45.7,47.15,"Uma luz *cruza o céu,*"),(47.3,48.9,"alta e *rápida demais.*"),(49.08,50.5,"Um *informe secreto* fala em"),(50.55,52.3,"*trinta mil* quilômetros por hora."),(52.53,53.85,"*Se a conta* estiver certa,"),(53.93,56.2,"*nenhum avião* do mundo fazia isso."),
(56.48,58.45,"Mas o comando tinha *outra pergunta:*"),(58.72,59.95,"e se fosse *só medo?*"),(60.22,62.2,"Mandaram *dois médicos* militares."),(62.35,64.05,"Eles examinaram *duas mulheres,*"),(64.1,64.85,"e escreveram:"),(65.04,67.3,"isso é o corpo *reagindo ao medo.*"),(67.6,68.7,"Quando a gente *se assusta,*"),(68.73,69.9,"solta *adrenalina.*"),(70.05,71.18,"O *coração* dispara,"),(71.2,72.05,"a *mão* treme,"),(72.06,73.1,"a *perna* trava."),(73.22,75.4,"E o medo passa de *boca em boca.*"),
(75.75,78.45,"Só que a médica da ilha tinha visto *queimaduras.*"),(78.63,79.68,"E *anos depois,*"),(79.74,81.45,"ela contaria uma *coisa grave.*"),(81.64,84.05,"Que os militares levaram *caixas de calmante,*"),(84.13,85.3,"pra ela *dar pro povo.*"),(85.53,87.15,"— Então *eu sou louca* também?"),(87.28,88.2,"— Porque *eu vi!*"),(88.45,89.88,"Ela diz que *se recusou.*"),(90.04,91.15,"E que foi *ameaçada.*"),(91.38,92.8,"Essa é a *versão dela.*"),
(93.21,94.8,"Aí, *primeiro de novembro,*"),(94.85,96.1,"eles fizeram *um teste.*"),(96.27,97.12,"Um *helicóptero,*"),(97.16,97.85,"*de noite,*"),(97.88,98.87,"*farol aceso,*"),(98.92,100.0,"em cima *da vila.*"),(100.18,101.35,"O povo ia *confundir?*"),(101.55,103.65,"— Isso aí é *helicóptero, moço!*"),(103.9,105.15,"Ninguém *se enganou.*"),(105.4,107.12,"Então o que era a *outra luz?*"),
(107.53,108.6,"E *veio a foto.*"),(108.72,110.8,"A *mais impressionante* de todas."),(110.97,112.8,"Até o chefe *olhar com calma:*"),(112.97,114.3,"era o *planeta Vênus.*"),(114.5,115.7,"E ele passou *a duvidar*"),(115.73,116.7,"até *das outras.*"),(117.07,118.38,"*Nem eles* se entendiam."),(118.5,120.7,"E ninguém queria *virar piada* no quartel."),(120.9,122.85,"Mesmo assim, o sargento *escreveu:*"),(123.05,123.9,"*vimos, sim,*"),(123.94,125.12,"*corpos luminosos.*"),(125.27,126.95,"Dirigidos com *inteligência.*"),(127.15,127.8,"*E no fim:*"),(127.95,130.4,"sentimos não ter chegado a uma *conclusão.*"),
(130.72,133.1,"Só que um *novo chefe* já estava na ilha."),(133.28,134.1,"*Um capitão,*"),(134.15,135.12,"homem de *selva.*"),(135.3,136.9,"Ele se dizia *cético.*"),(137.1,138.0,"— Luz no céu,"),(138.05,139.0,"— *todo mundo vê.*"),(139.1,140.5,"— Eu quero *é prova.*"),(140.86,143.45,"Até a noite em que uma *coisa enorme parou...*"),(143.5,145.4,"bem *em cima da cabeça* dele."),(145.65,147.55,"Mas isso é na *parte três.*"),(147.95,150.4,"Agora me diz: em quem *você acreditava?*"),(150.58,151.4,"*Na médica...*"),(151.54,152.9,"ou *nos militares?*")]
def r(x,y):
    global tail;assert re.search(x,tail,re.S),x;tail=re.sub(x,lambda m:y,tail,count=1,flags=re.S)
r(r'const NS=.*?;\n',f'const NS=S5.length,END={END},K5={json.dumps(K)};\n')
TR=json.load(open('tr.json')) if os.path.exists('tr.json') else [['cut']]*46
r(r'const TR=.*?;\n','const TR='+json.dumps(TR)+';\n')
r(r'const CAP=.*?\]\];\n','const CAP='+json.dumps(CAP,ensure_ascii=False)+';\n')
o=S+'hf/op2/';os.makedirs(o,exist_ok=True)
if not os.path.exists(o+'assets'):shutil.copytree(S+'hf/op1/assets',o+'assets',ignore=shutil.ignore_patterns('*.wav'))
for x in('hyperframes.json','meta.json','package.json'):shutil.copy(S+'hf/op1/'+x,o)
open(o+'film.js','w').write(head+helpers+O+open('c1.js').read()+open('c2.js').read()+tail)
h=open(S+'hf/op1/index.html').read();assert '178.4' in h;open(o+'index.html','w').write(h.replace('178.4',str(END)))
v=np.load('voz.npy');n=int(END*30)+1;e=np.array([np.sqrt(np.mean(v[j*1600:(j+1)*1600]**2)) if (j+1)*1600<=len(v) else 0 for j in range(n)])
open(o+'env.js','w').write('const ENV='+json.dumps([round(float(min(1,e[j]/max(.08,e[max(0,j-22):j+23].max()))),2) if e[j]>.01 else 0. for j in range(n)])+';')
