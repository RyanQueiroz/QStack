---
name: battle-royale
description: Põe Fable 5.2, Opus 5.6 e Sonnet 5.6 para resolver a mesma tarefa em paralelo, escolhe a melhor versão como base e enxerta nela o que as outras têm de bom. Use quando o usuário pedir battle royale ou quiser comparar várias tentativas, e quando qstack:escrever-spec ou qstack:architect mandar.
argument-hint: "[tarefa]"
---

# Battle royale

Uma tentativa só prende o resultado à primeira forma que o modelo imaginou. A battle-royale faz três, compara e junta. Ela custa três execuções e um juiz, então serve para o que é caro refazer: um desenho, um contrato, um código difícil.

## 1. Enquadre

Todos recebem o mesmo pedido, então o pedido é o contrato.

1. Diga o que cada candidato entrega.
2. Escreva de 3 a 6 critérios que dizem, com sim ou não, se o resultado é bom *nesta* tarefa. O que é requisito, como não quebrar quem já usa, vai também no pedido. O que só serve para desempatar fica fora dele, para ninguém escrever só para agradar ao critério.
3. Junte o contexto que os três precisam ler: caminhos de arquivo, decisões já tomadas e limites. Passe caminhos absolutos, porque um candidato pode rodar em outra pasta.
4. Dê a cada um o seu lugar de gravação, para ninguém escrever por cima do outro. Documento vai em `candidato-1`, `candidato-2` e `candidato-3`, dentro de uma pasta de `mktemp -d`. Código vai num worktree próprio, com `isolation: "worktree"` na chamada.

## 2. Solte os três

Chame os três com a tool `Agent`, na mesma mensagem:

| `subagent_type` | Modelo | `effort` |
| --- | --- | --- |
| `qstack:battle-royale-fable` | Fable 5.2 | `${CLAUDE_EFFORT}` |
| `qstack:battle-royale-opus` | Opus 5.6 | `${CLAUDE_EFFORT}` |
| `qstack:battle-royale-sonnet` | Sonnet 5.6 | `${CLAUDE_EFFORT}` |

- **Os modelos** são escolha do dono do QStack: modelos diferentes erram em lugares diferentes. A versão está fixa em cada agente, e o campo `model` da chamada passaria por cima dela, então deixe-o de fora.
- **O `effort`** é o desta sessão, igual para os três. Ele vai escrito em cada chamada porque um subagente em outro modelo não herda o nível da sessão.

Cada um recebe a tarefa, o contexto e o seu lugar de gravação. Peça o resultado e uma `justificativa.md` curta, com as alternativas que ele considerou e por que as descartou, sem dizer que modelo é.

Espere os três terminarem. Se um falhar ou o modelo não estiver disponível, siga com dois e conte no relato. Com menos de dois não há comparação: se a tarefa é um desenho, siga com a `qstack:architect`; se é outra, avise o usuário.

## 3. Chame o juiz

Se os três chegaram à mesma forma, o sinal é forte: fique com ela e vá direto para a prova.

Se não, chame o juiz: `qstack:battle-royale-opus`, numa chamada nova e no mesmo `effort`. O juiz é o Opus 5.6 por escolha do dono do QStack.

Ele recebe a tarefa, os critérios e os caminhos, só para leitura. Responde a cada critério para cada candidato, com o trecho que prova, e recomenda uma base. Chame os candidatos pelo número e deixe o modelo de fora, porque um modelo tende a preferir o que ele mesmo escreveu.

## 4. Escolha a base

Enquanto o juiz trabalha, leia cada candidato até o fim e responda aos mesmos critérios, um por um. A impressão geral engana.

Se você e o juiz escolheram a mesma base, está confirmado. Se não, um dos dois tem viés ou o critério ficou ambíguo: releia as duas justificativas e decida pelo trecho que prova.

Prefira a base que outra pessoa consegue estender sem quebrar nada. No empate, vence a fronteira mais limpa ou a interface menor.

## 5. Enxerte

Volte a cada candidato que perdeu e procure o que vale trazer, em geral uma ou duas coisas. Reescreva a base como se a ideia estivesse ali desde o começo, porque pedaço colado deixa duas lógicas no mesmo resultado.

Respostas diferentes para o mesmo problema são o esperado. Se os candidatos resolveram problemas diferentes, o pedido estava vago: refaça o enquadramento e rode de novo, uma vez. Se acontecer outra vez, a decisão é do usuário: mostre os caminhos, com a sua recomendação.

## 6. Prove

Confira o resultado na coisa real: rode o código, ou leve cada caso de borda pelo desenho até o fim. Se aparecer um problema que um candidato já resolvia, volte ao enxerto. Se nenhum viu, corrija aqui e conte no relato.

## Entrega

Um resultado só, com uma nota curta: a base e o motivo, o que o juiz disse, cada enxerto e de qual modelo veio, o que foi rejeitado, quem faltou e a prova. Depois de levar o resultado para o lugar dele, apague os worktrees que a battle-royale criou.
