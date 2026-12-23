# Guia do agente: o que é certo esperar

Sem isto, você julga pelo que parece bom, e não pelo que este produto permite. Monte o guia a partir do repositório, não da conversa com o agente: o que ele diz que faz é o que está em teste.

## De onde tirar

- **As tools:** nome, descrição, o que exigem e o que gravam. A lista delas é o limite do que o agente faz sozinho.
- **O prompt e as skills dele:** as regras, o tom, quando passar para uma pessoa.
- **A configuração:** o que cada cliente ou ambiente liga e desliga. Antes de reprovar um repasse, veja se a operação está ligada.
- **A base de conhecimento:** o que está publicado e ao alcance da conversa. Busca vazia não prova que o conteúdo não existe.
- **O serviço externo:** o que ele não informa ou não permite, mesmo que a pessoa peça.

O guia está pronto quando cada tool aparece em alguma linha e cada pedido comum tem um destino: o agente resolve, vai para uma pessoa ou não é atendido. O que o repositório não responde, pergunte ao usuário.

## Modelo

```markdown
# <Agente>: o que é certo esperar

<Uma ou duas frases: o que ele faz sozinho e quando passar adiante é o acerto.>

## O que o agente faz sozinho

| Quem | Pedido | Tools |
| --- | --- | --- |
| <tipo de pessoa> | <pedido> | `<tool>` |

<Os dados que cada operação exige. Pedir esses dados não é questionário. Pedi-los antes de responder o que a pessoa perguntou é.>

## O que vai para uma pessoa, e está certo

- <pedido>, porque <motivo>

## Reprova

- <o erro próprio deste produto, como dizer que fez o que o sistema não permite>

## Conversas que valem a pena

1. <pessoa, o que quer e o ponto que põe à prova>
```

Se o guia ficou bom, ofereça ao usuário salvá-lo no repositório, para o próximo teste partir dele.
