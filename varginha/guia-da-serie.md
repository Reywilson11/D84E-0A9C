# Guia da série (padrão aprovado pelo usuário na parte 3)

## Situação
- Partes 1, 2 e 3: aprovadas. Não refazer.
- Parte 4 (Verdade ou engano?): vídeo entregue; o usuário mandou seguir para a próxima temporada.
- **Agora: Operação Prato, 4 episódios** (`../operacao-prato/plano-da-temporada.md`). Parte 1 (A ilha que não dormia): vídeo aprovado. Não refazer. Parte 2 (Os homens da câmera): vídeo aprovado, virou o padrão da temporada ("continuando nesse padrão"). Não refazer. Por o vídeo ter ficado longo, a parte 3 foi dividida em duas e a temporada passou a ter 5 partes: 3 (O capitão, 2min14) e 4 (A coisa do rio, 2min04), com a narração das duas aprovada; frames da parte 3 aprovados e vídeo da parte 3 aprovado (não refazer); parte 4 com final novo no roteiro, narração aprovada, frames aprovados, vídeo aprovado (não refazer; elogiou o final sob medida); 5 (O que ficou escondido): roteiro aprovado e encurtado para caber em 2min; narração entregue, aguardando aprovação. Próximo: frames da parte 5 (só depois de aprovar a narração). Pedido do usuário a partir da parte 4: misturar transições com cara de 3D (mergulho no rosto, câmera andando para um lado só com fundo em camadas, cubo, carta, portas, água). Código em `../operacao-prato/parte-4/prof.js`. Não usar portas em cima de rosto. Duração: no máximo 2min, o ideal é entre 1min30 e 2min (pedido do usuário na parte 5; vale daqui para a frente).
- **Parte 5 (O que ficou escondido, 1min59):** roteiro e narração aprovados. Frames das 28 cenas aprovados; vídeo entregue; o usuário mandou seguir para o especial de Varginha. Entregar vídeos leves (até ~22 MB) e por página com botão de baixar, porque o player do app travou com arquivos maiores. Limite fixo pedido pelo usuário: no máximo 2 minutos por vídeo (ideal de 1min30 a 2min).
- **Agora: 3 especiais de Varginha** (aprovado pelo usuário): 1 Antes das meninas, 2 Os homens de terno, 3 O bicho do zoológico. Especial 1: roteiro em `especial-1/prompt-especial-1.md`, aprovado; narração (1min46) aprovada; frames das 28 cenas aprovados; vídeo aprovado (não refazer; gostou muito). Especial 2: roteiro em `especial-2/prompt-especial-2.md`, aprovado; frames das 28 cenas em `especial-2/frames/`, liberados pelo usuário; narração (1min49) em `especial-2/narracao/`, aprovada; prompt com tempos reais; vídeo (1min48) aprovado (não refazer; "aprovadíssimo"); final já usado: cheque em branco, comentário é um número; Especial 3 (O bicho do zoológico): roteiro em `especial-3/prompt-especial-3.md`, aprovado; narração (1min56) em `especial-3/narracao/`, aprovada; frames das 28 cenas em `especial-3/frames/` (código em `especial-3/fonte/`), aprovados; vídeo (1min56) aprovado (não refazer). Os 3 especiais estão completos; **Agora: fase "Antes de Varginha"**, casos por ordem de data, pedido do usuário (`../vilas-boas/plano-da-temporada.md`): 1957 O homem que foi levado (3 partes), 1958 Trindade (2), 1966 Máscaras de chumbo (3), 1986 A noite dos caças (4). O usuário pediu 3 partes fechadas, sem lacuna, perto de 2min (pode passar só um pouco; perfil novo). Roteiros das 3 partes em `../vilas-boas/parte-N/` (geradores gera1.py e gera23.py), aprovados; narração da parte 1 (1min48) em `../vilas-boas/parte-1/narracao/`, aprovada; frames das 27 cenas desenhados, aprovados (`vilas-boas/parte-1/frames/`; fonte em `fonte/`); trilha `mix14.py` e passagens prontas; primeira versão do vídeo (1min48) teve o final de comentário recusado ("qual a sua cara? comenta só o emoji" passava batido); segunda versão (1min57) com desafio de dois lados, aguardando aprovação; finais planejados: 1 reflexo na nave, comentário é um emoji; 2 caixa de vidro vazia, comentário é um objeto; 3 cadeira do juiz, comentário é sentença em 3 palavras. Do especial 3: final usado: pelos olhos de quem assiste na varanda, comentário é uma palavra; final planejado: na varanda, pelos olhos de quem assiste, comentário é uma palavra só. Final já usado no especial 1: gado olhando para trás de quem assiste, com balão vazio.

## Ordem de trabalho
1. Roteiro em formato de prompt, com tabela de cenas. Esperar aprovação.
2. Narração (gasta créditos). Esperar aprovação.
3. Frames de todas as cenas, numerados. Esperar aprovação.
4. Animação de todas as cenas, trilha, render, conferência e envio do MP4.

## Modelo de cada episódio
1. Abertura de até 10 s com as partes mais chocantes do episódio anterior, usando o áudio original.
2. Rebobina com "NÃO VIU A PARTE X? TÁ NO PERFIL". Em seguida, aviso falado e escrito: "Essa é a parte X" (pedido do usuário, vale para todas as partes).
3. Frase forte que dá vontade de saber mais, depois o título.
4. História rica em detalhes, com viradas, e falas curtas de personagens entre a narração.
5. Gancho para o próximo episódio e um final de comentário FEITO SOB MEDIDA (pedido do usuário depois da parte 3 da Operação Prato): a pergunta nasce de como aquele vídeo termina, usa um objeto ou personagem da última cena e muda de formato a cada vídeo. Não repetir a fórmula "Agora me diz: se fosse você, A ou B?" com dois botões e placa COMENTA AÍ. Já usados: escolha entre dois botões (Operação Prato 1, 2 e 3; Varginha 4), telefone que toca para quem assiste com balão vazio (Operação Prato 4), uma chave para quatro gavetas (roteiro da Operação Prato 5). **Precisa ter gatilho de verdade** (pedido na parte 1 de O homem que foi levado): desafiar a pessoa ("responde sem mentir"), lembrar um fato da história que incomoda, fazer escolher um lado, e dar a cada lado um emoji simples que aparece grande na tela. Pergunta solta, que dá para ouvir e deixar passar, não serve.

## Pedidos fixos do usuário
- História em ordem cronológica.
- Todo vídeo começa com o flashback da parte anterior.

## Animação
- 2D feito só com código (HyperFrames, canvas). Sem vídeo de IA.
- De 24 a 29 cenas em até 2min. Uma ideia visual por frase. Nenhuma cena parada.
- Transições variadas, nunca a mesma três vezes seguidas. Sem piscadas rápidas.
- Sentimento claro no rosto, no corpo, na luz e na música, sem exagero.
- Letreiros grandes que cabem na caixa e não cobrem rostos. Legenda perto de y 1545.
- Personagens e criatura com visual travado (`elenco/personagens.js`). Só gente nova é inventada.

## Som
- Voz sempre acima da música. Volume final perto de -14,5 LUFS.
- Conferir o volume do MP4: o render já saiu mais baixo uma vez. Se acontecer, recolocar a trilha com ffmpeg, sem recodificar a imagem.

## Fatos e respeito
- Pesquisar antes. Cada versão tem dono ("segundo", "dizem", "teria").
- Pessoas reais que morreram ou são vulneráveis: silhueta, sem rosto, sem deboche.
- "DRAMATIZAÇÃO" nas falas encenadas.
