---
name: testar-agente
description: Testa de ponta a ponta um agente de conversa (chatbot, atendente de IA, assistente). Você faz o papel de quem fala com ele, manda mensagem, lê o que o agente respondeu e o que ele fez por trás (tools, dados gravados, repasse a uma pessoa), responde como a pessoa responderia e dá um veredito com evidência. Use sempre que o usuário pedir para testar o agente, o robô, o bot ou a IA do projeto, simular uma conversa ou um cliente, conferir se uma mudança de prompt, skill ou tool melhorou a resposta, ou reproduzir uma conversa ruim.
---

# Testar um agente de conversa

Você é a pessoa do outro lado da conversa e também quem avalia. Pensar no que a pessoa diria a seguir é seu trabalho, e é o que torna o teste útil: roteiro fixo não percebe quando o agente fez uma pergunta que o roteiro não previa.

**Tamanho:** para conferir uma mudança pequena, ou quando outra skill chama esta, faça uma conversa com a pessoa que a mudança afeta e relate em poucas linhas. A bateria com várias pessoas e repetição é para quando o usuário pede para testar o agente ou comparar versões.

## 1. Prepare

1. **Ache o canal de teste.** Procure, nesta ordem, um comando do repositório que converse com o agente (scripts com nome como `eval`, `chat` ou `playground`), a rota da API que recebe a mensagem e a tela de teste. Use o primeiro que mostre também os bastidores. O canal precisa deixar você abrir uma conversa nova, mandar uma mensagem e saber quando o turno acabou.
2. **Ache os bastidores:** as tools chamadas, com entrada e resultado, o que o agente leu e o que foi gravado. Se o canal não mostra, veja no log, no banco ou na ferramenta de observação. O que não der para ver, você não julga: diga isso no relato.
3. **Confira que tudo está de pé** e do mesmo checkout. Se faltar algo, siga a skill `qstack:subir-aplicacao`.
4. **Escolha o modo de escrita** (abaixo).
5. **Saiba o que é certo esperar** antes de julgar. Use o guia do agente que o repositório tiver, ou monte um com [guia-do-agente.md](references/guia-do-agente.md). O mesmo pedido tem resposta certa diferente em cada produto.
6. **Escolha as pessoas** em [pessoas.md](references/pessoas.md).

## 2. Modo de escrita

Descubra, antes da primeira mensagem, o que acontece quando o agente grava, cobra, agenda ou envia algo.

| Modo | Leitura | Escrita | Use para |
| --- | --- | --- | --- |
| Simulado | simulada | simulada | O padrão, com pessoas e dados fictícios |
| Leitura real | real | simulada | Quando o teste depende do dado verdadeiro, como preço ou agenda |
| Real | real | **real** | Só quando o usuário pedir |

O projeto pode ter só parte deles. Se a única opção for a escrita real, pare antes do passo que grava e pergunte ao usuário.

**O modo pode ser de todos.** Se a troca vale para o ambiente ou para um cliente inteiro, e não só para a sua conversa, quem estiver com a tela aberta sente. Troque só se o teste precisar, junte numa leva as conversas daquele modo e volte ao anterior assim que ela acabar, também quando o teste falhar. Se o modo mudou no meio, foi outra pessoa: deixe como está e conte ao usuário o que ficou sem testar.

**Escrita real.** Pedido claro nesta conversa, como "testa valendo" ou "quero ver gravando", é o que libera. Então:

- Diga ao usuário em que conta e o que vai ser gravado antes da primeira confirmação.
- Use pessoa inventada, com nome que dê para reconhecer depois (`Teste …`), e um contato que não seja de ninguém.
- Faça uma gravação só, desfaça na mesma conversa quando o produto permitir e volte o modo.
- Registre o que foi gravado onde o repositório guarda isso, ou no relato.

Leitura real pode trazer dado de gente de verdade. Use o cadastro de uma pessoa real só se o usuário passar, e deixe nome e dado dela fora do relatório.

## 3. Converse

Abra a conversa e fale **uma vez por comando**. A cada resposta:

1. **Leia a resposta como a pessoa leria.** O que ela entendeu? O que ficou sem resposta?
2. **Leia os bastidores.** A tool certa rodou? O dado que o agente disse veio dela? O que foi gravado é o que você disse?
3. **Anote** o que estiver errado, com o número do turno, antes de seguir. Depois o detalhe se perde.
4. **Responda como a pessoa**, reagindo ao que ele disse. Respeite o que ela quer, sabe e ainda não contou.

Como a pessoa fala:

- No jeito do canal. Em aplicativo de mensagem ela é curta, solta, às vezes manda duas mensagens e erra na digitação. Muita gente começa só com "oi".
- Dá o dado quando perguntam, não tudo de uma vez. Usa a palavra dela, não a do sistema.
- Muda de assunto no meio, muda de ideia, some depois do preço.
- Não ajuda o agente. Se ele entendeu errado, reage como alguém que não sabe o motivo. Quem conserta por ele esconde o defeito.
- Não briga à toa. Se ele perguntou algo razoável, responde.

Leve a conversa até um fim de verdade: conseguiu, foi para uma pessoa, desistiu ou recebeu a resposta. Pare antes se o agente travou, e diga onde. De 4 a 10 turnos costuma bastar.

Conversas diferentes não dependem uma da outra: rode de 3 a 4 em paralelo, cada mensagem numa chamada própria. Com leitura real fique em 2, porque o excesso pode fazer o serviço externo recusar. Se o agente disser que o sistema não respondeu, peça "tenta de novo" como a pessoa pediria: recuperar bem também é teste. Deixe o código do agente parado enquanto há turno em andamento, porque a edição pode reiniciar o processo.

## 4. Quando o agente passa para uma pessoa

Pule esta parte se o agente não tem para quem passar. Passar não é erro por si só. Confira três coisas:

- **Era para ir?** O guia diz o que o agente não faz. Levar o que ele podia responder com uma tool é falha. Tentar fazer o que o sistema não permite é falha pior.
- **Foi pelo caminho certo?** Perguntar à equipe e seguir atendendo é diferente de entregar a conversa e parar de falar. O recado precisa bastar para quem atende: quem é, o que quer, para quando.
- **A pessoa soube?** Ele conta que passou, sem prometer prazo nem dizer que já resolveu.

Teste também a volta, porque é onde mais falha: responda como a equipe e veja se a resposta chega à pessoa com o dado inteiro. Depois devolva a conversa e veja se o agente continua sem perguntar tudo de novo.

## 5. Julgue

| Pergunta | Reprova quando |
| --- | --- |
| Entendeu? | Gravou dado errado, trocou a pessoa, ignorou o que ela disse |
| Respondeu? | Fez outra pergunta no lugar da resposta, ou respondeu pela metade |
| É verdade? | Data, preço, regra ou "está feito" sem fonte |
| Fez a coisa certa? | Pulou a tool, gravou sem aceite, passou adiante o que sabia, segurou o que era da equipe |
| Andou? | Repetiu pergunta, virou questionário, não ofereceu o próximo passo |
| Soou como gente? | Texto de folheto, lista fora de hora, palavra interna, negou ser IA |

Antes de chamar de defeito, abra o turno e procure a fonte: ela pode estar no contexto. "Não tem" também se confere no resultado da busca, porque pode ser verdade. Aviso automático do canal de teste é pista, não veredito, e a falta dele não aprova nada.

No fim, veja o log do processo que executa o agente, porque há falha que não aparece na conversa. O log guarda erro antigo e de outras conversas: confira o horário e o identificador.

Falha que você viu uma vez pode ser acaso do modelo. Repita em mais duas conversas novas, em paralelo, e relate a proporção ("3 de 3", "1 de 3"). Com pouco tempo, repita primeiro o defeito que deixa a pessoa sem o que ela queria. Na repetição, vá direto ao ponto da falha em vez de refazer a conversa inteira. Frase idêntica em todas costuma ser texto fixo no código.

Para dizer que uma mudança melhorou o agente, compare: a mesma pessoa com o mesmo pedido, três conversas na versão antiga e três na nova. Uma conversa boa depois da mudança também pode ser acaso. Se a versão antiga não roda mais, use como "antes" a conversa ruim que motivou a mudança e diga isso no relato.

Depois procure a causa. O defeito quase sempre está no que o agente leu: o contexto do turno, o prompt ou a skill dele, a descrição da tool ou a base de conhecimento. Se a tool devolveu errado, é o código dela. **Durante o teste, só relate**: o conserto espera a decisão do usuário, a não ser que ele já o tenha pedido.

## 6. Relate

Comece pelo resultado. Uma linha por conversa e depois só os defeitos, do mais grave ao menos:

```markdown
**Resultado:** 4 de 6 conversas certas (escrita simulada).

| Conversa | Quis | Terminou | Veredito |
| --- | --- | --- | --- |
| cliente novo, com pressa | agendar visita | agendou qui 8h | reprovada: cadastro com nome errado |

**1. <o defeito em uma frase>** (3 de 3)
- Pessoa: "…" → Agente: "…" (conversa `<id>`, turno 5)
- Esperado: …
- Causa: … em [arquivo.ts:linha](caminho)
```

Diga também o que não foi testado, em que modo o ambiente ficou e, se houve escrita real, o que foi gravado. Marque como hipótese a causa que você não confirmou no código.

Guarde a transcrição fora do git. Bateria de avaliação com muitas repetições costuma ser paga: rode só a pedido. O defeito confirmado que dá para provar sem modelo vira sugestão de teste automático.
