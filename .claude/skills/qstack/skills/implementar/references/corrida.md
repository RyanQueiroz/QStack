# A corrida do PRD inteiro

## O andamento

A conversa vai ser resumida no caminho, e outra sessão pode continuar o trabalho. Por isso o `andamento.md`, na pasta da spec, vale mais que a sua lembrança.

```markdown
# Andamento: <tema>

Branch: <nome> · Começou no commit <hash> · Agora: fatia <n>, <o que está fazendo e o próximo passo>
O usuário respondeu: <o que decidiu e o que deixou gastar ou ocupar, com a data>
Já falhava antes: <erro de tipos, lint ou teste que não é desta mudança, ou "nada">

| Fatia | Estado | Prova |
| --- | --- | --- |
| 1 | pronta | 42 testes passaram, tela conferida |
| 2 | bloqueada | |

## Decidi no caminho
- Fatia 1: <decisão> · <motivo>

## Espera o usuário
- Fatia 2: <pergunta ou teste que só ele faz> · recomendação: <qual>

## Aprendi
- <fato que a próxima fatia precisa saber e o código não conta>
```

Quando a pasta está no git, ele vai no mesmo commit da fatia. O hash fica de fora, porque ainda não existe nessa hora: o `git log` acha o commit por `Fatia <n>`.

## Manter a corrida viva

O `/goal` mantém o Claude Code trabalhando até uma condição ser cumprida, e é o usuário quem digita. Entregue a linha depois que ele responder às perguntas do começo, porque ligada antes ela empurra o trabalho sem a resposta. Quem confere a condição lê apenas a conversa, sem abrir arquivo, e é por isso que a tabela vai na resposta.

```text
/goal Siga a skill qstack:implementar para o tema <tema>, até a última tabela de andamento mostrar toda fatia como pronta ou bloqueada, a revisão do fim ter acontecido e o link do PR rascunho, ou o nome do branch enviado se não há onde abrir PR, estar na conversa. Fatia pronta sem prova na tabela não conta.
```

Sem o `/goal`, a corrida segue do mesmo jeito. Ele só religa a sessão que parou antes da hora.

## Retomar

Leia de novo o [q-mode](../../q-mode/SKILL.md) e [o que muda nele aqui](../../../docs/harness/qstack.md), porque o resumo da conversa não guarda as regras. Depois leia o `andamento.md`, a spec e o `git log` do branch. Se eles discordam, vale o que o código e os testes mostram. Rode a prova da última fatia pronta antes de seguir, porque fatia quebrada embaixo estraga as de cima. Continue do que está em "Agora".
