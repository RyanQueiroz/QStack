---
name: implementar-spec
description: Implementa uma spec do código ao PR, com teste, prova de cada critério e revisão contra a spec. Use quando o usuário pedir para implementar, executar ou continuar uma spec, uma fatia, um brief ou um arquivo de spec, e quando ele apontar para um PRD e pedir para fazer a próxima fatia.
argument-hint: "[tema/fatia]"
---

# Implementar uma spec

O trabalho termina quando cada item de "Pronto quando" tem prova e a mudança está num PR, ou quando algo que só o usuário resolve impede o resto.

## Achar a spec

Procure onde o repositório guarda spec; o padrão é `docs/specs/`. Se a pasta não aparece no worktree, ela pode estar fora do git, só no checkout principal:

```bash
ls "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs"
```

Leia a spec inteira e a parte do PRD que ela cita. Se o pedido aponta só para o PRD, a fatia da vez é a primeira sem estar pronta e sem dependência aberta. Se ela não tem spec, escreva com a skill `qstack:escrever-spec` e mostre ao usuário antes de implementar.

Plano, PRD ou spec arquivado ou encerrado é histórico: serve de contexto, não de instrução.

## Antes de mudar código

A spec foi conferida num commit antigo. Veja o que mudou nos arquivos de "Por onde começar" e confirme que o comportamento de hoje ainda é o que ela descreve.

- **Diferença pequena,** como um símbolo renomeado: siga e corrija a spec.
- **Diferença que muda o desenho:** pare e mostre ao usuário o que a spec diz e o que o código faz.

Trabalhe num branch a partir do branch de integração, aquele para onde vão os PRs de tarefa (a skill `qstack:abrir-pr` diz como achar), num worktree próprio se houver outra sessão aberta. Marque a spec como `em andamento`.

## Implementar

- Comece pelo teste que mostra a falta do comportamento. Ele falha antes e passa depois, e é isso que faz dele uma prova.
- Deixe os testes que já existem com a mesma força. Um deles muda quando a spec muda o comportamento que ele cobre; mudar só para passar tira a prova.
- Mude o que o comportamento pede. O que você notar fora do escopo vai para o relato, porque misturar no mesmo PR esconde a mudança que importa.
- Decisão técnica reversível é sua: siga o padrão do código vizinho e registre a escolha no relato.
- Ao provar um item de "Pronto quando", marque-o na spec com o comando e o resultado. Quem retomar o trabalho continua do primeiro item sem marca.

## Quando parar e perguntar

Pare só no que o usuário precisa decidir, e siga com as partes que não dependem da resposta:

- apagar ou mover dado, ou migrar um banco que outras pessoas ou outros branches usam;
- escrever em conta real de um serviço externo ou enviar mensagem a uma pessoa;
- passar a gastar mais: serviço pago novo, cota ou limite maior;
- contrariar uma decisão do PRD ou da spec;
- seguir numa checagem que continua falhando depois de três tentativas de correção, porque nessa altura o caminho costuma estar errado.

## Revisar

Com o código pronto e os testes passando, peça a revisão a quem não escreveu o código, num contexto novo: um subagente ou a skill de revisão que a sessão tiver. Entregue o caminho da spec e o diff, e peça só o que está errado, falta ou abre risco, com arquivo, linha e o cenário em que falha. Estilo fica fora, porque o lint já cuida dele.

Confira cada achado no código antes de corrigir. Um achado sem cenário concreto não pede mudança. Uma rodada basta. Se a correção mudou o desenho, peça uma segunda, só sobre o que mudou, e pare nela: revisão sem limite sempre acha mais um detalhe.

## Fechar

1. Rode os comandos de "Pronto quando" depois da última mudança. Prova anterior a uma edição não vale mais.
2. Marque a spec como `pronta` e atualize a linha da fatia no PRD. Quando todas as fatias de um tema estiverem prontas, mova as specs dele para o arquivo do repositório, ou `docs/arquivo/specs/<tema>/` se não houver um, para que ninguém siga uma instrução vencida. Isso vem antes do PR para a mudança ir junto, quando a spec está no git, e o link da descrição já apontar para o lugar final.
3. Abra o PR com a skill `qstack:abrir-pr`. A descrição se sustenta sozinha: conte o comportamento. Se a spec está no git, inclua o link; se está fora, não cite o arquivo nem cole o texto dele.

No relato, diga primeiro o que a pessoa passa a conseguir fazer. Depois traga a prova de cada item, o que você decidiu, o que ficou de fora e o que espera o usuário. Item sem prova aparece como não provado, com o motivo.
