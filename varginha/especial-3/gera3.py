import re
# (cenario, fala, camera+passagem, som, duracao fixa ou None)
C=[
("RESUMO (áudio original do especial 2). Os quatro na porta, a luz corta a noite","Quatro homens. Terno preto.","Batida de câmera por frase. **Passagem:** soco de câmera","Batidas graves. Medo",2.1),
("RESUMO (áudio original). O mais velho para no batente e vira a cabeça","Homem de terno: A gente volta.","Aproxima de baixo. **Passagem:** mergulho na sombra do chapéu","Silêncio, porta. Arrepio",1.3),
("RESUMO (áudio original). O portão do zoológico abre; dois olhos vermelhos acendem no mato","E oito dias antes dessa visita, outra mulher viu um bicho... dentro do zoológico.","Atravessa as grades. **Passagem:** mergulho nos olhos","Animais inquietos. Gancho",5.1),
("A imagem trava e rebobina. NÃO VIU O ESPECIAL 2? TÁ NO PERFIL","(sem fala)","Faixas de fita. **Passagem:** varrida lateral","Fita voltando",1.3),
("ESPECIAL 3 numa plaquinha de jaula, pendurada por correntes; embaixo, O ÚLTIMO","Esse é o terceiro e último especial.","A placa balança e vira de frente. **Passagem:** vira como carta","Corrente, ferro. Começo",None),
("Dentro de uma jaula, olhando para fora: a porta está aberta e a palha, vazia. Do lado de fora, no escuro, alguma coisa respira","E se o mais assustador do zoológico... estivesse fora da jaula?","Anda de lado entre as barras; para na porta aberta em \"fora da jaula\". **Passagem:** atravessa a porta aberta","Respiração, ferro rangendo. Curiosidade",None),
("Título: O BICHO DO ZOOLÓGICO. As letras surgem atrás das barras e duas luzes vermelhas acendem nos dois Os de ZOO","(sem fala)","Afasta devagar. **Passagem:** círculo que abre","Impacto, rugido longe",1.7),
("21 DE ABRIL DE 1996, 21H. A lua sobre o bosque; um relógio de rua bate nove horas; as araras se encolhem no poleiro","Vinte e um de abril de noventa e seis. Nove da noite.","Desce do céu por entre as árvores. **Passagem:** varrida lateral","Grilos, sino. Calmaria",None),
("O restaurante aceso no meio do bosque, como uma caixinha de luz; na janela, silhuetas dançando e balões","No restaurante do zoológico, uma festa.","Anda de lado com árvores em camadas. **Passagem:** mergulho na janela acesa","Música de festa abafada. Alegria",None),
("A festa por dentro: risadas, bolo, bandeirinhas. Uma senhora se levanta da mesa e abre a porta da varanda","Uma mulher de sessenta e sete anos saiu pra varanda. Sozinha.","Anda de lado com ela; a luz da festa fica para trás. **Passagem:** cubo","Porta abre, a festa fica longe. Sossego",None),
("Ela encosta na varanda, acende o cigarro e solta a fumaça olhando a lua. Rosto tranquilo","Mulher: Eu só saí pra fumar um cigarro.","Plano médio; a brasa acende o rosto. **Passagem:** segue a fumaça","Fósforo, grilos. Calma",None),
("A fumaça passa pelo parapeito. Os grilos param. Ela vira a cabeça devagar; o rosto perde o sorriso","Aí ela olhou pro parapeito.","Mergulha no rosto dela. **Passagem:** giro para o que ela vê","Os grilos param de uma vez. Alerta",None),
("No fim da varanda, uma cabeça parada acima do parapeito. Uma linha no piso marca 4 METROS","A quatro metros dela... tinha uma cabeça.","Câmera corre pelo piso até o parapeito. **Passagem:** soco de câmera","Uma nota grave. Susto",None),
("Close em partes, como lanterna passando: a pele, o brilho, a boca em risco. Os olhos ainda ficam na sombra","Marrom. Brilhando, como se fosse oleosa. No lugar da boca... só um corte.","Três paradas de câmera, uma por frase. **Passagem:** varrida lateral","Cordas baixinhas. Nojo e medo",None),
("Duas figuras lado a lado: o desenho das meninas, com as três saliências; e o que ela viu, com a cabeça coberta por um CAPACETE DOURADO que brilha","Igual o das meninas. Só que esse... usava um capacete dourado.","As duas folhas giram e uma fica. **Passagem:** mergulho no brilho do capacete","Metal fino. Surpresa",None),
("Os olhos acendem. O vermelho ilumina a varanda, o vestido, a fumaça. Dentro dos olhos, a imagem vira duas lanternas de carro freando na estrada","Mulher: Os olhos... pareciam lanterna de carro freando.","Aproxima até os olhos tomarem a tela. **Passagem:** as lanternas voltam a ser olhos","Freada longe, zumbido. Terror",None),
("Ela congelada: a mão parada no ar, a cinza crescendo no cigarro. Só a fumaça se mexe","Ela não gritou. Não chamou ninguém. Nem se mexeu.","Gira devagar em volta dela, como estátua. **Passagem:** cubo","Coração, quase sem música. Paralisia",None),
("Os dois de perfil, um em cada ponta da varanda. No meio, a brasa desce como relógio: 1, 2, 3, 4, 5 MINUTOS","Nem ela... nem ele. Cinco minutos se olhando.","Anda de lado de um rosto ao outro. **Passagem:** mergulho na brasa","Tique da brasa queimando. Tensão máxima",None),
("Tela dividida pela parede: dentro, parabéns e balões; fora, os dois olhos vermelhos. Ninguém na festa percebe","E do outro lado da parede... a festa continuava.","A câmera atravessa a parede. **Passagem:** flash de câmera","Palmas abafadas. Solidão",None),
("DOIS MESES DEPOIS. Ela na cama, olhos abertos, a luz do abajur acesa. Um carro freia na rua e a janela fica vermelha; ela puxa a coberta","Quase dois meses depois, ela ainda não dormia direito.","De cima, girando devagar. **Passagem:** varrida lateral","Freada na rua. Angústia",None),
("Close dela, mão no peito, olhando para a janela","Mulher: Eu tô apavorada até hoje.","Mergulha nos olhos; no reflexo, dois pontos vermelhos. **Passagem:** mergulho no reflexo","Voz treme, piano só. Medo que ficou",None),
("De volta ao zoológico, amanhecendo com neblina. Uma tratadora anda com o balde e para: silêncio demais","Só que não acaba aí. Dias depois, o zoológico amanheceu quieto.","Anda de lado com ela pela fileira de recintos. **Passagem:** vira como carta","Balde cai, eco. Pressentimento",None),
("Cinco plaquinhas de recinto. Em cada nome, a silhueta do animal vira contorno de luz e a lâmpada apaga. Sem corpo e sem sangue","Dois veados. Uma anta. Uma jaguatirica. Uma arara azul. Cinco animais... mortos.","Um passo de câmera por recinto. **Passagem:** mergulho na última luz","Um interruptor por nome. Tristeza",None),
("Laboratório. Cinco fichas na mesa: uma ganha o selo TÓXICO?; as outras quatro, CAUSA DESCONHECIDA","Num dos veados, o exame sugeriu um veneno que queima por dentro. Nos outros... nada.","De cima; as fichas viram uma a uma. **Passagem:** cubo","Carimbo. Investigação",None),
("O veterinário tira os óculos e olha para as fichas. Atrás, a bióloga balança a cabeça","Veterinário: Como ele engoliu isso? Os outros também teriam engolido.","Gira em volta da mesa. **Passagem:** varrida lateral","Lâmpada zumbindo. Dúvida",None),
("Um mural de investigação: de um lado, os cinco animais; do outro, o bicho. O barbante vermelho tenta ligar os dois e arrebenta","Foi o bicho? Ninguém provou. Nem que ele matou... nem que ele existiu.","Segue o barbante até ele arrebentar. **Passagem:** mergulho no buraco do mural","Barbante estica e estoura. Mistério",None),
("Na metade de cima, um monte de jornais com o desenho das meninas; na de baixo, ela sozinha na varanda com os dois olhos ao longe. Selo: SEM FOTO","Não tem foto. E o caso das meninas já tava em todo jornal. Mas ela garantia: ele tava ali.","Sobe dos jornais até a varanda. **Passagem:** a câmera dá a volta e vira os olhos dela","Tema da série, suave. Dúvida e respeito",None),
("Pelos seus olhos: a sua mão com o cigarro aceso, a varanda, a cabeça de capacete a quatro metros. Atrás de você, a luz e as risadas da porta. A brasa chega no fim. Os olhos piscam uma vez. Letreiro: SUA PRIMEIRA PALAVRA?","O cigarro ainda tá aceso. Ele tá a quatro metros... e a festa, atrás da porta. Qual é a primeira palavra que sai da sua boca?","Câmera na mão, tremendo de leve; em \"atrás da porta\" olha para trás e, quando volta, a cabeça está mais perto. **Passagem:** os olhos apagam e a tela escurece","Coração, a festa longe, a brasa apaga no silêncio. Arrepio",None),
]
assert len(C)==28
t=0;rows=[]
f=lambda x:f'{int(x//60)}:{int(x%60):02d}'
w=0
for i,(a,b,c,d,du) in enumerate(C,1):
    txt=re.sub(r'^(Mulher|Veterinário|Homem de terno): ','',b)
    if du is None:
        du=len(txt)/16.2+.35*len(re.findall(r'\.\.\.|[.?!](?=\s)',txt))+.45
        if i==28:du+=3
        w+=len(txt)
    rows.append(f'| {i} | {f(t)}–{f(t+du)} | {a} | {b} | {c} | {d} |');t+=du
print('total',t,'chars novos',w)
head=open('especial-2/prompt-especial-2.md').read()
cri=re.search(r'\*\*A criatura:\*\*.*?\n',head)[0].replace('**A criatura:**','**A criatura (mesma da série):**')
M=f'''# PROMPT: O ET de Varginha, Especial 3 (O bicho do zoológico)

Vídeo vertical 9:16 (1080x1920, 30 fps, no máximo 2min) em animação 2D vetorial, no HyperFrames, com as 28 cenas abaixo **na ordem e sem pular nenhuma**. O áudio manda: cada corte cai junto com a fala.

## Guia rápido para o editor
- **Formato:** 1080x1920, 30 fps, MP4 H.264, som AAC. Arquivo leve, até uns 22 MB. Vídeo inteiro, sem dividir.
- **Tempo:** a coluna Tempo é estimada (total perto de {f(t)}). Depois da narração gravada, vale o tempo da voz.
- **Ordem de montagem:** 1) narração inteira na linha do tempo; 2) cenas cortadas em cima da fala; 3) letreiros; 4) legendas; 5) efeitos; 6) música por último, sempre abaixo da voz.
- **Volume:** voz uns 9 dB acima da música; final perto de -14,5 LUFS.
- **Áreas seguras:** legenda perto de y 1545. Nada importante nos 250 px de cima, nos 320 px de baixo nem nos 130 px da direita, onde ficam os botões do app.

### Cores de cada ambiente
| Ambiente | Cores |
|---|---|
| Bosque e varanda, 21h | azul-noite #0b2233, mato #12332f, madeira #5a3a28 |
| A festa | dourado #ffc83d, laranja #ff9a4a, bandeirinhas #d9573a e #4fa79a |
| Os olhos | vermelho #ff2b1f, que pinta tudo em volta; capacete #d9a93a |
| Zoológico de manhã | neblina #b9c7c4, verde frio #5f7d72 |
| Laboratório | branco frio #dfe8e6, metal #7d8c90 |
| Letreiros | creme #f3ead0, palavra-chave #ffc83d, carimbo #d9261c |

### Textos que aparecem na tela
| Cena | Texto |
|---|---|
| 4 | NÃO VIU O ESPECIAL 2? TÁ NO PERFIL |
| 5 | ESPECIAL 3 / O ÚLTIMO |
| 7 | O ET DE VARGINHA / O BICHO DO ZOOLÓGICO |
| 8 | 21 DE ABRIL DE 1996, 21H |
| 11, 16, 21, 25 | DRAMATIZAÇÃO (pequeno) |
| 13 | 4 METROS |
| 14 | SEGUNDO ELA |
| 15 | CAPACETE DOURADO |
| 18 | 1, 2, 3, 4, 5 MINUTOS |
| 20 | DOIS MESES DEPOIS |
| 23 | os cinco nomes, um por recinto |
| 24 | TÓXICO? / CAUSA DESCONHECIDA |
| 26 | NINGUÉM PROVOU |
| 27 | SEM FOTO |
| 28 | SUA PRIMEIRA PALAVRA? |

### Vozes
| Quem | Jeito de falar |
|---|---|
| Narrador | o mesmo da série; fala mais baixo na varanda, como quem não quer ser ouvido |
| Mulher | voz de senhora. Cena 11 leve e tranquila; cena 16 sem ar; cena 21 quase chorando |
| Veterinário | cansado, pensando alto. Não grita |

### Música por trecho
| Cenas | Clima |
|---|---|
| 1 a 7 | percussão, fita voltando, respiração no escuro, impacto no título |
| 8 a 11 | noite gostosa: grilos e festa ao fundo |
| 12 a 16 | os grilos param; cordas baixinhas até os olhos acenderem |
| 17 a 19 | quase sem música: coração, brasa queimando e a festa abafada |
| 20 a 21 | piano só. O medo que ficou |
| 22 a 25 | tristeza, depois investigação |
| 26 a 27 | tema da série, suave, em dúvida |
| 28 | coração, risadas longe, brasa apagando, silêncio |

## Regras gerais
- **Começo fixo:** flashback do especial 2 com o áudio original (até 10 s, já com a fita), depois o aviso falado e escrito de que é o TERCEIRO E ÚLTIMO ESPECIAL.
- **Ordem cronológica:** 21 de abril (a festa e a varanda), dois meses depois (o medo dela) e a virada das mortes, dita como "dias depois" daquela noite.
- **Fio visual:** o vermelho da lanterna de freio. Está no título, nos olhos, na janela do quarto e no final. A brasa do cigarro é o relógio do vídeo.
- **Surpresa guardada:** a cena 14 esconde os olhos. Eles só acendem na 16.
- **Câmera com cara de 3D:** mergulho no rosto, câmera andando para um lado só com o fundo em camadas, cubo e giro em volta. Porta nunca fecha em cima de um rosto.
- **Transições:** nunca a mesma três vezes seguidas. Sem piscadas rápidas. Nenhuma cena parada.
- **Os animais:** só silhueta virando luz. Sem corpo, sem sangue e sem sofrimento.
- **O cigarro:** aparece porque faz parte do relato. Sem charme e sem close de tragada.
- **Emoção:** sossego, susto, paralisia, medo que fica e tristeza, sem exagero.
- **Final próprio:** pelos olhos de quem assiste, na varanda. O comentário natural é uma palavra só. Não repetir botões, telefone, chave, balão vazio, gado, cheque ou placa COMENTA AÍ.
- **Aviso:** "DRAMATIZAÇÃO" pequeno nas falas dos personagens.
- **Fatos:** o encontro é relato dela. O vídeo não diz que o bicho matou os animais.

## Personagens com visual travado
{cri}
**Só neste vídeo:** aparece do pescoço para cima e usa um capacete dourado, liso, que cobre as três saliências. Não se mexe. No final, pisca uma vez.

**Os quatro homens de terno:** só no flashback, iguais ao especial 2.

**O desenho das meninas (cena 15):** igual à criatura da parte 1, sem capacete.

## Pessoas novas (visual fictício, sem nome)
- **A mulher:** 67 anos, pele morena clara, cabelo curto grisalho, brincos dourados, vestido verde-água #4fa79a com casaquinho creme. Mesmo vestido do gancho do especial 2, agora com a idade certa; no flashback ela já aparece assim.
- **O veterinário:** uns 45 anos, jaleco, óculos, cabelo escuro.
- **A bióloga:** uns 40 anos, cabelo preso, camisa cáqui. Não fala.
- **Festa e tratadora:** figurantes, quase sempre em silhueta.

## Cenas
| # | Tempo | Cenário e ação | Fala | Câmera e transição | Som e emoção |
|---|---|---|---|---|---|
'''+'\n'.join(rows)+'''

## Fontes e dúvidas
- **O encontro:** Revista UFO, "Avistamentos de ETs continuam em Varginha" (1º de julho de 1996), entrevista feita na casa dela quase dois meses depois. Traz as 21h, a festa no restaurante do zoológico, o cigarro na varanda, os 4 metros, os 5 minutos sem se mexer, a pele marrom e oleosa, o corte no lugar da boca, o capacete dourado, os olhos como "faróis traseiros de carro freando", o sono ruim e o "apavorada até hoje".
- **O capacete:** a maioria fala em capacete. Outra versão diz que eram partes douradas dos lados da cabeça que ela entendeu como capacete.
- **Como terminou:** a fonte que lemos não conta como a criatura foi embora. Por isso o vídeo não inventa.
- **Os cinco animais:** lista do Portal Vigília (dois veados, jaguatirica, anta e arara azul). Uma reportagem de 2026 cita a bióloga com veado, anta e jaguatirica, sem a arara.
- **Quando morreram:** a Revista UFO e o Portal Vigília dizem que foi nos dias depois do encontro. Um texto da própria Revista UFO diz que foi antes, e um jornal fala em fevereiro a abril. O vídeo segue a versão mais repetida.
- **O exame:** só sugere um tóxico cáustico em um dos veados, não confirma. Nos outros, causa desconhecida.
- **O veterinário:** a fala dele resume o que ele disse ao Portal Vigília. A bióloga também disse que não tinha explicação.
- **Outro lado:** reportagem de 2026 do Estado de Minas registra a versão de causas naturais ou problema sanitário. Não achamos foto nem outra testemunha do encontro, e o caso das meninas já era famoso havia três meses.
'''
open('especial-3/prompt-especial-3.md','w').write(M)
