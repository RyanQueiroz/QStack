---
name: escrever-spec
description: Escreve ou revisa a spec de um PRD, inteiro ou de uma fatia, com desenho, comportamento, casos de borda, segurança e prova executável, pronta para outra sessão implementar sem perguntar. Use quando o usuário pedir spec, especificação, brief ou issue, ou quando uma mudança for grande demais para implementar direto do pedido. Para decidir problema e escopo, use qstack:escrever-prd.
argument-hint: "[tema] ou [tema/fatia]"
---

# Escrever uma spec

A spec diz o que muda e como provar que ficou pronto. Quem vai ler é uma sessão nova, sem esta conversa, em qualquer modelo. Ela sabe programar e lê o repositório. O que ela não tem é a decisão, o motivo e o fato externo.

Leia [q-mode](../q-mode/SKILL.md) e [o que muda nele aqui](../../docs/harness/qstack.md), e trabalhe nesse modo do começo ao fim. O seu papel é o do playbook [Multi-phase plan](../q-mode/playbooks/multi-phase-plan.md): você é dono do plano, e não do código. As etapas abaixo tomam o lugar dos passos dele e vão para a lista de tarefas. O formato também é o daqui: um arquivo com fatias, que viram um PR só.

## 1. Enquadre

Diga ao usuário, em uma ou duas frases, o objetivo e a menor mudança que chega lá. Mudança que se descreve em uma frase e se desfaz sem esforço não precisa de spec: implemente direto.

É uma spec por tema, com tudo o que o PRD pede dividido em fatias, para a `qstack:implementar` ir até o fim sem parar. Se o usuário pedir uma fatia só, escreva só ela. Se o arquivo já existe, acrescente sem tirar as outras. Fatia que já tem arquivo próprio entra com o título, a dependência e o caminho dele. Mudança sem PRD é uma spec de uma fatia.

Ela fica no lugar onde o repositório já guarda spec. Sem lugar definido, use `docs/specs/<tema>/spec.md`, com o mesmo tema do PRD, e siga para o git a mesma escolha feita para o PRD. Se não há PRD, pergunte ao usuário, uma vez, se a pasta entra no git ou fica só na máquina.

Se `git check-ignore docs/specs/x.md` responder, a pasta está fora do git e só existe no checkout principal. A partir de qualquer worktree, ela é:

```bash
echo "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs"
```

Documento fora do git é privado: o conteúdo dele também fica fora de issue, PR e commit.

## 2. Leia o PRD e rastreie

O PRD da `qstack:escrever-prd` fala do problema e das regras do produto, em um de vários modelos. A spec se adapta a ele: não peça que ele mude de formato, e só acrescente nele a regra de produto que o usuário decidir na etapa 3. Procure o sentido, e não o título da seção:

| No PRD | Na spec |
| --- | --- |
| problema e público | o critério para escolher entre dois desenhos, e quem é a pessoa de cada comportamento |
| solução ("What") | os comportamentos, que você divide em fatias |
| medida de sucesso | de onde sai o número. Se nada o grava hoje, gravar entra numa fatia. A meta só aparece depois do uso, então não vira item de "Pronto quando" |
| o que não será feito | "Fora do escopo" |
| hipótese, risco e pergunta aberta | as dúvidas da etapa 3 |

Se a `qstack:planejar` deixou um plano do tema em `docs/planos/`, leia também: ele traz o que foi decidido, o que foi descartado e as fontes. O que o usuário decidiu ali vale. O que está como proposta, confira no código.

O que o PRD não diz se divide em dois. O que só quem programa percebe, como contrato, concorrência ou ordem de entrega, é trabalho seu. O que quem usa perceberia, como quem pode fazer, o que conta como venda ou o que aparece quando falta saldo, é regra de produto e vai para a etapa 3.

Siga o que o PRD toca até o fim: quem chama, quem guarda o dado, o que já existe pronto, os testes que cobrem. Use a **how** na parte que você não conhece, a **why** quando a mudança desfaz uma escolha antiga e a **blast-radius** quando ela mexe em código que muitos usam.

Rode o que confirma o comportamento de hoje, porque nome de função não é prova: um "enviar aviso" que só escreve no console não avisa ninguém. Se o código contradisser o PRD, mostre a diferença ao usuário antes de seguir.

## 3. Resolva as dúvidas

Junte o que falta de todas as fatias e separe pelo jeito de resolver:

- **Um experimento responde:** faça o protótipo, pelo playbook [Prototype](../q-mode/playbooks/prototype.md), fora do repositório. O que você rodou e o que viu entra na spec.
- **Só o usuário responde:** é decisão de produto, conta ou acesso. Pergunte numa rodada só, com recomendação e cada opção na sua linha, como [neste exemplo](references/exemplo-rodada.md). As regras de produto pequenas vão juntas, numa lista que ele confirma de uma vez. Com a resposta, escreva a regra no PRD, junto da capacidade dela, para o PRD continuar explicando o produto sozinho.
- **É técnica e se desfaz:** decida, e escreva a escolha na spec. Lacuna preenchida calada volta como retrabalho, porque quem implementa não sabe que era palpite.

A pergunta que ficar sem resposta vai para "Espera o usuário", na fatia dela. Quando quem chamou foi a `qstack:implementar`, escreva já com as suas recomendações e deixe as perguntas para a mensagem única dela.

## 4. Desenhe

Comece pela forma do dado, com os princípios **foundational-thinking** e **model-the-domain**. Faça um desenho por spec, com o que as fatias dividem: os tipos, os contratos, as fronteiras e quem é dono de cada dado. O resto de cada fatia fica para a hora de implementar, porque a fatia 6 vai mexer em código que a 2 ainda vai criar.

O tamanho do que a spec cobre escolhe a skill:

- **Grande: `qstack:arena`.** Basta uma destas: atravessa três ou mais partes do sistema, converte ou apaga dado já gravado, quebra um contrato que alguém de fora do repositório usa, ou sai caro desfazer. Ela roda três modelos e um juiz, então mande só o desenho, e não a spec, com o caminho do PRD e o do código que você acabou de ler.
- **O resto: `qstack:architect`.** Se as duas formas que ela esboçar empatarem, passe para a `arena`.

Parte é o que alguém poderia mudar sozinho, como pedidos, cobrança ou notificações. A tela, a rota e a consulta de um mesmo recurso contam como uma. Campo novo e opcional não conta como mudança em dado gravado.

A forma escolhida entra na seção "Desenho" da spec, com a descartada e o motivo.

## 5. Fatie

Quem divide é você, porque o PRD não traz fatias. Se ele já vier dividido, parta da divisão dele e conte ao usuário o que mudou. Cada fatia é uma unidade do princípio **sequence-verifiable-units**: ao terminar, alguém vê um comportamento novo, e uma prova própria mostra isso antes de a próxima começar.

- **Tudo o que o PRD promete cai em alguma fatia.** O que falta aqui não é feito. Se algo ficar de fora, diga ao usuário o quê e por quê.
- **A que junta comportamentos que alguém poderia usar separados vira duas,** porque se uma parte trava a outra ainda sai.
- **Dependência é o que uma fatia precisa da outra para funcionar.** Entre as que não dependem, vem antes a que tem a maior incógnita, para o problema aparecer cedo.

## 6. Escreva

Copie [references/modelo-spec.md](references/modelo-spec.md). O exemplo preenchido em [references/exemplo-spec.md](references/exemplo-spec.md) mostra a densidade, não a forma obrigatória.

- **Escreva o que o código não conta.** O que se acha com uma busca fica de fora: a cópia na spec envelhece e passa a mentir. Também fica fora o que já está no `CLAUDE.md`, no `AGENTS.md`, numa regra ou no lint, a não ser a exceção.
- **Descreva o comportamento e o desenho, e deixe o resto do caminho para quem implementa.** Passo numerado só quando a ordem protege algo, como uma migração que copia antes de apagar.
- **Restrição vem com o motivo.** "Mantenha as chaves do corpo do `POST /pedidos`: sem uma delas, a API recusa a inclusão" ensina mais que uma proibição em maiúsculas.
- **Obrigatório se escreve como obrigatório.** "Se possível" e "tente" são lidos como permissão para não fazer.
- **Aponte por caminho e símbolo:** `src/pedidos/cancelar.ts` (`cancelarPedido`). Número de linha muda a cada commit.
- **Caso de borda tem resultado.** Pense na recusa, no dado vazio ou nulo que vem de fora, em quem não tem acesso à função, na repetição e na concorrência. Se o sistema atende vários clientes separados, pense também no segundo cliente com o mesmo dado.
- **Segurança tem resposta própria:** quem passa a ler ou gravar o quê, e onde fica a trava. Se nada muda, diga isso.
- **"Pronto quando" é o que se roda ou se vê,** pelo princípio **prove-it-works**. Cada fatia tem um teste e o comportamento visto com o sistema rodando. A que mexe com velocidade ou volume tem também um número: o de hoje, medido agora, e o que reprova.

Deixe de fora modelo, nível de esforço, número de subagentes e lembretes como "pense passo a passo". Eles são de quem executa, e o que serve a um modelo atrapalha outro.

## 7. Prove a spec

1. Confira que cada caminho, símbolo e comando citado existe neste commit.
2. Entregue a um `qstack:q-agent` novo só o caminho da spec e o pedido "sem implementar nem mudar arquivo, liste as dúvidas e as suposições que você faria". Confira cada uma no código e responda na própria spec o que for falta de informação.
3. Releia os comportamentos e os casos de borda procurando regra que quem usa perceberia. Cada uma está no PRD ou em "Espera o usuário".
4. Corte o que não muda uma decisão de quem implementa, e passe o texto pela **technical-writing** e pela **unslop**.

O estado, da spec e de cada fatia, fica só na spec, e não no PRD. Ela nasce `rascunho` e termina assim o seu trabalho. Ela vira `aprovada` quando o usuário diz que sim ou pede para implementá-la.

No relato, diga o que a spec entrega, com a lista das fatias em ordem, porque o usuário as vê aqui pela primeira vez. Diga também o que você decidiu, o que um protótipo mostrou, o que entrou no PRD e o que ainda depende do usuário.
