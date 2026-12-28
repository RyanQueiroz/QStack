---
name: ketchup-video
description: Põe você em dia como o /ketchup, com um vídeo curto e legendado do que aconteceu e, embaixo, em texto, o que espera a sua decisão.
disable-model-invocation: true
---

# Ketchup em vídeo

Leia [a skill ketchup](../ketchup/SKILL.md) e siga-a, trocando o resumo e as imagens dela por um vídeo curto e legendado. O período começa na última mensagem que o usuário escreveu antes de `/ketchup-video`, e não antes de um `/ketchup` anterior. Escrever e renderizar o vídeo, numa pasta de `mktemp -d` fora do repositório, é a única exceção à regra de só leitura.

A resposta traz, nesta ordem: a frase de abertura da ketchup, o vídeo, uma linha com o trabalho que sobrou e você consegue fazer sozinho, e as pendências. Se o vídeo mostra as opções de uma decisão, chame cada uma pelo nome que ela tem nele. Se a renderização falhar, diga isso em uma linha e entregue a abertura e as pendências.

## Slides

Parta das capturas, gravações, diffs e dados que o trabalho gerou, e não do que a conversa conta sobre eles. Antes de desenhar, escreva a frase com que o usuário deve sair e uma linha por slide, e corte o slide que não muda o que ele sabe. Use no máximo 10, e menos é melhor. Essas anotações não vão para a resposta.

Cada slide diz uma coisa só. Construa todos sobre a mesma imagem e vá mudando-a, em vez de pular para outra sem relação. Uma cor ou forma significa o mesmo do começo ao fim. Mostre o trabalho em imagem: como o sistema funciona, uma pilha de PRs com o estado de cada um, o antes e o depois de um conserto, opções lado a lado. Aponte o que mudou com seta, destaque e movimento. Lista de tópicos, lista de estados, tabela e caixas sem ligação entre si não servem de slide.

Use o mínimo de texto. Cada rótulo fica em cima do que ele nomeia, em palavras que alguém diria, e não etiquetas como "Testes: ok". Não descreva o que a imagem já mostra, nem repita um fato entre slides ou no texto embaixo do vídeo.

Mostre o que deu cada coisa que o usuário pediu, e se está pronta, rodando, falhou ou não foi conferida. Não mostre como pronto o que ainda espera por ele. Mostre também o bug achado e corrigido no caminho. Se uma mudança visível não tem captura, diga isso no slide dela, com o que mudou na tela. Desenhe só a partir de fatos que você tem: não invente número nem desenhe uma tela que não capturou.

## Legendas

Cada slide leva uma linha de umas dez palavras que diz o ponto dele como você contaria ao usuário, só com o que aquele slide mostra. Diga o que a imagem significa, em vez de ler os rótulos.

A legenda fica numa faixa abaixo do slide, com a mesma altura em todos e vazia fora ela, para não cobrir nada. A letra é pequena, mas legível no tamanho em que o vídeo aparece na conversa.

## Renderize

O resultado é um MP4 deitado, sem som, com movimento entre os slides. Cada quadro é o próprio slide, de ponta a ponta, em cima da faixa da legenda. Gere os quadros a partir dos slides, e não gravando a tela. A legenda vai gravada nos quadros e fica visível durante toda a pausa do slide.

**A pausa** é o tempo em que o slide está inteiro na tela, sem contar a entrada e a saída. Ela dá pelo menos um segundo para cada três palavras que o slide acrescenta: a legenda e cada palavra que não estava no slide anterior, incluindo rótulo que mudou. No primeiro slide contam todas. Palavras dentro de uma captura de tela não contam.

Um caminho que funciona é uma página HTML que desenha o quadro de um instante dado, sem animação que dependa do relógio, fotografada quadro a quadro por um navegador sem janela e montada com `ffmpeg` em H.264 e `yuv420p`, que toca em qualquer player. Sem `ffmpeg` na máquina, este comando mostra o caminho de um, sem instalar nada no sistema:

```bash
uv run --no-project --with imageio-ffmpeg python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"
```

## Confira o arquivo

Confira no vídeo pronto, e não nos slides:

1. Veja um quadro de cada slide no tamanho da conversa: a legenda se lê e não cobre nada.
2. Meça cada pausa comparando os quadros do arquivo com o slide. Um detector de imagem parada não serve, porque conta como parado o fim quase invisível de uma transição.
3. Compare a pausa medida com as palavras que o slide acrescenta.

Conserte o slide que não dá para ler nesse tempo, renderize e confira de novo. Se a terceira tentativa ainda falhar, trate como renderização que falhou.

Mostre o vídeo dentro da resposta, pelo caminho absoluto. Se a interface não toca vídeo, dê o link do arquivo.
