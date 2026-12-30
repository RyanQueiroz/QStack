---
name: implementar
description: Implementa a spec de um PRD, do código ao PR rascunho. Faz o PRD inteiro sem parar entre as fatias, ou uma fatia só. Use quando o usuário pedir para implementar, automatizar, continuar ou retomar um PRD, uma spec, um brief ou uma fatia.
argument-hint: "[tema] ou [tema/fatia]"
---

# Implementar

O pedido diz o tamanho: `tema` é o PRD inteiro, uma fatia depois da outra nesta sessão, e `tema/fatia` é uma só. "A próxima" é a primeira que não está pronta e cujas dependências estão.

O trabalho acaba com cada fatia pedida pronta ou bloqueada e o PR rascunho aberto. O usuário já decidiu no PRD e na spec, e volta para revisar o PR. Fatia fechada e conversa resumida não são motivo para parar.

## Antes de começar

O padrão é `docs/prd/<tema>.md` e `docs/specs/<tema>/`. Se a pasta não aparece no worktree, ela pode estar fora do git, só no checkout principal:

```bash
ls "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs"
```

Leia o PRD, a spec e o código que a primeira fatia toca. Sem spec, uma mudança que cabe numa fatia só você implementa direto do pedido. A maior passa antes pela `qstack:escrever-spec`.

Trabalhe num branch próprio, a partir do branch de integração atualizado, num worktree que nenhuma outra sessão usa. Se a spec está no git e ainda não chegou lá, leve-a no primeiro commit.

Pergunte numa mensagem só o que falta para ir até o fim, com a sua recomendação: a aprovação da spec que o usuário não viu, a fatia da qual a pedida depende e o que gasta dinheiro ou ocupa o que outra sessão usa. Spec que ele mandou implementar está aprovada. Se não falta nada, comece.

**Para retomar,** leia a spec e o `git log` do branch. O estado de cada fatia está na spec. Se há um `andamento.md` na pasta, ele é de uma versão antiga desta skill: leia e continue de onde ele parou, com o ritmo daqui.

## Cada fatia

Escreva o código você mesmo, uma fatia por vez, na ordem da spec. Outro agente escrevendo não melhora o resultado, e ele começa relendo o que você já sabe. Abra um só para trabalho grande que não depende do seu e pode andar ao mesmo tempo, num worktree separado, ou para uma busca que encheria a conversa.

- **A spec diz aonde chegar.** O caminho é seu: siga o código vizinho e faça a menor mudança que entrega o comportamento, sem opção, camada ou arquivo que ninguém pediu. O que você notar fora do escopo vai para o relato.
- **A spec foi conferida num commit antigo.** Símbolo renomeado se corrige nela. O que contradiz uma decisão ou o desenho trava a fatia.
- **"Pronto quando" é o contrato com o usuário.** Se parece errado, vira pergunta, e não algo mais fácil.

### Quanto testar

- **Em cada fatia,** veja o "Pronto quando" funcionando uma vez, como a pessoa usaria (`qstack:subir-aplicacao` para tela, `qstack:testar-agente` para conversa). Suba a aplicação uma vez e deixe de pé. Se a área já tem testes, rode só os dela.
- **Teste novo** é um por fatia, do caminho principal, quando o repositório já testa aquela área. A fatia com "Risco" leva sempre um que cobre o que não pode acontecer.
- **No fim de tudo,** rode a suíte, os tipos e o lint, uma vez.

Mais que isso, só se a spec ou o usuário pedir: medir velocidade, comparar com a versão antiga, quebrar o código para testar o teste, testar cada caso da lista ou repetir o que já passou.

Teste que já existe só muda quando a spec muda o comportamento que ele cobre.

### Feche

Um commit que cita `Fatia <n>`, no padrão de mensagem do repositório, com a fatia marcada como pronta na spec e o "Pronto quando" marcado. Envie o branch, conte em uma ou duas frases o que passou a funcionar e comece a próxima na mesma resposta. Decisão que a próxima fatia ou o usuário precisa saber entra na spec, em "Decidido no caminho".

## O que espera o usuário

Chamar esta skill autoriza o commit, o envio do branch e o PR rascunho para o branch de integração. Decisão técnica que se desfaz é sua. Esperam o usuário:

- o merge, o CI que alguém dispara à mão e a avaliação paga;
- escrever em conta real de um serviço externo ou mandar mensagem a uma pessoa;
- apagar dado, mover dado sem que a spec mande, e migrar um banco que outras pessoas ou outros branches usam;
- passar a gastar mais, como serviço pago novo ou limite maior;
- contrariar uma decisão do PRD ou da spec, inclusive o desenho.

Enquanto uma espera, siga com o que não depende dela. Registre a pergunta e a sua recomendação em "Espera o usuário", na fatia.

A fatia trava quando depende dele para ser construída ou quando continua falhando depois de três caminhos diferentes. Tire do branch o código que não funciona, guarde em `<branch>-fatia-<n>` e siga para a próxima que não depende dela.

## No fim

Releia o diff e corte o excesso. Não abra outro agente para revisar. Se há fatia com "Risco", sugira no relato que o usuário rode `/code-review` antes do merge.

## Entregar

Abra um PR rascunho, com todas as fatias, pela `qstack:abrir-pr`. Se a spec está fora do git, não cite o arquivo nem cole o texto dele. Com a última fatia pronta, marque a spec como `pronta`.

No relato, diga primeiro o que a pessoa passa a conseguir fazer. Depois o link do PR, o que você viu funcionando, o que você decidiu, o que o usuário precisa testar e as perguntas em aberto, com a recomendação. Diga também o que você não testou.
