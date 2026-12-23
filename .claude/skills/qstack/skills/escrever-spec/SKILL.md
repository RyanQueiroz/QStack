---
name: escrever-spec
description: Escreve ou revisa a spec de um PRD, inteiro ou de uma fatia, com desenho, comportamento, casos de borda, segurança e prova executável, pronta para outra sessão implementar sem perguntar. Use quando o usuário pedir spec, especificação, brief ou issue, ou quando uma mudança for grande demais para implementar direto do pedido. Para decidir problema e escopo, use qstack:escrever-prd.
argument-hint: "[tema] ou [tema/fatia]"
---

# Escrever uma spec

A spec diz o que muda e como provar que ficou pronto. Quem vai ler é uma sessão nova, sem esta conversa, em qualquer modelo. Ela sabe programar e lê o repositório. O que ela não tem é a decisão, o motivo e o fato externo.

## Onde fica

Uma spec por tema, com todas as fatias do PRD, para a `qstack:implementar` ir até o fim sem parar. Se o usuário pedir uma fatia só, escreva só ela. Se o arquivo já existe, acrescente sem tirar as outras. Fatia que já tem arquivo próprio entra com o título, a dependência e o caminho dele. Mudança sem PRD é uma spec de uma fatia.

Ela fica no lugar onde o repositório já guarda spec. Sem lugar definido, use `docs/specs/<tema>/spec.md`, com o mesmo tema do PRD, e siga para o git a mesma escolha feita para o PRD. Se não há PRD, pergunte ao usuário, uma vez, se a pasta entra no git ou fica só na máquina.

Se `git check-ignore docs/specs/x.md` responder, a pasta está fora do git e só existe no checkout principal. A partir de qualquer worktree, ela é:

```bash
echo "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs"
```

Documento fora do git é privado: o conteúdo dele também fica fora de issue, PR e commit.

Mudança pequena, que se descreve em uma frase e se desfaz sem esforço, não precisa de spec. Implemente direto.

## Antes de escrever

Leia o PRD e o código que ele toca: quem chama, o que já existe pronto, os testes que cobrem. Rode ou leia o que confirma o comportamento de hoje. Confira se a peça pronta faz mesmo o que o PRD promete: um "enviar aviso" que só escreve no console não avisa ninguém. Se o código contradisser o PRD, mostre a diferença ao usuário antes de seguir.

Junte o que falta de todas as fatias e pergunte numa rodada só, com recomendação e cada opção na sua linha, como [neste exemplo](../escrever-prd/references/exemplo-rodada.md): a decisão que muda o comportamento e a conta ou o acesso que só o usuário libera. Lacuna que você preenche calado volta como retrabalho, porque quem implementa não sabe que era palpite. A pergunta que ele deixar sem resposta fica escrita na fatia, em "Espera o usuário". Quando quem chamou foi a `qstack:implementar`, escreva já com as suas recomendações e deixe as perguntas para a mensagem única dela.

## Desenhe antes de escrever

Faça um desenho por spec, com o que as fatias dividem: os tipos, os contratos, as fronteiras e quem é dono de cada dado. O resto de cada fatia fica para a hora de implementar, porque a fatia 6 vai mexer em código que a 2 ainda vai criar.

O tamanho do que a spec cobre escolhe a skill:

- **Grande: `qstack:battle-royale`.** Basta uma destas: atravessa três ou mais partes do sistema, converte ou apaga dado já gravado, quebra um contrato que alguém de fora do repositório usa, ou sai caro desfazer.
- **O resto: `qstack:architect`.** Se as duas formas que ela esboçar empatarem, passe para a `battle-royale`.

Parte é o que alguém poderia mudar sozinho, como pedidos, cobrança ou notificações. A tela, a rota e a consulta de um mesmo recurso contam como uma. Campo novo e opcional não conta como mudança em dado gravado.

A `battle-royale` roda três modelos e um juiz, e só compensa quando errar a forma sai caro. Mande para ela só o desenho, e não a spec, com o caminho do PRD e o do código que você acabou de ler.

Nos dois casos, a forma escolhida entra na seção "Desenho" da spec, com a descartada e o motivo.

## O que escrever

Copie [references/modelo-spec.md](references/modelo-spec.md). Há um exemplo preenchido em [references/exemplo-spec.md](references/exemplo-spec.md), que mostra a densidade, não a forma obrigatória.

- **Toda fatia pedida aparece.** A que falta aqui não é feita. A que junta comportamentos que alguém poderia usar separados vira duas, porque se uma parte trava a outra ainda sai. Se o PRD aprovado juntou, conte ao usuário que dividiu.
- **Escreva o que o código não conta.** O que se acha com uma busca fica de fora: a cópia na spec envelhece e passa a mentir.
- **Descreva o comportamento e o desenho escolhido, e deixe o resto do caminho para quem implementa.** Passo numerado só quando a ordem protege algo, como uma migração que copia antes de apagar.
- **Restrição vem com o motivo.** "Mantenha as chaves do corpo do `POST /pedidos`: sem uma delas, a API recusa a inclusão" ensina mais que uma proibição em maiúsculas.
- **Obrigatório se escreve como obrigatório.** "Se possível" e "tente" são lidos como permissão para não fazer.
- **Aponte por caminho e símbolo:** `src/pedidos/cancelar.ts` (`cancelarPedido`). Número de linha muda a cada commit.
- **Caso de borda tem resultado.** Pense na recusa, no dado vazio ou nulo que vem de fora, em quem não tem acesso à função, na repetição e na concorrência. Se o sistema atende vários clientes separados, pense também no segundo cliente com o mesmo dado.
- **"Pronto quando" é o que se roda ou se vê.** Cada item tem comando ou observação que dá certo ou errado. "Funciona bem" não prova nada.
- **Segurança tem resposta própria:** quem passa a ler ou gravar o quê, e onde fica a trava. Se nada muda, diga isso.
- **O que já está no `CLAUDE.md`, no `AGENTS.md`, numa regra ou no lint não se repete.** Cite só a exceção.

Deixe de fora modelo, nível de esforço, número de subagentes e lembretes como "pense passo a passo" e "verifique duas vezes". Eles dependem do modelo, e o que serve a um atrapalha outro. A prova em "Pronto quando" vale para todos.

## Antes de entregar

1. Confira que cada caminho, símbolo e comando citado existe neste commit.
2. Teste a clareza com alguém que não viu esta conversa: um subagente ou uma sessão nova que receba só o caminho da spec e o pedido "sem implementar, liste as dúvidas e as suposições que você faria". Responda na própria spec o que for falta de informação.
3. Atualize no PRD o estado de cada fatia, com o caminho da spec.

A spec nasce `rascunho`. Ela vira `aprovada` quando o usuário diz que sim ou pede para implementá-la.

No relato, diga o que a spec entrega, o que você decidiu e o que ainda depende do usuário.
