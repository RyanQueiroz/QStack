---
name: escrever-spec
description: Escreve ou revisa a spec técnica de uma fatia, com comportamento esperado, casos de borda, restrições com o motivo e prova executável, pronta para outra sessão implementar sem perguntar. Use quando o usuário pedir spec, especificação, brief, issue ou detalhamento de uma fatia de PRD, ou quando uma mudança for grande demais para implementar direto do pedido. Para decidir problema e escopo de produto, use qstack:escrever-prd.
argument-hint: "[tema/fatia]"
---

# Escrever uma spec

A spec diz o que muda e como provar que ficou pronto. Quem vai ler é uma sessão nova, sem esta conversa, em qualquer modelo. Ela sabe programar e lê o repositório. O que ela não tem é a decisão, o motivo e o fato externo.

## Onde fica

No lugar onde o repositório já guarda spec. Sem lugar definido, use `docs/specs/<tema>/<nn>-<fatia>.md`, com o mesmo tema do PRD, e siga para o git a mesma escolha feita para o PRD. Se não há PRD, pergunte ao usuário, uma vez, se a pasta entra no git ou fica só na máquina.

Se `git check-ignore docs/specs/x.md` responder, a pasta está fora do git e só existe no checkout principal. A partir de qualquer worktree, ela é:

```bash
echo "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs"
```

Documento fora do git é privado: o conteúdo dele também fica fora de issue, PR e commit.

Mudança pequena, que se descreve em uma frase e se desfaz sem esforço, não precisa de spec. Implemente direto.

## Antes de escrever

Leia o PRD da fatia e o código que ela toca: quem chama, o que já existe pronto, os testes que cobrem. Rode ou leia o que confirma o comportamento de hoje. Se o código contradisser o PRD, mostre a diferença ao usuário antes de seguir.

O que faltar e mudar o comportamento, pergunte. Lacuna que você preenche calado volta como retrabalho, porque quem implementa não sabe que era palpite.

## Desenhe antes de escrever

O tamanho da mudança escolhe a skill. Meça a fatia, e não o tema inteiro.

- **Grande: `qstack:battle-royale`.** Basta uma destas: atravessa três ou mais partes do sistema, converte ou apaga dado já gravado, quebra um contrato que alguém de fora do repositório usa, ou sai caro desfazer.
- **O resto: `qstack:architect`.** Se as duas formas que ela esboçar empatarem, passe para a `battle-royale`.

Parte é o que alguém poderia mudar sozinho, como pedidos, cobrança ou notificações. A tela, a rota e a consulta de um mesmo recurso contam como uma. Campo novo e opcional não conta como mudança em dado gravado.

A `battle-royale` roda três modelos e um juiz, e só compensa quando errar a forma sai caro. Mande para ela o desenho, e não a spec: peça os tipos, os contratos, as fronteiras e quem é dono de cada dado, e passe o caminho do PRD e o do código que você acabou de ler.

Nos dois casos, a forma escolhida entra na seção "Desenho" da spec, com a descartada e o motivo.

## O que escrever

Copie [references/modelo-spec.md](references/modelo-spec.md). Há um exemplo preenchido em [references/exemplo-spec.md](references/exemplo-spec.md), que mostra a densidade, não a forma obrigatória.

- **Escreva o que o código não conta.** O que se acha com uma busca fica de fora: a cópia na spec envelhece e passa a mentir.
- **Descreva o comportamento e o desenho escolhido, e deixe o resto do caminho para quem implementa.** Passo numerado só quando a ordem protege algo, como uma migração que copia antes de apagar.
- **Restrição vem com o motivo.** "Mantenha as chaves do corpo do `POST /pedidos`: sem uma delas, a API recusa a inclusão" ensina mais que uma proibição em maiúsculas.
- **Obrigatório se escreve como obrigatório.** "Se possível" e "tente" são lidos como permissão para não fazer.
- **Aponte por caminho e símbolo:** `src/pedidos/cancelar.ts` (`cancelarPedido`). Número de linha muda a cada commit.
- **Caso de borda tem resultado.** Pense na recusa, no dado vazio ou nulo que vem de fora, em quem não tem acesso à função, na repetição e na concorrência. Se o sistema atende vários clientes separados, pense também no segundo cliente com o mesmo dado.
- **"Pronto quando" é o que se roda ou se vê.** Cada item tem comando ou observação que dá certo ou errado. "Funciona bem" não prova nada.
- **Segurança tem resposta própria:** quem passa a ler ou gravar o quê, e onde fica a trava. Se nada muda, diga isso.
- **O que já está no `CLAUDE.md`, no `AGENTS.md`, numa regra ou no lint não se repete.** Cite só a exceção que esta fatia pede.

Deixe de fora modelo, nível de esforço, número de subagentes e lembretes como "pense passo a passo" e "verifique duas vezes". Eles dependem do modelo, e o que serve a um atrapalha outro. A prova em "Pronto quando" vale para todos.

A spec cabe numa sessão de trabalho e num PR. Se junta dois comportamentos que alguém poderia usar separados, divida em duas.

## Antes de entregar

1. Confira que cada caminho, símbolo e comando citado existe neste commit.
2. Teste a clareza com alguém que não viu esta conversa: um subagente ou uma sessão nova que receba só o caminho da spec e o pedido "sem implementar, liste as dúvidas e as suposições que você faria". Responda na própria spec o que for falta de informação.
3. Atualize o estado da fatia no PRD, com o caminho da spec.

A spec nasce `rascunho`. Ela vira `aprovada` quando o usuário diz que sim ou pede para implementá-la.

No relato, diga o que a fatia entrega, o que você decidiu e o que ainda depende do usuário.
