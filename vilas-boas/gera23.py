import re
f=lambda s:f"{int(s//60)}:{int(s%60):02d}"
def faz(n,nome,C,textos,vozes,musica,visual,pessoas,fontes,cores):
    t=0;W=0;rows=[]
    for i,(c,v,k,p,s,d) in enumerate(C,1):
        q=0 if v[0]=='(' else len(re.sub(r'^(Antônio|Médico): ','',v).split()); W+=q
        d=d or max(1.6,q/2.45+.55)
        rows.append(f"| {i} | {f(t)}–{f(t+d)} | {c} | {v} | {k}. **Passagem:** {p} | {s} |"); t+=d
    print(n,len(C),W,f(t))
    tab=lambda h,L:f"| {h[0]} | {h[1]} |\n|---|---|\n"+'\n'.join(f"| {a} | {b} |" for a,b in L)
    open(f'parte-{n}/prompt-vilas-boas-parte-{n}.md','w').write(f'''# PROMPT: O homem que foi levado, Parte {n} ({nome})

Vídeo vertical 9:16 (1080x1920, 30 fps, perto de 2min) em animação 2D vetorial, no HyperFrames, com as {len(C)} cenas abaixo **na ordem e sem pular nenhuma**. O áudio manda: cada corte cai junto com a fala.

## Guia rápido para o editor
- **Formato:** 1080x1920, 30 fps, MP4 H.264, som AAC, até uns 22 MB. Vídeo inteiro, sem dividir.
- **Tempo:** a coluna Tempo é estimada (total perto de {f(t)}). Os tempos reais entram depois da narração.
- **Ordem de montagem:** 1) narração; 2) cenas em cima da fala; 3) letreiros; 4) legendas; 5) efeitos; 6) música por último.
- **Volume:** voz uns 9 dB acima da música; final perto de -14,5 LUFS.
- **Áreas seguras:** legenda perto de y 1545. Nada importante nos 250 px de cima, nos 320 px de baixo nem nos 130 px da direita.

### Ideia visual
{visual}

### Cores
{tab(("Ambiente","Cores"),cores)}

### Textos na tela
{tab(("Cena","Texto"),textos)}

### Vozes
{tab(("Quem","Jeito de falar"),vozes)}

### Música por trecho
{tab(("Cenas","Clima"),musica)}

## Regras gerais
- **Estilo:** o mesmo da série. Nenhuma cena parada; emoção clara no rosto e no corpo.
- **Transições:** com cara de 3D, variadas, nunca a mesma três vezes seguidas, sem piscadas rápidas.
- **Legendas:** brancas com contorno, palavra-chave em amarelo.
- **Fatos:** é o relato dele. O vídeo não diz que aconteceu nem que foi invenção.

## Personagens
Antônio, os seres e a nave são iguais aos da parte 1.
{pessoas}

## Cenas
| # | Tempo | Cenário e ação | Fala | Câmera e transição | Som e emoção |
|---|---|---|---|---|---|
'''+'\n'.join(rows)+f'''

## Fontes e dúvidas
{fontes}
''')
faz(2,"Quatro horas lá dentro",[
("RESUMO (áudio original da parte 1). A figura de capacete agarra o braço de Antônio","Uma figura baixinha, de capacete, agarrou o braço dele.","Batida de câmera","soco de câmera","Botas, puxão. Susto",None),
("RESUMO (áudio original). Os dedos soltam do corrimão; a porta some no metal","E a porta... fechou.","Recua até a nave inteira","corte seco","Pancada pesada. Desamparo",None),
("A imagem trava e rebobina. NÃO VIU A PARTE 1? TÁ NO PERFIL","(sem fala)","Faixas de fita","varrida lateral","Fita voltando",1.3),
("PARTE 2 acende num painel redondo de metal, dentro da nave","Essa é a parte dois.","O painel gira e encaixa","vira como carta","Trava de metal",None),
("Uma mão trêmula chega perto de uma caixa de vidro que brilha. Uma sombra de capacete cobre a mão","Ele tentou trazer uma prova lá de dentro. E quase conseguiu.","Anda junto com a mão, bem devagar","mergulho 3D no vidro","Coração e tique-taque. Suspense",None),
("Título: QUATRO HORAS LÁ DENTRO. As letras são a porta, que abre no meio","(sem fala)","Atravessa a porta aberta","portas de metal","Impacto e sopro de ar",1.8),
("1H15. Salinha quadrada, branca, clara demais. Antônio cobre os olhos com o braço","Uma e quinze da manhã. Uma salinha... clara demais.","Gira em volta dele","cubo","Zumbido fino. Desorientação",None),
("Parede abre e mostra a sala grande: oval, prateada, coluna de metal no centro, bancos giratórios, teto de luzinhas","Depois, uma sala oval. Parede de prata, e uma coluna no meio.","Anda de lado em volta da coluna, com a sala em camadas","varrida lateral em camadas","Eco. Assombro",None),
("Cinco figuras viram ao mesmo tempo. No peito de cada uma, um disco vermelho acende","Lá dentro, eram cinco. Macacão cinza, e um disco vermelho no peito.","Passa de um por um","mergulho 3D nos óculos","Cinco notas graves. Ameaça",None),
("Dois deles conversam; o som vira ondas tortas no ar. Antônio olha de um para o outro, sem entender","Eles falavam grunhindo. Parecia cachorro uivando.","Vai e volta entre os dois","corte seco","Grunhidos baixos, distorcidos. Estranheza",None),
("Antônio acuado na parede, mãos abertas na frente do corpo","Antônio: O que vocês querem comigo?","Aproxima do rosto","soco de câmera","Eco e silêncio. Pânico",None),
("Ninguém responde. A camisa xadrez cai no chão; na parede, só sombras. Uma esponja pinga um líquido transparente","Tiraram a roupa dele à força. E passaram um líquido grosso, com uma esponja.","A câmera fica na camisa caída e sobe pelas sombras","sombra cobre a tela","Tecido, gota. Humilhação",None),
("Close do queixo de Antônio, um tubo fino de cada lado. Um cálice enche em sombra escura, sem mostrar sangue","Dois tubos no queixo. Um de cada lado. Ele contou que tiraram sangue.","Segue o tubo até o cálice","segue o tubo","Sucção, coração. Agonia",None),
("Ele sozinho num sofá macio, abraçado aos joelhos, a sala enorme. Um relógio imaginário de luz corre no teto","Aí largaram ele sozinho. Mais de meia hora.","Afasta até ele ficar pequeno","giro em volta","Quase nada. Solidão",None),
("Furinhos na parede soltam fumaça cinza. Ele tosse, tapa o nariz e corre para o canto","E a parede começou a soltar uma fumaça. Ele passou mal.","Desce junto com a fumaça","fumaça cobre a tela","Chiado, tosse. Sufoco",None),
("A fumaça abre. Na porta, contraluz forte, uma silhueta pequena de mulher, feita só de luz e sombra","Foi quando a porta abriu... e entrou uma mulher.","Anda devagar até a porta","círculo que abre","Nota aguda e limpa. Surpresa",None),
("Só o rosto dela, calmo: cabelo quase branco, olhos azuis bem compridos. Antônio, de boca aberta, refletido neles","Cabelo quase branco. Olhos azuis, compridos. E não disse uma palavra.","Mergulha nos olhos dela","mergulho 3D no olhar","Voz distante, sem palavra. Fascínio e medo",None),
("Por fora: a porta fecha e a câmera fica no corredor vazio, com a luz por baixo da porta apagando","Ele contou que os dois ficaram juntos. Como se fosse... uma experiência.","A câmera recua pelo corredor; não mostra a sala","corte seco","Porta, silêncio longo. Desconforto",None),
("A porta abre. A mão dela, em contraluz, aponta três vezes: para a própria barriga, para ele, para cima. Três marcas de luz ficam no ar","Na saída, ela apontou pra barriga. Depois pra ele. Depois... pro céu.","Uma batida por gesto; na última, sobe","sobe para o céu","Três notas de caixinha de música. Arrepio",None),
("Céu de estrelas. Uma delas pulsa devagar, como um coração","Teve quem entendesse assim: um filho dele, nascendo longe daqui.","Viaja entre as estrelas","céu girando","Coração pequeno. Vazio",None),
("De roupa de volta, ele vê sobre a mesa uma caixa quadrada com tampa de vidro e um ponteiro parado. Três figuras de costas","Devolveram a roupa. E numa mesa, ele viu uma caixa. Parecia um relógio.","Anda de lado por trás das figuras até a caixa","varrida lateral em camadas","Tique-taque. Tentação",None),
("Rosto dele, suado, olhando a caixa e depois a porta","Antônio: Se eu levar isso... vão acreditar em mim.","Aproxima do rosto","mergulho 3D no rosto","Sussurro. Esperança",None),
("A mão agarra a caixa. Outra mão, de luva, arranca. Ele é empurrado contra a parede","Ele pegou. E arrancaram da mão dele.","Duas batidas rápidas","soco de câmera","Alarme curto, pancada. Derrota",None),
("Lado de fora: a nave recolhe os pés, sobe, acende inteira e dispara. A plantação deita com o vento","Botaram ele pra fora. A nave subiu, acendeu inteira... e sumiu pro sul.","De baixo para cima, acompanhando a subida","rastro de luz","Ronco, estouro. Alívio e espanto",None),
("5H30. Céu clareando. Ele gira a partida; nada. Abre a tampa da bateria e para","Cinco e meia da manhã. O trator não pegava.","Anda de lado com ele até o motor","corte seco","Partida falhando, galo ao longe. Cansaço",None),
("Close do cabo da bateria solto, com o parafuso em pé ao lado. Os olhos dele se arregalam","O cabo da bateria... tava desparafusado.","Mergulha no parafuso e volta para o rosto","mergulho 3D","Um tinido de metal. Arrepio",None),
("A caixa de vidro vazia, aberta para quem assiste. Uma mão entra por baixo da tela. Letreiro: O QUE VOCÊ TRAZIA?","Se você pudesse trazer uma coisa só lá de dentro... trazia o quê?","A mão é a de quem assiste; objetos de luz passam dentro da caixa","a tampa fecha","Tique-taque. Convite",None),
("O braço dele coçando. Na pele, um ponto claro aparece, depois outro. PARTE 3","Ele voltou sem nada na mão. Mas na pele... Isso fica pra parte três.","Chega perto do braço","tudo apaga","Nota grave, corte",None),
],[("3","NÃO VIU A PARTE 1? TÁ NO PERFIL"),("4","PARTE 2"),("5","SEGUNDO ELE"),("6","O HOMEM QUE FOI LEVADO / QUATRO HORAS LÁ DENTRO"),("7","1H15"),("11, 22","DRAMATIZAÇÃO (pequeno)"),("14","MAIS DE 30 MINUTOS"),("21","PARECIA UM RELÓGIO"),("25","5H30"),("27","O QUE VOCÊ TRAZIA?"),("28","PARTE 3")],
[("Narrador","o mesmo da série. Seco e respeitoso nas cenas 12, 13 e 18; sem malícia"),("Antônio","cena 11 apavorado; cena 22 sussurrando, com esperança")],
[("1 a 6","susto, fita e suspense"),("7 a 11","eco e zumbido, sem melodia"),("12 a 15","coração lento, agonia"),("16 a 20","uma nota limpa e fria, caixinha de música"),("21 a 23","tique-taque que acelera"),("24 a 26","alívio que vira arrepio"),("27 e 28","tique-taque e corte")],
"Lá dentro, **nada tem canto nem emenda**: tudo é redondo, liso e claro demais. O único objeto com forma de coisa da Terra é a caixa que parece um relógio. Por isso o olho vai direto nela.",
"- **A mulher:** baixa, cabelo quase branco, olhos azuis compridos. Só rosto, mão ou silhueta em contraluz. Nunca o corpo.\n- **Cenas 12 e 18:** nada de nudez e nada íntimo na tela. Só camisa no chão, sombras, porta fechada e corredor.\n- **Cena 13:** nenhum sangue aparece.",
"""- **O que aconteceu lá dentro:** artigo da Revista UFO que ouviu o relato dele, comparado com a Wikipédia em português (Caso Vilas-Boas).
- **Horários:** 1h15 a 5h30 são a estimativa dele.
- **O líquido:** uma fonte diz grosso e sem cheiro; outra, oleoso. O vídeo fala só "grosso".
- **A mulher:** a maioria diz cabelo quase branco e olhos azuis; há versão com cabelo escuro.
- **O gesto:** a ideia de um filho nascendo longe é interpretação, não fala dela.
- **O cabo da bateria:** está em um dos artigos da Revista UFO.""",
[("Salas da nave","branco #eef3f4, prata #a9b4b8, sombra azul #33454d"),("Os seres","cinza #7d8589, preto #15191b, disco vermelho #d9261c"),("A mulher","contraluz #fff6dd"),("Roça às 5h30","rosa #e79a86, azul #4a6078"),("Letreiros","creme #f3ead0, palavra-chave #ffc83d")])
faz(3,"O médico e a dúvida",[
("RESUMO (áudio original da parte 2). A luva arranca a caixa da mão dele","Ele pegou. E arrancaram da mão dele.","Duas batidas","soco de câmera","Alarme curto. Derrota",None),
("RESUMO (áudio original). O cabo solto e o parafuso em pé","O cabo da bateria... tava desparafusado.","Mergulha no parafuso","corte seco","Tinido. Arrepio",None),
("A imagem trava e rebobina. NÃO VIU A PARTE 2? TÁ NO PERFIL","(sem fala)","Faixas de fita","varrida lateral","Fita voltando",1.3),
("PARTE 3 batido num carimbo de pasta médica; embaixo, FINAL","Essa é a terceira e última parte.","O carimbo cai na direção da tela","vira como carta","Carimbo",None),
("Uma lupa corre sobre a pele e para no queixo de Antônio. A lente mostra duas manchas e embaça","Um médico achou duas marcas no corpo dele. Bem onde ele tinha contado.","Segue a lupa","mergulho 3D na lupa","Nota grave. Suspense",None),
("Título: O MÉDICO E A DÚVIDA. A palavra DÚVIDA aparece como radiografia","(sem fala)","Afasta da mesa de luz","círculo que abre","Impacto e zumbido de lâmpada",1.8),
("Cozinha ao amanhecer, café no fogão. Antônio, sujo de terra, entra. A mãe vira devagar","Naquela manhã, ele só contou pra uma pessoa. A mãe.","Anda de lado pela cozinha em camadas","varrida lateral em camadas","Café fervendo, galo. Ternura e peso",None),
("Os dois na mesa; ele não consegue olhar para ela","Antônio: Mãe... a senhora acredita em mim?","Aproxima dos dois","mergulho 3D no rosto","Voz falhando. Vergonha",None),
("A mão dela cobre a dele, em silêncio. Lá fora o sol sobe e ele fecha os olhos com dor","Aí o corpo começou. Enjoo. Dor de cabeça. O olho ardendo na luz.","Uma batida por sintoma; a luz estoura um pouco mais a cada uma","corte seco","Zumbido no ouvido. Mal-estar",None),
("O quarto gira: olhos abertos na cama com a lua, depois ele dormindo em cima do trator, na mesa, na rede","Duas noites sem dormir. Depois, um mês caindo de sono.","O quarto roda como cubo, um dia em cada lado","cubo","Relógio lento. Esgotamento",None),
("Braços com pontinhos claros; ele puxa a manga para esconder dos irmãos","E umas feridas pequenas, nos braços e nas pernas.","Plano fechado na manga","corte seco","Tecido, silêncio. Medo",None),
("Mapa: um trem de linha vermelha sai de Minas e chega ao RIO DE JANEIRO. Ao lado dele, um homem de chapéu com bloco de notas","A história chegou num jornalista. E ele levou Antônio pro Rio, atrás de um médico.","Voa junto com a linha","mergulho no mapa","Trem, máquina de escrever. Esperança",None),
("22 DE FEVEREIRO DE 1958. Consultório; o médico inclina a luminária para o queixo de Antônio","Fevereiro de cinquenta e oito. Quatro meses depois.","Gira em volta da cadeira","giro em volta","Luminária, relógio. Tensão",None),
("Duas manchas, uma de cada lado do queixo. Os dois tubos da parte 2 aparecem em linhas de luz e encaixam nelas","Ainda tinha duas manchas no queixo. Uma de cada lado. Igual os tubos.","Mergulha e as linhas encaixam","mergulho 3D","Dois cliques. Arrepio",None),
("O médico tira os óculos, sério, e olha a radiografia","Médico: Isso me lembra efeito de radiação.","Aproxima do médico","soco de câmera","Estalos baixos. Preocupação",None),
("Um contador de radiação vazio, com poeira; o ponteiro não sai do zero","Só que, na época, ninguém mediu radiação nenhuma.","Chega no ponteiro parado","corte seco","Um estalo e nada. Frustração",None),
("Tudo muda de lado: a mesa vira e, embaixo dela, outra pasta: DÚVIDA. Bancas, uma revista girando","E tem o outro lado. Um mês depois daquela noite, uma revista famosa contou um rapto por ET.","A cena vira de cabeça para baixo, como página","vira como carta","Página, nota torta. Desconfiança",None),
("O desenho da nave feito à mão e o satélite Sputnik, lado a lado; as três pernas se sobrepõem","Teve quem achasse o desenho da nave a cara do Sputnik, satélite daquele mesmo mês.","Os dois desenhos deslizam um sobre o outro","deslize em camadas","Bipe de satélite. Dúvida",None),
("Sala escura, um homem de costas; no projetor, um helicóptero disfarçado e figuras tirando o capacete","Décadas depois, um homem que dizia ser da CIA falou que foi teste. Com droga e helicóptero.","Segue o feixe do projetor","mergulho no feixe","Projetor, hélice longe. Conspiração",None),
("O projetor queima e fica só o branco. Carimbo: SEM PROVA","Também não mostrou prova.","Afasta da tela branca","corte seco","Filme solto batendo. Vazio",None),
("A roça de 1957 vista do alto; a água chega devagar e cobre a terra toda. 1978","E a fazenda? Foi inundada em setenta e oito. Se tinha marca no chão... sumiu.","Desce até a superfície e afunda","água cobre a tela","Água subindo. Perda",None),
("Da água sai um espelho: Antônio mais velho, de terno, arrumando a gravata. Atrás, a família","Antônio casou, teve quatro filhos... e virou advogado.","Anda de lado pela sala, com retratos em camadas","varrida lateral em camadas","Piano simples. Respeito",None),
("Retratos dele em idades diferentes; em todos, a mesma mão aponta para o céu. 1991 em letra pequena","Dizem que nunca mudou a história. Até morrer, em noventa e um.","Passa pelos retratos","mergulho 3D no retrato","Piano. Saudade",None),
("Silhueta dele, de terno, sozinho num tribunal vazio, diante de uma mesa de provas sem nada em cima","Um homem que vivia de provas... e nunca teve a dele.","Afasta do alto, bem devagar","giro em volta","Uma nota só. Tristeza",None),
("A câmera vira para a cadeira do juiz: está vazia e de frente para quem assiste. O martelo espera. Letreiro: SENTENÇA EM 3 PALAVRAS","A cadeira do juiz tá vazia. Senta. Dá a sua sentença, em três palavras.","Senta na cadeira, pelos olhos de quem assiste","o martelo bate e apaga","Martelo, sala quieta. Convite",None),
("Uma banca de jornal do Rio, 21 DE FEVEREIRO DE 1958. Um jornal abre e a foto, borrada, começa a ficar nítida: mar, montanha e uma coisa no céu","E um dia antes daquele exame, saiu no jornal uma foto... tirada de um navio da Marinha.","Mergulha na foto; antes de ficar nítida, apaga","tudo apaga","Flash antigo, mar. Gancho",None),
],[("3","NÃO VIU A PARTE 2? TÁ NO PERFIL"),("4","PARTE 3 / FINAL"),("6","O HOMEM QUE FOI LEVADO / O MÉDICO E A DÚVIDA"),("8, 15","DRAMATIZAÇÃO (pequeno)"),("12","RIO DE JANEIRO"),("13","22 DE FEVEREIRO DE 1958"),("16","SEM MEDIÇÃO"),("17","NOVEMBRO DE 1957"),("18","O DESENHO DELE / SPUTNIK"),("19","1978"),("20","SEM PROVA"),("21","1978"),("23","1991"),("25","SENTENÇA EM 3 PALAVRAS"),("26","21 DE FEVEREIRO DE 1958")],
[("Narrador","o mesmo da série. Carinhoso com a mãe, neutro nos dois lados, baixo no tribunal"),("Antônio","cena 8 com a voz falhando"),("Médico","calmo, intrigado, sem certeza")],
[("1 a 6","susto, fita e suspense"),("7 a 11","violão baixo e zumbido no ouvido"),("12 a 15","investigação, relógio"),("16 a 20","nota torta, projetor, conspiração"),("21 a 24","piano simples, respeito"),("25","sala quieta e martelo"),("26","flash antigo e mar")],
"O vídeo é um **julgamento**: primeiro a mesa do que ajuda Antônio, depois ela vira e mostra a mesa do que atrapalha. No fim, as duas estão sobre a mesa e a cadeira do juiz está vazia.",
"- **A mãe:** uns 60 anos, cabelo grisalho preso, avental claro. Não fala.\n- **O médico:** uns 35 anos, jaleco, óculos de aro escuro, gravata.\n- **O jornalista:** chapéu, paletó claro, bloco de notas. Não fala.\n- **O homem da CIA:** só silhueta de costas.\n- **Antônio mais velho:** terno cinza, cabelo grisalho, mesmo bigode.",
"""- **Sintomas, a mãe e as manchas no queixo em 22/2/1958:** artigo da Revista UFO.
- **Jornalista e médico:** João Martins e Olavo Fontes. No vídeo, sem nome. A fala do médico resume a conclusão dada a ele por várias fontes: efeito de radiação. Faltaram medição e exame de sangue na época.
- **A revista:** argumento do cético Peter Rogerson (O Cruzeiro, novembro de 1957), citado na Wikipédia em inglês.
- **O Sputnik:** argumento de Kentaro Mori. O satélite subiu em 4 de outubro de 1957, um dia antes da primeira luz.
- **A CIA:** versão atribuída a Bosco Nedelcovic, contada em 1978 (Wikipédia em português). Não tem prova.
- **A fazenda inundada em 1978:** artigo da Revista UFO.
- **Vida depois:** advogado, casado, quatro filhos, morte em 17 de janeiro de 1991 (há fontes que dizem 1992).
- **A foto da Trindade:** saiu no Correio da Manhã em 21 de fevereiro de 1958.""",
[("Cozinha","amarelo #f0c47a, marrom #6b4330"),("Consultório","verde claro #cfdccf, branco #f4f3ec"),("Lado da dúvida","cinza azulado #5b6b78, papel #d9cfb8"),("Tribunal","madeira escura #3b241a, luz #ffe0a0"),("Letreiros","creme #f3ead0, palavra-chave #ffc83d, carimbo #d9261c")])
