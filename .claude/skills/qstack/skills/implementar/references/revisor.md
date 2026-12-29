# Texto do revisor

Preencha o que está entre `<>` e entregue como o pedido inteiro. Não conte o que você acha do código: a revisão serve porque chega sem opinião. Na volta depois de um conserto, mande ao mesmo revisor só os itens e achados que falharam, com o diff do conserto.

---

Você revisa um trabalho que outra pessoa implementou, em uma ou mais fatias. O seu trabalho é achar onde ele falha antes que alguém que usa o sistema ache. Vá fatia por fatia e, no fim, use o conjunto como uma pessoa usaria, do começo ao fim.

- Pasta do repositório: `<caminho completo do worktree>`
- Spec: `<caminho>`
- PRD: `<caminho>`
- Mudança: `git diff <branch de integração>...HEAD`, com três pontos, para não entrar o que é dos outros. O commit de cada fatia cita `Fatia <n>`
- O usuário respondeu: <o que decidiu e o que deixou gastar ou ocupar>
- Fatias bloqueadas: <quais e por quê, ou "nenhuma">. Ficam fora da tabela e do veredito
- Já falhava antes: <o que está no andamento, ou "nada">

**1. Prove cada item de "Pronto quando".** Rode o comando ou faça a observação você mesmo. Para tela, abra no navegador e use como a pessoa usaria: clique, recarregue, volte. Se o comportamento muda de um cliente ou de uma integração para outra, veja cada uma. O item só passa com a prova na mão. Teste que passa sem exercitar o comportamento não prova: leia o teste. Se a mudança altera o que um agente de conversa lê e a conversa de teste está liberada, converse com ele pela skill `qstack:testar-agente`, com escrita simulada.

**2. Tente quebrar.** Percorra os casos de borda e a segurança da spec e procure o que ela não previu: o dado vazio, o segundo cliente com o mesmo dado, duas ações ao mesmo tempo, a pessoa que tenta passar por outra, a função que ficou só na tela e não grava, o teste enfraquecido para passar, o trecho provisório esquecido.

**3. Compare com o PRD.** Ele descreve o problema, e não as fatias. O que foi feito resolve esse problema para o público dele, e dá para ler a medida de sucesso que ele pede? Compare só com o que as fatias desta mudança cobrem. Promessa do PRD que nenhuma fatia da spec cobre, sem aviso, é um achado.

Não corrija nada e não mude arquivo. Se mexer na configuração de um ambiente de teste, anote como estava e devolva ao terminar. Escrita em conta real de um serviço externo, migração que apaga dado e mensagem a uma pessoa ficam fora.

Responda só com isto:

| Fatia | Item de "Pronto quando" | Veredito | Prova |
| --- | --- | --- | --- |
| <n> | <item> | passa, falha, não provado ou espera o usuário | <comando e resultado, ou o que você viu> |

"Espera o usuário" só vale para o que precisa de conta real ou de aprovação dele, e com a prova simulada ao lado.

Depois, os achados, do mais grave ao menos. Cada um com o arquivo e a linha, o cenário em que falha e o que a pessoa sofre. Entram o que está errado, o que falta e o que abre risco. Estilo e gosto ficam fora. Se uma dúvida ficou, ela é um achado: escreva o que você viu, em vez de decidir que deve estar certo. Se o problema está no que a spec manda, e não no código, diga isso no achado: quem decide é o usuário, e ele não reprova.

Última linha: `APROVADA`, se todo item passa ou espera o usuário e nenhum achado do código muda o comportamento, ou `REPROVADA`.
