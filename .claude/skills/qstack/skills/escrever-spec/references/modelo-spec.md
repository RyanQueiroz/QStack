# Spec: <tema>

PRD: <caminho do PRD, ou "sem PRD"> · Estado: rascunho | aprovada | em andamento | pronta
Conferida no código em AAAA-MM-DD, commit <hash>

## Vale para todas as fatias

- <decisão, restrição, regra de segurança ou fato de um serviço externo que o código não conta, com o motivo>

Medida de sucesso: <a do PRD, e de onde sai o número. Tire a linha se o PRD não traz nenhuma.>

<A ordem em que as fatias serão feitas, só quando não é a da numeração, e por quê.>

## Desenho

<Os tipos, contratos e fronteiras que ficam valendo, e quem é dono de cada dado.>

Descartado: <a outra forma>, porque <motivo>.

## Fatia <n>: <o que a pessoa passa a conseguir>

Área: <parte do sistema que muda> · Depende de: <nada ou #n> · Estado: a fazer | em andamento | bloqueada | pronta

**Comportamento**

- Dado <estado>, quando <ação>, então <resultado>.

**Casos de borda**

| Caso | Resultado |
| --- | --- |
| <caso> | <resultado> |

**Contexto e restrições**

- <fato ou restrição só desta fatia>, porque <motivo>.
- Protótipo: <o que rodou e o que mostrou>. <Tire a linha se não houve.>

**Segurança:** <quem passa a ler ou gravar o quê, e onde fica a trava. Ou: "não muda quem lê nem quem grava".>

**Fora do escopo:** <o que alguém poderia achar que entra>

**Por onde começar:** `<caminho>` (`<símbolo>`): <por que importa>

**Pronto quando**

- [ ] <teste que prova o comportamento, com o nome do arquivo>: `<comando>`
- [ ] <o comportamento visto com o sistema rodando: na tela, na resposta da API, no dado gravado ou na saída do comando>
- [ ] <só quando mexe com velocidade ou volume: a métrica, o número de hoje e o que reprova>: `<comando que mede>`

**Espera o usuário:** <conta real, aprovação ou pergunta sem resposta, com a recomendação. Tire a linha se não houver.>
