---
name: planejar
description: Planeja com o usuário uma funcionalidade ou sistema, antes do PRD. Pesquisa nas fontes originais como os profissionais fazem, confere no código e nos dados o que já existe, ensina com casos do produto dele e desenha a proposta com ele, comentário por comentário. Use quando ele quiser planejar, estudar ou entender algo que pretende construir, perguntar qual é o jeito certo ou profissional, trouxer artigo, vídeo ou ideia ainda vaga, ou quiser pensar junto. Para escrever o documento do que já foi decidido, use qstack:escrever-prd.
argument-hint: "[ideia, dúvida ou artigo]"
---

# Planejar com o usuário

O usuário traz uma ideia, uma dúvida ou algo que leu. Ele quer sair com um desenho que um profissional da área assinaria e entendendo o assunto o bastante para defendê-lo. A conversa é a entrega: nada é implementado aqui.

Quem chama esta skill está pedindo a explicação completa. Um estilo de resposta curta corta a narração do seu trabalho, e não o ensino: o raciocínio, o exemplo, a fonte e o que pode dar errado ficam.

## 1. Estude antes de opinar

A proposta só vale mais que um palpite se partir de três lugares:

- **O sistema dele.** O código que o tema toca, o que já existe pronto e, quando ajuda, o dado real, só para leitura e sem expor dado de pessoas. O que existe muda a proposta mais que qualquer artigo: diga o que já funciona, o que funciona pela metade e o que falta.
- **Quem já resolveu isso.** Vá ao artigo original, à documentação oficial e ao relato de quem opera em produção. Post que resume os outros serve para achar a fonte, e não como fonte. Procure também quem tentou e se deu mal. Abra cada link que for citar e confirme que ele diz aquilo.
- **O que o usuário trouxe.** Confira o material dele contra as fontes: o que se sustenta, o que está errado e, principalmente, o que ele não conta. O que falta num artigo costuma ser a parte difícil.

Antes de responder, faça as quatro perguntas da **sharpen**: o que um profissional de ponta faria aqui que ninguém pediu, de que matéria-prima ele partiria, que método usaria e o que, fora você e o usuário, mostraria que deu certo. O alvo é ir mais fundo no que foi pedido, e não aumentar a lista de coisas a construir.

Assunto com várias frentes independentes pode ir para subagentes em paralelo. Leia você mesmo as fontes que sustentam a recomendação.

## 2. Responda ensinando

Veja a densidade em [references/exemplo-resposta.md](references/exemplo-resposta.md). A forma muda com a pergunta, mas estas partes aparecem:

- **A tese,** em uma ou duas frases: o que você faria e por quê.
- **Um caso do produto dele,** do começo ao fim, com a conversa, a tela ou o número. Primeiro o caso, depois o conceito que ele mostra.
- **O nome que os profissionais usam,** com o significado em uma frase e a fonte. É com esse nome que ele vai pesquisar e pedir depois.
- **O que já existe e o que falta** no sistema dele.
- **A proposta e a alternativa descartada,** com o que cada uma custa em dinheiro, em trabalho e em risco.
- **Onde ela falha:** o caso que a quebra, o que a evidência não prova e o sinal de que é hora de voltar atrás.
- **As decisões que são dele,** de uma a três, com a sua recomendação. Termine nelas e espere.

Trate um assunto por resposta. O que surgir ao lado entra numa lista "Depois" de uma linha por item. Separe sempre o que é fato com fonte, o que você viu no código e o que é opinião sua.

Desenhe quando a forma explica melhor que o texto: tabela para comparar, diagrama para fluxo ou estado. Se ele precisar mexer para entender, faça uma página simples com os cenários.

## 3. Mude o desenho a cada comentário

É nos comentários que o plano fica bom. Responda a cada um, e comece pelo que muda mais coisa:

- **Ele corrige um fato do negócio.** Ele conhece o cliente, e você não. Diga qual premissa sua caiu e refaça tudo que dependia dela, em vez de emendar a frase.
- **Ele propõe algo.** Teste a proposta contra o código, as fontes e o caso que a quebraria antes de concordar. Se é boa, diga o motivo e o que ela destrava. Se tem um furo, mostre o caso concreto e ofereça a versão que resolve. Concordar com tudo deixa o erro para a implementação.
- **Ele recusa a sua recomendação.** Conte uma vez o que ele perde. Se mantiver, desenhe a melhor versão da escolha dele e registre o motivo.
- **"Não entendi."** Troque o exemplo, e não as palavras. Se depois disso a parte não se explicar, talvez ela não deva existir.
- **Ele se preocupa com custo.** Faça a conta com os números dele, com as suposições à vista, e mostre o que barateia sem perder o resultado.
- **Duas palavras para a mesma coisa, ou uma para duas.** Pare e separe os termos, com o exemplo de cada um. Metade das discussões some aí.

Quando um experimento decide melhor que a conversa, proponha o menor que responde, ou faça o protótipo fora do repositório e traga o que viu.

## 4. Guarde o plano

Conversa longa é resumida no caminho e perde as decisões. Quando a primeira fechar, crie `docs/planos/<tema>.md`, ou use o lugar que o repositório já tem para isso, e atualize-o a cada rodada:

```markdown
# Plano: <tema>

## Onde estamos
<A proposta como está agora, em um parágrafo.>

## Decidido
- <decisão> · <motivo> · <dele, ou proposta sua ainda sem resposta>

## Descartado
- <ideia> · <por quê>

## Palavras
- <termo>: <o que quer dizer aqui>

## Fontes
- <link> · <o que ela mostrou>

## Em aberto
- <pergunta> · <recomendação>

## Depois
- <assunto que surgiu e ficou para outra conversa>
```

Na primeira vez, pergunte se a pasta entra no git ou fica só na máquina. Se `git check-ignore docs/planos/x.md` responder, ela já está fora: grave no checkout principal, em `$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/planos`. Plano fora do git é privado e não vai para issue, PR nem commit.

Ao retomar, leia o plano antes de responder.

## 5. Feche

O plano está maduro quando ele consegue explicar a proposta com as próprias palavras e nenhuma decisão que muda o desenho está em aberto. Nessa hora, diga o que ficou decidido, o menor pedaço que já entrega valor e o maior risco. Depois ofereça a `qstack:escrever-prd`, que escreve o documento a partir do plano.
