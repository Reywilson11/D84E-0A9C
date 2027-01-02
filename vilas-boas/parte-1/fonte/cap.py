import json
M={m[0]:m for m in json.load(open('mapa.json'))}
Q={'c1':[(0,'O motor *morreu.*'),(1.24,'O farol *apagou.*')],'c2':[(2.96,'— *Me solta!*'),(3.64,'*Me solta!*')],'c3':[(4.8,'E *quatro figuras*'),(5.9,'levaram ele...'),(6.66,'pra dentro *da luz.*')],
'c4':[(8.62,'Isso foi quase *40 anos*'),(10.3,'antes de *Varginha.*')],'c5':[(11.84,'Essa é a *parte um.*')],'c6':[(13.52,'Ele disse que aquilo'),(14.48,'veio buscar ele *três vezes.*'),(16.6,'Na *terceira...*'),(17.42,'*levou.*')],
'c8':[(18.54,'*Minas Gerais,*'),(19.5,'mil novecentos e *57.*')],'c9':[(21.92,'Antônio tinha *23 anos.*'),(23.66,'*Família grande,*'),(25.02,'todo mundo na *roça.*')],'c10':[(26.54,'De dia, o *trator*'),(27.68,'era dos *empregados.*'),(29.2,'De noite... era *dele.*')],
'c11':[(31.2,'*Cinco de outubro.*'),(32.48,'Ele e o *irmão* iam dormir...'),(34.18,'e uma *luz* entrou'),(35.18,'pela *janela.*')],'c12':[(36.3,'— Que *claridade* é essa?')],'c13':[(37.82,'Ela passou pro *telhado...*'),(39.04,'e entrou pelos *vãos*'),(40.52,'das *telhas.*')],'c14':[(41.7,'Depois *sumiu.*')],
'c15':[(42.8,'*Nove dias* depois,'),(44.04,'no trator, com *outro irmão.*'),(45.96,'Uma luz *vermelha,*'),(46.98,'na ponta do *campo.*')],'c16':[(48.32,'Ele *correu atrás.*'),(49.52,'E ela *fugia,*'),(50.58,'como se *brincasse* com ele.')],'c17':[(52.08,'Quando ele *desistiu...*'),(53.36,'ela *apagou.*')],
'c18':[(54.42,'Aí veio a *terceira noite.*'),(56.48,'*Uma da manhã.*'),(57.6,'E dessa vez, *sem testemunha.*')],'c19':[(59.84,'Uma *estrela vermelha,*'),(61.04,'que não parava de *crescer.*')],'c20':[(62.96,'Um objeto *oval* parou'),(64.3,'em cima do *trator.*'),(66.0,'*Cinquenta metros* de altura.')],
'c21':[(67.62,'*Três pés de metal*'),(68.74,'saíram de baixo.'),(70.1,'E ele *pousou.*')],'c22':[(71.26,'— Pega! *Pega,*'),(72.16,'pelo amor de *Deus!*')],'c23':[(73.3,'Ele *correu.*'),(74.16,'Uma figura *baixinha,*'),(75.36,'de *capacete,*'),(76.2,'agarrou o *braço* dele.')],
'c24':[(77.54,'Ele *derrubou* a primeira.'),(78.82,'Aí vieram mais *três.*')],'c25':[(80.56,'Ele *segurou* na escada'),(81.76,'o quanto *deu.*'),(82.98,'E a porta... *fechou.*')],'c26':[(204.18,'Agora responde *sem mentir.*'),(206.24,'Ele já tinha visto a luz *duas vezes...*'),(208.34,'e *voltou* pra roça,'),(209.94,'*sozinho.*'),(211.38,'Você *voltava?*'),(212.42,'Se voltava, comenta'),(213.62,'o *bracinho forte.*'),(214.84,'Se *nem pagando...*'),(216.18,'comenta a *carinha de medo.*'),(217.68,'Quero ver quem tem *coragem.*')],
'c27':[(90.32,'Na *parte dois,*'),(91.48,'a gente *entra com ele.*'),(92.88,'Segundo ele, foram mais'),(94.16,'de *quatro horas* lá dentro.')]}
C=[]
for k,v in Q.items():
    _,a,b,o=M[k]
    for i,(r,s) in enumerate(v):C.append([round(max(0,a+r-o),2),round(a+v[i+1][0]-o-.04 if i+1<len(v) else b+.05,2),s])
json.dump(C,open('cap.json','w'),ensure_ascii=False)
# cortes: um pouco antes de cada fala
K=[0]
for m in json.load(open('mapa.json'))[1:]:K.append(round(m[1]-(.12 if m[0]!='titulo' else .02),2))
E=round(json.load(open('mapa.json'))[-1][2]+2.0,1)
json.dump([K+[E],E],open('k.json','w'));print(len(C),K,[round(b-a,2) for a,b in zip(K,K[1:])])
