import json
M={m[0]:m for m in json.load(open('mapa.json'))}
Q={'c5':[(.04,'Esse é o *terceiro*'),(1.54,'e *último especial.*')],'c6':[(3.28,'E se o mais *assustador*'),(4.58,'do zoológico...'),(5.46,'estivesse *fora da jaula?*')],
'c8':[(8.12,'Vinte e um de *abril*'),(9.04,'de noventa e seis.'),(10.44,'*Nove da noite.*')],'c9':[(11.66,'No *restaurante* do zoológico,'),(13.26,'uma *festa.*')],'c10':[(14.34,'Uma mulher de *67 anos*'),(16.32,'saiu pra *varanda.*'),(17.36,'*Sozinha.*')],
'c11':[(18.82,'— Eu só saí pra *fumar*'),(20.06,'um *cigarro.*')],'c12':[(21.22,'Aí ela olhou'),(21.88,'pro *parapeito.*')],'c13':[(23.16,'A *quatro metros* dela...'),(24.42,'tinha uma *cabeça.*')],
'c14':[(26.44,'*Marrom.*'),(27.36,'*Brilhando,*'),(28.32,'como se fosse *oleosa.*'),(30.0,'No lugar da *boca...*'),(31.08,'só um *corte.*')],'c15':[(32.56,'Igual o *das meninas.*'),(34.1,'Só que esse... usava'),(35.44,'um *capacete dourado.*')],
'c16':[(36.94,'— Os *olhos...*'),(37.56,'pareciam *lanterna*'),(39.1,'de carro *freando.*')],'c17':[(40.52,'Ela *não gritou.*'),(41.7,'Não chamou *ninguém.*'),(42.96,'Nem se *mexeu.*')],'c18':[(44.2,'Nem *ela...*'),(44.9,'nem *ele.*'),(46.1,'*Cinco minutos* se olhando.')],
'c19':[(47.8,'E do outro lado *da parede...*'),(49.38,'a *festa* continuava.')],'c20':[(51.14,'Quase *dois meses* depois,'),(52.52,'ela ainda *não dormia* direito.')],'c21':[(54.96,'— Eu tô *apavorada*'),(56.02,'*até hoje.*')],
'c22':[(57.14,'Só que *não acaba aí.*'),(58.58,'*Dias depois,*'),(59.68,'o zoológico amanheceu *quieto.*')],'c23':[(61.6,'Dois *veados.*'),(62.96,'Uma *anta.*'),(63.88,'Uma *jaguatirica.*'),(65.06,'Uma *arara azul.*'),(66.26,'*Cinco* animais...'),(67.3,'*mortos.*')],
'c24':[(68.42,'Num dos *veados,*'),(69.78,'o exame *sugeriu* um veneno'),(71.16,'que *queima* por dentro.'),(72.42,'Nos outros...'),(73.46,'*nada.*')],'c25':[(74.36,'— Como ele *engoliu* isso?'),(75.74,'Os *outros* também'),(76.7,'teriam *engolido.*')],
'c26':[(77.94,'Foi *o bicho?*'),(78.68,'Ninguém *provou.*'),(79.82,'Nem que ele *matou...*'),(80.88,'nem que ele *existiu.*')],'c27':[(82.3,'Não tem *foto.*'),(83.32,'E o caso *das meninas*'),(84.44,'já tava em todo *jornal.*'),(85.92,'Mas ela *garantia:*'),(87.18,'ele tava *ali.*')],
'c28':[(88.66,'O *cigarro* ainda tá aceso.'),(90.38,'Ele tá a *quatro metros...*'),(91.72,'e a *festa,*'),(92.8,'atrás da *porta.*'),(94.6,'Qual é a *primeira palavra*'),(95.64,'que sai da *sua boca?*')]}
K=json.load(open('../sp2/k.json'))[0]
C=[[.03,1.0,'*Quatro* homens.'],[1.08,2.08,'Terno *preto.*'],[2.21,3.33,'— A gente *volta.*'],[3.5,5.0,'E *oito dias antes* dessa visita,'],[5.05,6.9,'outra mulher viu um *bicho...*'],[6.95,8.7,'dentro do *zoológico.*']]
for k,v in Q.items():
    _,a,b,o=M[k]
    for i,(r,s) in enumerate(v):C.append([round(a+r-o,2),round(a+v[i+1][0]-o-.04 if i+1<len(v) else b+.05,2),s])
C=[x for x in C if x[2] not in('Dois *veados.*','Uma *anta.*','Uma *jaguatirica.*','Uma *arara azul.*')]
json.dump(C,open('cap.json','w'),ensure_ascii=False);print(len(C))
