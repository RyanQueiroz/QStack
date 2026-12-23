# Exemplo de spec

Caso inventado, uma loja online, para mostrar a densidade. Os caminhos e os comandos não existem no repositório.

---

# Spec: aviso de entrega atrasada

PRD: `docs/prd/avisos.md`, fatia 2 · Área: pedidos (a leitura) e notificações (o envio) · Estado: aprovada
Conferida no código em 2026-01-15, commit abc1234

## Objetivo

Quando a transportadora adia uma entrega, quem comprou recebe uma mensagem com o pedido, a data nova e o caminho para cancelar.

## Contexto que o código não conta

- A transportadora costuma adiar na manhã do próprio dia. Um aviso que chega depois do horário da entrega é pior que nenhum.
- Ela não avisa o adiamento. Ele aparece na consulta de rastreio, que roda a cada 15 minutos.

## Comportamento esperado

- Dado um pedido a caminho, quando a consulta mostra uma data maior que a anterior, então quem comprou recebe um aviso com o número do pedido e a data nova.
- Dado que a pessoa abre o link do aviso, então ela vê o pedido com a opção de cancelar de sempre.

## Casos de borda

| Caso | Resultado |
| --- | --- |
| O pedido já foi entregue | Nenhum aviso |
| A consulta voltou sem data | Nenhum aviso: falta de data não é atraso |
| Dois pedidos da mesma pessoa atrasam juntos | Uma mensagem, com os dois números |
| Duas consultas seguidas mostram a mesma data nova | Um aviso |
| A pessoa desligou as notificações | Nenhum envio, e o atraso aparece na tela do pedido |

## Desenho

- `mudancasDoRastreio` passa a devolver também os adiamentos: `{ pedidoId, dataAnterior, dataNova }`. Pedidos é dono das datas.
- Notificações recebe a lista, junta por pessoa e envia. É dona de quem já foi avisado.

Descartado: gravar `avisadoEm` no pedido, porque pedidos passaria a conhecer cada tipo de aviso que existir.

## Restrições

- O envio passa pela fila que já existe, porque o serviço de e-mail recusa mais de dez chamadas por segundo.
- A chave do envio é o pedido e a data nova. Com a chave na consulta, cada ciclo mandaria outro aviso.

## Segurança

O aviso lê só o pedido de quem vai receber. O texto da transportadora entra na mensagem como dado, sem HTML.

## Fora do escopo

- Escolher outra transportadora pela pessoa.

## Por onde começar

- `src/pedidos/rastreio.ts` (`mudancasDoRastreio`): já separa a entrega sem data da adiada.

## Pronto quando

- [ ] Teste: cada linha da tabela de casos de borda, em `entrega-atrasada.test.ts`
- [ ] Teste: outra pessoa com pedido na mesma rota não recebe nada
- [ ] `npm test -- entrega-atrasada` passa
- [ ] `npm run typecheck` e `npm run lint` passam
- [ ] Com o sistema rodando e uma entrega adiada no rastreio de teste, chega um aviso, e o link dele abre o pedido com a opção de cancelar
