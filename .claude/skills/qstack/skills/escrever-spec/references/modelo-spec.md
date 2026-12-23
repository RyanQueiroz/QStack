# Spec: <fatia>

PRD: <caminho do PRD, ou "sem PRD">, fatia <n> · Área: <parte do sistema que muda> · Estado: rascunho | aprovada | em andamento | pronta
Conferida no código em AAAA-MM-DD, commit <hash>

## Objetivo

<O comportamento que passa a existir, em uma ou duas frases.>

## Contexto que o código não conta

- <decisão, regra de negócio, fato de um serviço externo ou medição, com motivo e data>

## Comportamento esperado

- Dado <estado>, quando <ação>, então <resultado>.

## Casos de borda

| Caso | Resultado |
| --- | --- |
| <caso> | <resultado> |

## Desenho

<Os tipos, contratos e fronteiras que ficam valendo, e quem é dono de cada dado.>

Descartado: <a outra forma>, porque <motivo>.

## Restrições

- <restrição>, porque <motivo>.

## Segurança

<Quem passa a ler ou gravar o quê, e onde fica a trava. Ou: "não muda quem lê nem quem grava".>

## Fora do escopo

- <item>

## Por onde começar

- `<caminho>` (`<símbolo>`): <por que importa>

## Pronto quando

- [ ] <teste que prova o comportamento, com o nome do arquivo>: `<comando>`
- [ ] `<comando de tipos>` e `<comando de lint>` do repositório passam
- [ ] <o comportamento visto com o sistema rodando: na tela, na resposta da API, no dado gravado ou na saída do comando>
