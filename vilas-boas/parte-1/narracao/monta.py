# O homem que foi levado, parte 1: narracao (palavra = tempo bruto + desvio)
import json,os
os.chdir('../op3');s=open('voz3.py').read();exec(s[:s.index('x=dec(')]+s[s.index('def pit'):s.index('v1=np.load')]);os.chdir('../vb1')
x=dec(['-i','n.mp3']);x2=dec(['-i','n2.mp3'])
def vale(t,w=.14):
    a=int((t-w)*sr);h=480;k=range(a,int((t+w)*sr),h);return min(k,key=lambda i:np.sum(x[i:i+2*h]**2))+h
def tr(y):
    k=np.where(np.abs(y)>.012)[0];a=max(0,k[0]-int(.04*sr));return y[a:k[-1]+int(.12*sr)],a
# cena, corte, pausa depois
B=[(1,0,.3),(2,2.85,.22),(3,4.78,.45),(4,8.5,.3),(5,11.68,.35),(6,13.4,0),(8,18.4,.35),(9,21.75,.4),(10,26.45,.65),(11,31,.45),(12,36.15,.4),(13,37.78,.5),(14,41.6,.75),(15,42.68,.35),(16,48.3,.4),(17,52.05,.8),(18,54.32,.5),(19,59.78,.6),(20,62.9,.4),(21,67.6,.45),(22,71.05,.35),(23,73.24,.3),(24,77.5,.4),(25,80.5,.9),(26,84.7,.9),(27,90.28,2.0)]
c=[0]+[vale(b[1]) for b in B[1:]]+[len(x)]
out=[];mp=[];n=0
def add(k,y,o=0):
    global n
    if k:mp.append([k,round(n/sr,3),round((n+len(y))/sr,3),round(o,3)])
    out.append(y);n+=len(y)
for i,(q,a,gp) in enumerate(B):
    y,o=tr(x[c[i]:c[i+1]])
    if q==26:y,o=tr(x2[int(4.06*sr):int(19.34*sr)]);o+=int(4.06*sr)+200*sr-c[i] # pergunta nova (n2.mp3)
    add(f'c{q}',fade(nivel(y,-16.9 if q in(2,12,22) else -17.3)),(c[i]+o)/sr)
    add('titulo' if q==6 else None,z(1.8 if q==6 else gp))
y=np.concatenate(out);np.save('voz.npy',y);json.dump(mp,open('mapa.json','w'))
wavfile.write('voz.wav',sr,(np.tanh(y)*32767).astype(np.int16))
print(round(n/sr,2),round(np.abs(y).max(),2));[print(*m,round(m[2]-m[1],2)) for m in mp]
print([round(float(np.sqrt(np.mean(x[k-480:k+480]**2))),4) for k in c[1:-1]])
