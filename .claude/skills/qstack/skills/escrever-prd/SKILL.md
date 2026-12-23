---
name: escrever-prd
description: Constrói ou revisa um PRD com o usuário, em rodadas de perguntas com recomendação, e registra as decisões. Use quando ele pedir PRD, quiser explorar ou planejar uma funcionalidade ou produto, ou trouxer uma ideia ainda vaga. Para detalhar o que já está decidido, use qstack:escrever-spec.
argument-hint: "[tema ou ideia]"
---

# Construir um PRD com o usuário

O usuário chega com uma ideia, muitas vezes pela metade. Ele quer sair com um PRD em que acredita e entendendo mais do assunto do que quando entrou. O documento é o registro dessa conversa: um PRD escrito sem ela só devolve o pedido dele com mais palavras.

O PRD responde por que fazer, para quem e o que é sucesso. O como fica na spec.

## 1. Estude antes da primeira pergunta

Pergunta que o repositório responde gasta a paciência de quem decide. Antes de falar, descubra:

- **o que já existe:** o código que o tema toca, a arquitetura e os dados disponíveis. Documento arquivado ou encerrado conta como era antes;
- **o que já foi decidido:** PRD do mesmo tema ou vizinho. Se houver um do mesmo tema, a conversa atualiza esse;
- **como outros resolvem:** produtos parecidos, o que os serviços externos envolvidos permitem, erros conhecidos. Pesquise na web quando o assunto vai além do repositório, e guarde a fonte.

## 2. Abra com o que você entendeu e com ideias

A primeira resposta traz, nesta conversa e em linguagem simples:

- **o que você entendeu do pedido,** em duas ou três frases, com o problema que parece estar por trás dele;
- **o que você descobriu** que muda a conversa: algo que já existe pronto, um limite de um serviço externo, um número medido;
- **dois ou três caminhos realmente diferentes,** cada um com o que a pessoa ganha, o custo e o risco. Inclua o menor que já resolveria e, se houver, um que o usuário não pediu e que talvez valha mais. Diga qual você escolheria e por quê;
- **a primeira rodada de perguntas.**

Ideia sua aparece como ideia, e fato de fora aparece com a fonte. O usuário precisa saber o que é opinião.

## 3. Pergunte em rodadas

As decisões dependem umas das outras. Em cada rodada, pergunte as que já dá para responder e deixe para a próxima as que dependem delas. Quatro ou cinco por rodada é o que se responde bem de uma vez. Comece pelo que mais muda o desenho: para quem é, qual dor resolve, o que é sucesso.

Cada pergunta é numerada e traz:

- **o que está em jogo,** numa frase. Se a decisão pede um conceito que ele talvez não conheça, explique com um exemplo do dia a dia de quem usa o produto antes de perguntar;
- **as opções,** com a consequência de cada uma;
- **a sua recomendação e o motivo,** escrita de modo que um "sim" a aceite.

A rodada é lida na tela, muitas vezes no celular, e respondida item por item. Por isso, cada parte fica no seu bloco, com uma linha em branco entre eles, porque quebra de linha simples some ao renderizar:

```markdown
### 1. <a pergunta, em uma frase curta>

<O que está em jogo, em uma ou duas frases, com um exemplo do dia a dia de quem usa o produto.>

- **a)** <opção e consequência>
- **b)** <opção e consequência>

**Recomendo b:** <motivo, em uma frase>.
```

Opção nunca divide a linha com outra opção. Pergunta de sim ou não dispensa a lista e fica com o contexto e a recomendação.

Veja uma rodada em [references/exemplo-rodada.md](references/exemplo-rodada.md). Termine a mensagem nas perguntas e espere a resposta. O usuário pode responder curto, como "1 sim, 2 b, 3 não sei".

O que é fato, você procura. O que é decisão, ele toma. "Não sei" é resposta: explique melhor, sugira o jeito mais barato de descobrir ou registre em "Perguntas abertas". "Decide você" também é: siga a sua recomendação e marque a decisão como proposta sua.

## 4. Desafie o que ficou frouxo

Concordar com tudo não ajuda quem vai gastar semanas construindo. A cada resposta, procure:

- **a palavra que quer dizer duas coisas.** "Cliente" é a empresa que contrata ou a pessoa que usa? Proponha um termo só e use-o dali em diante;
- **o caso que quebra a regra.** Invente uma situação concreta: duas pessoas na mesma conta, o cliente que cancelou ontem, o plano sem aquela função, o serviço externo fora do ar;
- **a contradição** com o código, com outro PRD ou com o que ele disse antes. Mostre as duas coisas e pergunte qual vale;
- **a solução no lugar do problema.** Se ele pede uma tela, pergunte o que a pessoa faria com ela;
- **o que ninguém vai usar.** Se não há dor nem número por trás de uma parte, diga isso e sugira cortar.

Discorde com o motivo e uma alternativa. Se ele mantiver a escolha, registre com o motivo dele e siga em frente.

## 5. Registre enquanto conversa

Crie o rascunho quando as primeiras decisões fecharem, a partir de [references/modelo-prd.md](references/modelo-prd.md), e atualize-o a cada rodada. Assim nada se perde se a sessão cair, e ele vê o documento tomar forma. Ao abrir cada rodada seguinte, conte em poucas linhas o que ficou decidido.

É um arquivo por tema, no lugar onde o repositório já guarda PRD. Sem lugar definido, use `docs/prd/<tema>.md` e pergunte ao usuário, uma vez, se a pasta entra no git ou fica só na máquina.

Se `git check-ignore docs/prd/x.md` responder, a pasta está fora do git e só existe no checkout principal. A partir de qualquer worktree, ela é:

```bash
echo "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/prd"
```

Documento fora do git é privado: o conteúdo dele também fica fora de issue, PR e commit.

Ao escrever:

- **Decisão vem com o motivo.** É ele que permite a quem implementa acertar um caso que o texto não previu.
- **O que é proposta sua fica marcado** até o usuário confirmar.
- **Número tem data e origem.** Sem medição, escreva "ainda não medido".
- **Fatia é vertical:** ao terminar, alguém vê um comportamento novo funcionando. Diga a área do sistema que cada uma toca, com os nomes que o repositório usa.
- **Tamanho de uma a três páginas.** Rota, coluna, nome de arquivo e caso de teste vão para a spec.
- **Nada sobre modelo, esforço ou jeito de o agente trabalhar.** Isso é escolha de quem abre a sessão.

## 6. Feche

A conversa acaba quando nenhuma decisão que muda o desenho está em aberto ou assumida em silêncio, ou quando o usuário disser que basta. Nesse caso, o que faltou vai para "Perguntas abertas".

Mostre o resumo do que foi combinado: o problema, o que será feito, o que ficou fora e as fatias. Pergunte se é isso. Só com o "sim" o estado muda de rascunho para aprovado. O próximo passo é a spec, com `qstack:escrever-spec`. Ela cobre o PRD inteiro, a não ser que o usuário queira ir uma fatia por vez.

## Quando o usuário não está na conversa

Escreva o rascunho com a melhor leitura, marque cada escolha como proposta e deixe em "Perguntas abertas" as perguntas que faria, na ordem em que mudam o desenho.
