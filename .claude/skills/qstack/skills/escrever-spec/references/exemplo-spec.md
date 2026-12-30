# Exemplo de spec

Caso inventado, uma loja online, para mostrar a densidade. O exemplo traz uma fatia só, e a spec de verdade traz todas. Os caminhos e os comandos não existem no repositório.

---

# Spec: avisos de entrega

PRD: `docs/prd/avisos.md` · Estado: aprovada
Conferida no código em 2026-01-15, commit abc1234

**Objetivo:** quem comprou fica sabendo do atraso antes de precisar perguntar, que é o motivo de um terço das mensagens ao atendimento.

**Fora do escopo:** trocar de transportadora e avisar entrega adiantada.

## Desenho

- `mudancasDoRastreio` passa a devolver também os adiamentos: `{ pedidoId, dataAnterior, dataNova }`. Pedidos é dono das datas.
- Notificações junta por pessoa e envia. É dona de quem já foi avisado, com a chave pedido + data nova.
- O envio passa pela fila que já existe, porque o serviço de e-mail recusa mais de dez chamadas por segundo.

Descartado: gravar `avisadoEm` no pedido, porque pedidos passaria a conhecer cada tipo de aviso que existir.

## Fatia 2: quem comprou fica sabendo que a entrega atrasou

Depende de: nada · Estado: a fazer

Quando o rastreio mostra uma data maior que a anterior, a pessoa recebe o aviso descrito em "O aviso de atraso", no PRD. O link abre o pedido.

- A consulta voltou sem data → nenhum aviso, porque falta de data não é atraso.
- Dois pedidos da mesma pessoa atrasam juntos → uma mensagem, com os dois números.
- Duas consultas seguidas mostram a mesma data nova → um aviso. A consulta roda a cada 15 minutos.

**Começar por:** `src/pedidos/rastreio.ts` (`mudancasDoRastreio`)

**Risco:** o aviso ir para a pessoa errada.

- [ ] **Pronto quando** uma entrega é adiada, chega um aviso, e o link abre o pedido
