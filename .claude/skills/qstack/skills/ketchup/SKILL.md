---
name: ketchup
description: Põe você em dia com o que mudou nesta conversa desde a sua última mensagem, em palavras simples e com imagens pequenas, e lista o que espera a sua decisão.
disable-model-invocation: true
---

# Ketchup

Ponha o usuário em dia com o que mudou nesta conversa desde a última mensagem que ele escreveu antes de `/ketchup`. Ele precisa entender cada mudança, e não só em que pé ela está, e conseguir decidir tudo o que espera por ele lendo só a sua resposta. Notificação e resultado de subagente não são mensagens dele. Parta de que ele lembra da última mensagem e de nada do que veio depois.

Fale como uma pessoa contando a outra o que aconteceu: palavras simples, frases curtas, sem jargão. Conte o que mudou para o usuário, e não como você fez: "os testes passam", e não "o CI está verde". Hash, caminho de arquivo, comando, número de build e contagem de testes só entram quando ele precisa deles para agir. Chame cada PR, branch ou agente por um nome que ele reconheça, e não por um apelido que você criou. Se um fato só faz sentido com contexto, dê o contexto ou deixe o fato de fora.

## Junte o que mudou

Este turno é só de leitura: não mude código, não suba aplicação, não dispare tarefa e não publique nada. As imagens saem do que você já tem.

Reúna o seu trabalho desde aquela mensagem, os relatos dos subagentes e as mensagens de qualquer outra pessoa na conversa. Veja o estado atual de cada PR, CI ou agente que a conversa tocou. Confira cada número que vai mostrar com o fato de onde ele veio, e avise quando corrigir um.

**Pendência** é a decisão ou o passo que só o usuário pode dar: escolha de produto, aprovação, ação sem volta, acesso que você não tem. Inclua as que continuam abertas, mesmo as de antes da última mensagem dele. O que você ainda consegue fazer sozinho não é pendência, e não invente uma para encher a resposta. Um passo que ele não pediu e de que o trabalho não precisa também fica fora, a não ser que seja uma ação sem volta esperando por ele: essa leva uma linha, sem imagem.

Uma decisão pode cobrir vários itens, como uma fila de PRs esperando merge. De cada item, levante o link, o que muda para quem usa, a evidência da sua recomendação, o risco e a recomendação. Escreva "não sei" no fato que falta e que pesa na decisão. Se não há link, deixe-o de fora.

## Escreva a resposta

Gaste as palavras nas decisões, e não na história. O que aconteceu cabe em umas 100 palavras, sem contar as imagens, e em menos quando aconteceu pouco. Cada item leva umas 30. A resposta cresce com o número de itens: não corte item, não troque a lista por uma contagem nem o item por um link. O link aprofunda, mas a resposta sozinha tem de bastar para decidir.

### 1. Abertura

Uma frase curta que diz o que espera o usuário, ou que nada espera. Se nada aconteceu e nada espera por ele, diga isso e pare.

### 2. O que aconteceu

- **Primeiro as imagens:** as capturas de tela e os vídeos que o trabalho gerou, e depois o diagrama que explica uma mudança, se houver.
- **Depois o resumo:** um tópico curto por coisa que o usuário pediu, com o que deu e se está pronto, rodando, falhou ou não foi conferido. Escreva como falaria em voz alta: "A busca estava lenta porque faltava um índice", e não "Revisão da busca: concluída". Cite o bug achado e corrigido no caminho.
- **Por último,** no máximo três linhas com o que muda o que ele sabe ou precisa fazer, e uma linha com o trabalho que sobrou e você consegue fazer sozinho.

Cada linha continua verdadeira quando lida sozinha. Não dê como pronto o que ainda espera o usuário, e deixe fora daqui o que as pendências já dizem. Trabalho que não mudou nada para ele também fica fora.

### 3. Pendências

Peça a decisão que é dele, como fazer merge, aprovar ou escolher, e dê a sua recomendação. Entra na recomendação o que você faria antes, o que precisa acontecer primeiro e o que não dá para desfazer. Dê o número ou o link de cada PR, issue ou agente envolvido.

O formato acompanha a decisão:

- **Um item:** um tópico com a decisão, a recomendação, o que muda para quem usa, a evidência e o risco.
- **Vários itens na mesma decisão:** a decisão e a recomendação uma vez só, e um tópico por item, do mais arriscado para o menos, com link e nome, o que muda para quem usa, a evidência e o risco. Repita a recomendação só no item em que ela é outra.
- **Escolha entre opções:** todas as opções que o trabalho avaliou, cada uma com o que o usuário ganha e o que ela custa, e como está hoje, quando houver um hoje. O custo já é o risco, então não o repita. Se as capturas mostram as opções, o ganho e o custo vão embaixo de cada captura.

Diga o risco mesmo quando é baixo: "Risco baixo: só mudam as cores." Diga o que a espera custa só quando for mais que atraso, como um prazo ou perda de dado.

## Imagens

Imagem é captura de tela, vídeo, diagrama ou gráfico. Tabela não conta.

Desenhe o que se entende melhor vendo do que lendo: como um sistema funciona, uma pilha de PRs com o estado de cada um, o antes e o depois de um conserto, opções lado a lado. Lista de estados, lista de pendências e caixas sem ligação entre si ficam em texto. Não dê o mesmo fato duas vezes, nem no texto nem entre imagens.

Cada imagem se lê num relance: até seis caixas, com até oito palavras em cada uma, em palavras que alguém diria, e não etiquetas como "Testes: ok". O fato que precisa de uma frase vai para o texto.

Mostre a captura ou o vídeo dentro da resposta quando a mudança é visível. Se uma mudança visível não tem captura, comece a linha dela no resumo com "Ainda sem captura" e diga o que mudou na tela. Use Mermaid para ligações e a ferramenta de gráfico da sessão para números. Se a interface não mostra imagem, como num terminal comum, dê o caminho absoluto do arquivo e diga em uma frase o que se vê nele.

Desenhe só a partir de fatos que você tem: não invente número, não desenhe uma tela que não capturou e só dê link do que existe.
