import json,re
M={m[0]:m for m in json.load(open('mapa.json'))}
K=[0,2.2,6.35,7.7,10.2,12.6,14.25,18.65,21.45,25.1,29.35,33.6,37.15,41.05,43.6,47.25,51.15,53.45,56.8,58.6,64.45,69.65,72.25,77.4,80.5,86.0,90.8,97.9,110.7];END=108.7
json.dump([K,END],open('k.json','w'))
TR=[['cut'],['punch',.3],['trav',.5,-1,'#0d1216'],['flip',.5,1],['rosto',.6,540,1215,5,540,960,1.5],['cubo',.5,1],['trav',.55,-1,'#101c28'],['rosto',.65,497,1275,7,540,960,1.5],['trav',.5,1,'#0d1216'],['cubo',.55,-1],['rosto',.65,540,1190,5,690,900,1.8],['iris',.55],['flip',.5,-1],['rosto',.6,540,560,5,540,960,1.4],['trav',.55,-1,'#0a0f14'],['rosto',.65,868,930,6,540,900,1.7],['cubo',.5,1],['trav',.5,1,'#1d2831'],['foto',.55],['rosto',.65,540,1000,5,540,960,1.5],['trav',.55,-1,'#1a1426'],['rosto',.6,540,1270,6,590,1120,1.9],['cubo',.5,1],['rosto',.65,330,700,5,540,900,1.4],['flip',.55,1],['trav',.6,-1,'#060b0f'],['rosto',.7,410,1290,6,540,960,1.5]]
assert len(TR)==27;json.dump(TR,open('tr.json','w'))
MOV=[[11.1,12.3,540,1250,1.1,1.1],[15.4,17.2,545,1200,1.12,1.14],[26.8,28.9,860,1200,1.13,1.15],[31.5,33.1,540,1230,1.12,1.14],[34.5,36.8,690,900,1.12,1.16],[45.0,46.9,540,1290,1.1,1.1],[54.2,56.3,560,1180,1.14,1.16],[59.3,60.9,540,1120,1.14,1.16],[67.2,69.2,760,1330,1.16,1.14],[74.4,76.5,590,1180,1.12,1.1],[78.6,80.1,780,1200,1.1,1.12],[93.2,95.4,800,1180,1.12,1.12]]
open('mov.json','w').write(json.dumps(MOV))
# legendas: cena, tempo bruto ini, fim, texto
W=[(4,.1,2.24,'Esse é o *segundo especial.*'),(5,2.46,4.7,'Quanto vale o *silêncio* de uma família?'),
(7,5,6.75,'Três meses depois do *muro,*'),(7,6.8,9.15,'a cidade só falava *das meninas.*'),(8,9.42,10.8,'Vinte e nove de *abril.*'),(8,10.94,11.75,'*Dez da noite.*'),
(9,12.08,13.0,'*Quatro* homens.'),(9,13.26,14.1,'Terno *preto.*'),(9,14.26,15.35,'Sapato *preto.*'),
(10,15.64,17.55,'Segundo a família, eles *foram entrando...*'),(10,17.62,19.5,'e *não disseram* quem eram.'),(11,19.72,21.4,'Queriam conversa *particular.*'),(11,21.62,23.2,'Só a mãe e as *duas filhas.*'),
(12,23.62,24.64,'— A gente pode *realizar*'),(12,24.66,26.75,'*todos os sonhos* dessas meninas.'),(13,26.76,29.03,'E a mãe *nunca mais* ia precisar'),(13,29.06,30.35,'limpar a *casa dos outros.*'),
(14,30.7,31.5,'Em troca...'),(14,31.56,32.65,'*só uma coisa.*'),(15,32.86,33.9,'— Elas vão *na imprensa...*'),(15,33.92,35.8,'— e dizem que *não viram nada.*'),
(16,36.32,37.3,'*Muito dinheiro.*'),(16,37.4,38.22,'Por uma *mentira...*'),(16,38.26,39.65,'ou por um *segredo?*'),(17,39.84,41.65,'Ela ficou com medo de dizer *não.*'),
(18,41.8,43.6,'— Eu... *preciso pensar.*'),(18,44.02,44.75,'— *Até amanhã.*'),(19,44.86,45.9,'— A gente *volta.*'),
(20,46.1,47.95,'Só que a mãe *não ficou calada.*'),(20,48.2,49.1,'Cinco dias depois,'),(20,49.14,51.45,'*contou tudo* na frente da *imprensa.*'),
(21,51.62,53.75,'Aí veio até professor de *Harvard.*'),(21,53.86,56.4,'Pra ele, o *trauma* das meninas era *real.*'),(22,56.58,58.9,'Mas o telefone *não parava* de tocar.'),
(23,59.08,60.15,'Lembra da *promessa?*'),(23,60.32,62.5,'A mãe contou que, de *tanta ligação...*'),(23,62.64,63.8,'*perdeu o emprego.*'),(24,63.96,65.05,'E as filhas dizem'),(24,65.08,66.75,'que ela chegou a ser *seguida.*'),
(25,66.84,67.5,'Quem eram?'),(25,67.54,68.7,'*Ninguém sabe.*'),(25,68.74,70.6,'Prova da visita, *nenhuma.*'),(25,70.72,72.05,'Só a *palavra delas.*'),(26,72.12,73.28,'Mas tem um *detalhe:*'),(26,73.34,76.5,'em trinta anos... elas *nunca desmentiram.*'),
(27,76.72,78.88,'E *oito dias antes* dessa visita,'),(27,78.9,80.42,'outra mulher viu um *bicho...*'),(27,80.46,81.98,'dentro do *zoológico.*'),(27,82.1,82.9,'*Próximo especial.*'),
(28,83.4,85.4,'Agora a *campainha* é a *sua.*'),(28,85.58,87.1,'No papel, tá escrito:'),(28,87.2,88.4,'*eu não vi nada.*'),(28,88.48,90.85,'O valor... quem escreve é *você.*')]
C=[[.03,1.05,'— *Acorda, homem!*'],[1.1,2.15,'*Vem ver* isso aqui!'],[2.3,4.3,'Depois, *quatro homens de terno*'],[4.38,6.25,'teriam batido *na porta delas.*']]
f=lambda c,t:round(M[f'c{c}'][1]+t-M[f'c{c}'][3],2)
for c,a,b,x in W:C.append([f(c,a),round(f(c,b)+.1,2),x])
C.append([106.02,107.0,'*Quanto?*'])
for i in range(len(C)-1):C[i][1]=min(C[i][1],C[i+1][0]-.01);assert C[i][1]>C[i][0]+.3,C[i]
json.dump(C,open('cap.json','w'),ensure_ascii=False)
b=open('e7b.js').read()
def r(x,y):
    global b;assert b.count(x)==1,(b.count(x),x);b=b.replace(x,y)
if 'S6[13](u+.05,40.55+u)' in b:
    r('S6[13](u+.05,40.55+u)','S6[13](u+.08,40.58+u)');r('S6[26](u+.9,90.5+u)','S6[26](u+.05,89.65+u)')
    r('const v=Math.max(0,3.5-u*2.6);S6[26](v+.9,90.5+v)','const v=Math.max(0,4.1-u*3);S6[26](v+.05,89.65+v)')
    r("BB(u,.5),.015);vig(.5)},\n// 9","BB(u,.62),.015);vig(.5)},\n// 9")
    r("const ab=eo(QQ(u,0,.22)),k=eio(QQ(u,.3,.85));cam(540,lerp(1480,960,k),lerp(2.0,1.04,k)","const ab=eo(QQ(u,.02,.2)),k=eio(QQ(u,.27,.42)),k2=eio(QQ(u,.56,.72));cam(540,lerp(lerp(960,1130,k),1500,k2)+u*4,lerp(1.04,1.75,k)+k2*.3+u*.015")
    r("BB(u,.38),-.03)","BB(u,.46),-.03)");r("BB(u,.68),.03)","BB(u,.78),.03)")
    r("etq('4 DE MAIO',540,360,110,C.ocre,C.ink,BB(u,.3)","etq('4 DE MAIO',540,360,110,C.ocre,C.ink,BB(u,.4)")
    r("if(u/DU()>.25)etq('PROFESSOR DE HARVARD',540,490,68,C.ink,C.cream,BB(u,.25)","if(u/DU()>.3)etq('PROFESSOR DE HARVARD',540,490,68,C.ink,C.cream,BB(u,.3)")
    r("QQ(u,.78,.83)","QQ(u,.85,.89)");r("QQ(u,.3,.34)","QQ(u,.17,.2)");r("QQ(u,.45,.49)","QQ(u,.32,.35)");r("QQ(u,.6,.64)","QQ(u,.57,.6)")
    r("const k=eio(QQ(u,.4,.62));cam(lerp(480","const k=eio(QQ(u,.25,.43));cam(lerp(480");r("BB(u,.64),-.02);etq('A MESMA","BB(u,.42),-.02);etq('A MESMA");r("BB(u,.76),.012)}vig(.35)","BB(u,.72),.012)}vig(.35)")
    r("ey=QQ(u,.38,.44)","ey=QQ(u,.49,.55)")
    open('e7b.js','w').write(b)
