---
name: escrever-spec
description: Escreve ou revisa a spec de um PRD, inteiro ou de uma fatia, com desenho, comportamento e riscos, pronta para outra sessão implementar sem perguntar. Use quando o usuário pedir spec, especificação, brief ou issue, ou quando uma mudança for grande demais para implementar direto do pedido. Para decidir problema e escopo, use qstack:escrever-prd.
argument-hint: "[tema] ou [tema/fatia]"
---

# Escrever uma spec

A spec diz aonde chegar e como saber que chegou. Quem lê é uma sessão nova do Claude ou de outro modelo, sem esta conversa. Ela programa bem, lê o repositório e lê o PRD. O que falta a ela é a decisão, o motivo e o fato que não está no código. Tudo o que passa disso custa leitura em cada fatia, envelhece e prende quem poderia achar um caminho melhor.

Mudança que se descreve em uma frase e se desfaz sem esforço não precisa de spec: implemente direto.

## 1. Leia

O PRD da `qstack:escrever-prd` vem em um de vários modelos. Procure o sentido, e não o título da seção, e não peça que ele mude de formato. Se há um plano do tema em `docs/planos/`, leia também.

Siga no código o que o PRD toca: quem chama, quem guarda o dado, o que já existe pronto. Se o código contradisser o PRD, mostre a diferença ao usuário antes de seguir.

**Dois objetivos que se medem separados são duas specs.** "Ninguém ganha item falso" e "o servidor gasta metade" podem tocar o mesmo código, e juntos fazem o primeiro esperar pelo segundo. Escreva a que entrega valor antes e diga ao usuário qual ficou para depois.

## 2. Resolva as dúvidas

- **Só o usuário responde:** decisão de produto, conta ou acesso. Pergunte numa rodada só, com recomendação e cada opção na sua linha, como [neste exemplo](references/exemplo-rodada.md). As regras pequenas vão juntas, numa lista que ele confirma de uma vez. A resposta que quem usa o produto perceberia entra no PRD, junto da capacidade dela.
- **Só rodando dá para saber, e a resposta muda o desenho:** faça um experimento curto, fora do repositório, e escreva na spec o que mostrou. Fora disso, ler o código basta.
- **É técnica e se desfaz:** decida. Escreva na spec só se quem implementa poderia escolher outra coisa e atrapalhar.

A pergunta sem resposta vai para "Espera o usuário", na fatia dela.

## 3. Desenhe só o que as fatias dividem

Os tipos, os contratos entre as partes, quem é dono de cada dado e o que não pode acontecer. O resto é de quem implementa, com o código na frente. A fatia 6 vai mexer em código que a 2 ainda vai criar.

Se a primeira forma prenderia o resto, pense em outra bem diferente e fique com a mais simples de mudar depois. Desenhe você mesmo, sem abrir outros agentes.

## 4. Fatie

Cada fatia termina com algo novo que uma pessoa consegue fazer ou ver, e cabe num commit que se revisa de uma vez. Se só mexe por dentro, ela é parte de outra. Uma fatia por regra do PRD é demais: junte as que mudam o mesmo código.

- Tudo o que o PRD promete cai em alguma fatia. O que ficar de fora, diga ao usuário.
- O que o PRD não pede e você acha que falta vira uma pergunta de uma linha, e não uma fatia escrita.
- Primeiro vem a que entrega mais valor. Uma incógnita que pode derrubar o plano vem antes dela.

## 5. Escreva

Copie [references/modelo-spec.md](references/modelo-spec.md). O exemplo em [references/exemplo-spec.md](references/exemplo-spec.md) mostra a densidade.

- **Não repita o PRD.** A regra que já está lá, cite pelo nome da seção. Sem PRD, a spec traz o problema e as regras.
- **Não escreva o que se acha com uma busca,** nem o que já está no `CLAUDE.md`, no `AGENTS.md` ou no lint.
- **Descreva o resultado, e não os passos.** Passo numerado só quando a ordem protege algo, como copiar antes de apagar.
- **Restrição vem com o motivo.** "Mantenha as chaves do corpo do `POST /pedidos`: sem uma delas, a API recusa a inclusão."
- **Caso de borda entra quando alguém competente erraria,** com o resultado esperado. O óbvio fica de fora.
- **Aponte por caminho e símbolo,** como `src/pedidos/cancelar.ts` (`cancelarPedido`), e não por linha.
- **"Fora do escopo" é o que impede a mudança de crescer.** Escreva o que alguém acharia natural incluir.

Deixe de fora modelo, nível de esforço, subagentes e lembretes de método. Eles são de quem executa.

### Pronto quando

Uma linha por fatia, com o que a pessoa vê funcionando. A spec não lista testes, comandos nem casos para testar: quem implementa decide isso com o código na frente, e a `qstack:implementar` diz quanto.

A linha "Risco" existe só na fatia que mexe com dinheiro, dado gravado, permissão, concorrência ou migração. Ela diz, em uma frase, o que não pode acontecer.

Ela fica onde o repositório já guarda spec, ou em `docs/specs/<tema>/spec.md`, com o mesmo tema do PRD e a mesma escolha sobre o git. Se `git check-ignore docs/specs/x.md` responder, a pasta está fora do git: grave no checkout principal, em `$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs`, e mantenha o conteúdo fora de issue, PR e commit.

Ela nasce `rascunho` e vira `aprovada` quando o usuário diz que sim ou pede para implementá-la.

No relato, diga o que a spec entrega, a lista das fatias em ordem, o que você decidiu, o que entrou no PRD e o que depende do usuário. Sugira começar a implementação numa conversa nova, que parte só dos documentos.
