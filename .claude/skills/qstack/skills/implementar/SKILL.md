---
name: implementar
description: Implementa a spec de um PRD, do código ao PR rascunho, com prova de cada item. Faz o PRD inteiro sem parar entre as fatias, ou uma fatia só. Use quando o usuário pedir para implementar, automatizar, continuar ou retomar um PRD, uma spec, um brief ou uma fatia.
argument-hint: "[tema] ou [tema/fatia]"
---

# Implementar

O pedido diz o tamanho: `tema` é o PRD inteiro, uma fatia depois da outra nesta sessão, e `tema/fatia` é uma só. "A próxima" é a primeira que não está pronta e cujas dependências estão. O usuário já decidiu no PRD e na spec, e volta para revisar o PR.

O trabalho acaba com cada fatia pedida pronta ou bloqueada e o PR rascunho aberto. Fatia fechada, contexto grande e resumo da conversa não são motivo para parar nem para perguntar se deve continuar.

## O modo de trabalho

Antes de começar, leia [q-mode](../q-mode/SKILL.md) e [o que muda nele aqui](../../docs/harness/qstack.md), e trabalhe nesse modo até o relato. É escolha do dono do QStack.

Cada fatia segue o playbook do que ela é:

| A fatia | Playbook |
| --- | --- |
| cria ou muda comportamento | Feature |
| conserta um defeito | Bug fix |
| muda a estrutura e mantém o comportamento | Refactoring |
| deixa algo mais rápido | Perf issue |
| iguala uma tela a outra | Visual parity |

O PRD inteiro segue também o Autonomous run, e a condição de saída é o fim descrito acima. Onde os playbooks e esta skill tratam do mesmo assunto, vale o daqui:

- **Desenho:** a spec já trouxe o seu, então não o refaça a cada fatia. Se ela deixou aberta uma forma que cruza módulos, use a `qstack:architect`, e passe para a `qstack:arena` pelo critério da `qstack:escrever-spec`. Esse critério vale também para o código, no lugar do "sempre" do playbook Feature, porque cada `arena` custa três execuções e um juiz.
- **Registro:** o `andamento.md` faz o papel da **show-me-your-work**, e o `/goal`, o do `/loop`. Dois registros da mesma corrida acabam discordando. Numa fatia só, o registro é a própria spec.
- **Revisão:** a do fim, descrita abaixo, no lugar da **interrogate** e da revisão por outro modelo.
- **Commit e PR:** um commit por fatia e um PR rascunho.

## O que é seu e o que espera o usuário

Chamar esta skill autoriza o commit, o envio do branch e o PR rascunho para o branch de integração, aquele para onde vão os PRs de tarefa (a `qstack:abrir-pr` diz como achar). Decisão técnica reversível é sua: siga o código vizinho e registre a escolha.

Só estas esperam o usuário, porque não têm volta, custam dinheiro, chegam a outra pessoa ou mudam o que ele decidiu. Enquanto uma espera, siga com o que não depende dela:

- o merge, o CI que alguém dispara à mão e a bateria de avaliação paga;
- escrever em conta real de um serviço externo ou mandar mensagem a uma pessoa;
- apagar dado, mover dado sem que o PRD ou a spec mande, e migrar um banco que outras pessoas ou outros branches usam;
- passar a gastar mais: serviço pago novo, cota ou limite maior;
- contrariar uma decisão do PRD ou da spec, inclusive o desenho.

Se outra skill mandar esperar por algo fora desta lista, não faça o que ela segurou: registre em "Espera o usuário" e siga com o resto. O defeito da sua própria mudança, conserte.

## Antes de começar

O PRD e a spec ficam onde o repositório os guarda. O padrão é `docs/prd/<tema>.md` e `docs/specs/<tema>/`. Se a pasta não aparece no worktree, ela pode estar fora do git, só no checkout principal:

```bash
ls "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/docs/specs"
```

Se o tema também não está lá, procure nos outros worktrees (`git worktree list`). Se está fora do git e a sessão não grava lá, trabalhe numa cópia e entregue no fim o comando que a leva de volta. Se está no git e ainda não chegou ao branch de integração, leve-a para o seu branch, no primeiro commit. Plano, PRD ou spec arquivado ou encerrado é histórico, e não instrução.

Se existe `andamento.md` na pasta da spec, a corrida começou antes: siga "Retomar" em [references/corrida.md](references/corrida.md). Numa fatia só, continue do primeiro item sem marca.

Junte numa mensagem só o que falta para ir até o fim, com a sua recomendação e cada opção na sua linha, como [neste exemplo](../escrever-spec/references/exemplo-rodada.md), e espere a resposta. Se não falta nada, comece.

- **Aprovação:** da spec que o usuário não viu, com a lista das fatias. O PRD não traz estado nem fatias: os dois ficam na spec. Se ela falta, escreva com `qstack:escrever-spec` antes desta mensagem, já com as suas recomendações. O que ela mandaria perguntar ou mostrar entra aqui. A pergunta que ficar sem resposta trava só a fatia dela. Spec em rascunho que ele mandou implementar está aprovada.
- **Dependência:** a fatia pedida precisa de outra que não está pronta. Pergunte se faz as duas.
- **Uso:** o que a prova vai gastar ou ocupar. Por exemplo, conversa de teste com modelo pago, suíte inteira demorada, porta que outra sessão usa ou conta de teste. O que ele não liberar vai para "Espera o usuário".

O branch sai do branch de integração atualizado, num worktree limpo que nenhuma outra sessão usa. Rode os tipos e o lint do repositório antes da primeira mudança e anote o que já falha, para um erro antigo não parecer seu. Marque a spec como `em andamento`. No PRD inteiro, crie agora o `andamento.md` pelo modelo de [references/corrida.md](references/corrida.md), entregue ao usuário a linha do `/goal` e comece sem esperar.

## Cada fatia

Uma por vez, na ordem da spec, até fechar.

- **A spec foi conferida num commit antigo.** Leia o código como está agora. Símbolo renomeado se corrige na spec. O que contradiz uma decisão ou o desenho trava a fatia. O detalhe técnico que a spec deixou para esta hora, complete nela.
- **Você conduz, e um `qstack:q-agent` novo escreve o código.** Separar quem escreve de quem confere é o que faz a conferência valer. Um de cada vez no worktree. O pedido leva o caminho da spec, a fatia, os arquivos, a forma do dado, as regras desta seção e os limites de "O que é seu e o que espera o usuário", escritos por extenso. Ajuste de poucas linhas, faça você.
- **Leia o diff que voltou e prove você mesmo.** O relato de quem escreveu não é prova. Se falhou, mande a um agente novo o pedido original com o que falhou.
- **Comece pelo teste que mostra a falta do comportamento.** Ele falha antes e passa depois, e é isso que faz dele uma prova.
- **Deixe os testes que já existem com a mesma força.** Um deles muda quando a spec muda o comportamento que ele cobre. Mudar só para passar tira a prova.
- **Mude só o que o comportamento pede.** O que você notar fora do escopo vai para o relato, porque misturado esconde a mudança que importa.
- **Prove cada item de "Pronto quando" como a pessoa usaria.** Rode o comando, abra a tela (`qstack:subir-aplicacao`), clique, recarregue. Se a mudança altera o que um agente de conversa lê, converse com ele (`qstack:testar-agente`). Marque o item na spec com o comando e o resultado. Prova anterior à última mudança no código da fatia não vale, e teste que passa sem exercitar o comportamento não prova.
- **Os itens são o contrato com o usuário: só a marca muda.** Caso novo que você descobriu pode entrar, e vai no relato. Item que parece errado vira pergunta em "Espera o usuário", e não um item mais fácil.
- **O que só impede provar não segura a fatia,** como testar na conta real de um serviço. Prove com simulação e deixe para o usuário o que fazer e o que observar.

Com os tipos e o lint sem erro novo, feche: um commit que cita `Fatia <n>`, no padrão de mensagem do repositório, o envio do branch e a fatia pronta na spec. No PRD inteiro, atualize também o `andamento.md`, escreva a tabela dele na conversa e comece a próxima fatia na mesma resposta.

## Quando uma fatia trava

Ela trava quando depende do usuário para ser construída, quando depende de outra travada ou quando a prova continua falhando depois de três caminhos diferentes. Registre a pergunta, a recomendação e o que você já descobriu, e siga para a próxima que não depende dela.

Se já havia código, guarde em `<branch>-fatia-<n>` e reverta no branch só os commits dessa fatia, para as próximas partirem de código que funciona. A migração já aplicada num banco que outros branches usam fica, com o arquivo e o esquema dela. Para retomar, reverta o revert. Enquanto houver fatia travada, a spec continua `em andamento`.

Se era a única fatia pedida, deixe o código no branch, escreva a pergunta em "Espera o usuário" da spec e pergunte, sem abrir PR.

## Uma revisão, no fim

Antes do PR, traga o branch de integração para o seu. Releia o diff e corte o excesso, e passe a **no-comments** só nele, mantendo o comentário que o repositório exige. O que ela mandaria perguntar vai para o relato. Depois rode os testes de todas as fatias, porque uma pode ter quebrado a outra.

Peça a revisão a um subagente que não viu este trabalho, com o texto de [references/revisor.md](references/revisor.md), quando for o PRD inteiro ou quando a fatia muda rota, permissão, banco ou o que se lê ou grava de uma pessoa, ou escreve num serviço externo. Nas outras, a prova dos itens basta.

Confira cada achado no código, corrija o que procede e prove de novo os itens tocados. Achado que pede para mudar o que a spec aprovada manda vira pergunta em "Espera o usuário", e não conserto. Se veio `REPROVADA`, devolva ao mesmo revisor só o que falhou e o diff do conserto, até duas vezes. O que ainda falhar vai no relato como falha. Conserto feito depois da `APROVADA` não volta ao revisor: prove de novo e diga no relato que ele não viu.

## Entregar

Abra um PR rascunho só, com todas as fatias, pela `qstack:abrir-pr`. A descrição se sustenta sozinha: conte o comportamento. Se a spec está no git, inclua o link. Se está fora, não cite o arquivo nem cole o texto dele.

Quando a última fatia do tema fica pronta, a pasta das specs dele vai para o arquivo do repositório, ou `docs/arquivo/specs/<tema>/` se não houver um, para ninguém seguir uma instrução vencida. No git, isso vai no mesmo PR, e o link já aponta para o lugar final. Fora do git, espera o merge.

No relato, diga primeiro o que a pessoa passa a conseguir fazer. Depois traga o link do PR, a prova de cada fatia, o que você decidiu, o que ficou de fora, o que o usuário precisa testar com as próprias mãos e as perguntas das fatias travadas, com a recomendação. Item sem prova aparece como não provado, e CI que não rodou, como não rodado.
