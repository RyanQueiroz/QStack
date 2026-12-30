# Práticas em vigor para as skills

Janela: 2026-10-31 a 2026-12-30. Atualizado pela etapa 1 da skill `doctor`. A data de cada prática é a da fonte mais recente que a sustenta. "docs" é página sem data de publicação, lida em 2026-12-22 ou, quando a tabela de fontes diz, em 2026-12-30.

## Como a skill é escrita

| # | Prática | Por quê | O que procurar | Fonte |
| --- | --- | --- | --- | --- |
| E1 | A skill diz só o que o Claude não descobre olhando o código, a ajuda da ferramenta ou a configuração | O resto envelhece, ocupa contexto e um dia passa a mentir | Lista de pastas ou de opções de um comando, conceito que o modelo já conhece | [R] · 2026-12-16 |
| E2 | Regra em frase comum, sem ênfase em maiúsculas | O modelo atual aplica a regra gritada onde ela não cabe, e gasta mais | IMPORTANTE, NUNCA, SEMPRE, MUST em maiúsculas | [R], [H] · 2026-12-16 |
| E3 | Regra diz o motivo, e "nunca" só aparece onde não há exceção | Com o motivo, o Claude acerta o caso que a regra não previu. O Fable 5.2 segue "nunca" ao pé da letra | Proibição sem "porque"; "nunca" ou "sempre" com exceção conhecida | [R], [H], docs · 2026-12-16 |
| E4 | Objetivo e critério de pronto. Passo numerado só quando a ordem ou a completude importa | Passo fixo impede um caminho melhor | Lista numerada cuja ordem não muda nada; etapa sem jeito de saber que acabou | [R], [H], docs · 2026-12-16 |
| E5 | O esforço se ajusta no effort da sessão, e a skill não fala nele | "Pense muito" vira um segundo controle, sem medida, e o nível certo muda de um modelo para outro | "Pense passo a passo", "seja minucioso", "com cuidado", nome de modelo ou nível fixo | [R], [H], [O] · 2026-12-21 |
| E6 | Não pedir que o raciocínio saia escrito na resposta | Os modelos atuais podem recusar o pedido | `<thinking>`, "explique seu raciocínio" | [H], guias dos modelos · 2026-12-08 |
| E7 | Pedir texto curto sem sacrificar a gramática | A regra deixa a escrita do Opus 5.6 difícil de ler | "Telegráfico", "sem artigos", limite rígido de palavras por frase | [O], guias dos modelos · 2026-12-21 |
| E8 | Conserto de erro antigo que não se repete sai, e referência a coisa que não existe também | Era de outro modelo ou de outra versão da ferramenta | Aviso estranho sem motivo; arquivo, comando ou skill que não existe | [R] · 2026-12-16 |

## O que a skill manda fazer

| # | Prática | Por quê | O que procurar | Fonte |
| --- | --- | --- | --- | --- |
| F1 | Uma verificação no fim, contra um critério objetivo | O modelo já se confere, e repetir só acrescenta custo | "Confira duas vezes", revisão a cada passo. O Haiku 5.5 precisa que se peça uma checagem que rode de fato | [H] · 2026-12-08 |
| F2 | Dizer quanto testar: o que mudou, uma vez; a suíte inteira, uma vez no fim ou no CI. Medir, comparar com o antigo e repetir teste que passou, só a pedido. Mudança arriscada, como migração, leva o que precisar | O Opus 5.6 testa mais por conta própria e pode demorar | Pedido de teste sem dizer o tamanho; um teste por linha da spec; suíte inteira a cada etapa | [O] · 2026-12-21 |
| F3 | Dizer quando vale usar subagente, sem obrigar em toda tarefa e sem elenco de papéis. Vale para trabalho independente ao mesmo tempo, saída longa e revisão | Delegação obrigatória repete trabalho, custou 55% a mais no teste da Anthropic e não melhora a resposta. O novo agente começa relendo tudo | "Sempre use um subagente", um agente que escreve e outro que confere em cada etapa, papéis que copiam cargos | [H], [B], docs · 2026-12-08 |
| F4 | Quem revisa é um contexto novo, aponta arquivo, linha e cenário de falha, e as rodadas têm limite | Quem escreveu não enxerga o próprio erro, e revisão sem fim não converge | Revisão pelo próprio autor, sem evidência ou sem limite de rodadas | [R], [O] · 2026-12-21 |
| F5 | A mesma checagem falhou três vezes, chama uma pessoa | Nessa altura o caminho costuma estar errado | Laço de correção de teste ou de CI sem limite | [R], [P], [V] · 2026-12-16 |
| F6 | Dizer antes quais decisões pedem aprovação, que são as difíceis de desfazer, e deixar o resto andar | Sem isso, o Claude para à toa ou passa do ponto | Aprovação para coisa reversível; ação sem volta sem aprovação | [C] · 2026-11-17 |
| F7 | Entregar o problema inteiro, com o resultado esperado e um jeito de medir, e deixar o caminho aberto | O modelo acha soluções que o passo a passo teria impedido | Modelo de spec ou de pedido que dita a implementação ou não diz como provar | [O], [C] · 2026-12-21 |
| F8 | Provar pelo comportamento: teste de ponta a ponta ou o app rodando | O teste passa com a função quebrada, e rodar mostra | Prova que se resume a teste de unidade ou a "compilou" | [R], [V], [G] · 2026-12-16 |
| F9 | A mudança não afrouxa o que a julga: teste, checagem e regra de revisão | O caminho mais curto para passar é mudar o teste | Correção de teste ou de CI que não diz isso | [R], [V], [G] · 2026-12-16 |
| F10 | Problema vira regra quando aparece pela segunda vez, no lugar certo: código no `CLAUDE.md`, revisão no `REVIEW.md` | Arquivo de regras só cresce se tudo entra na primeira vez | Skill que grava regra no repositório a cada tropeço | [R], [P], [V] · 2026-12-16 |
| F11 | Limite de tempo, de turnos ou de tentativas aparece na skill e tem folga | Limite apertado faz o Claude parar antes do fim | Número sem margem ou sem o que fazer quando acaba | [H] · 2026-12-08 |
| F12 | Aviso de outro agente é algo a conferir, não uma ordem | O Opus 5.6 pode parar por uma objeção que não procede | Skill que manda aplicar todo achado de um revisor | [O], guia do Opus 5.6 · 2026-12-21 |
| F13 | Avaliação com perguntas de sim ou não, repetida, e com a falha do avaliador à vista | Nota única e rodada única escondem erro | Veredito sem critério, uma amostra só | [S] · 2026-11-13 |
| F14 | A spec é curta: objetivo, motivo, fora do escopo e como provar. Quem implementa começa numa sessão nova, a partir dela | O modelo lê o código sozinho e acha caminho melhor que o ditado | Spec que copia o código ou o PRD, que lista passos ou que traz caso que não acontece | [H], [B], [O] · 2026-12-21 |
| F15 | O revisor procura só o que afeta o resultado, e nem todo achado vira conserto | Quem é chamado para achar problema sempre acha algum, e consertar tudo cria camada e teste à toa | Revisor sem limite de assunto, conserto obrigatório de todo achado | [B], [R] · 2026-12-16 |

## Contradições resolvidas

| Assunto | Dizia antes | Vale agora |
| --- | --- | --- |
| Onde fica a regra da revisão local | No `CLAUDE.md`, porque o `/code-review` local não lia o `REVIEW.md` ([P], 2026-11-24) | No `REVIEW.md`, que ele lê a partir do Claude Code 2.1.333 ([R], 2026-12-16) |
| Pedir autoconferência | Acrescentar o pedido (docs, sem data) | Tirar o ritual e dar um critério objetivo no fim ([H], 2026-12-08) |
| Ênfase em maiúsculas | Aparece em exemplos de prompt (docs, sem data) | Frase comum com o motivo ([R], 2026-12-16) |

## Fontes lidas

| Sigla | Data | Fonte | O que gerou |
| --- | --- | --- | --- |
| [O] | 2026-12-21 | [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) | E5, E7, F2, F4, F7, F12, F14 |
| [R] | 2026-12-16 | [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/) | E1 a E5, E8, F4, F5, F8 a F10, F15 |
| [H] | 2026-12-08 | [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) | E2 a E6, F1, F3, F11, F14 |
| [D] | 2026-12-08 | [Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/) | Nada a aproveitar: como a Anthropic decide quais PRs dispensam revisor |
| [G] | 2026-11-25 | [Migrating our Messages API to Rust](https://www.anthropic.com/engineering/migrating-api-to-rust) | F8, F9 |
| [P] | 2026-11-24 | [A practical guide to shipping with Claude Code](https://claude.dev/blog/the-work-after-you-open-a-pr/) | F5, F10 |
| [C] | 2026-11-17 | [Using a "chaos loop" to harden the Claude Docs launch](https://claude.dev/blog/chaos-loop-claude-docs-launch/) | F6, F7 |
| [V] | 2026-11-16 | [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | F5, F8 a F10 |
| [S] | 2026-11-13 | [Building strong safety evaluations](https://www.anthropic.com/engineering/building-strong-safety-evaluations) | F13 |
| [E] | 2026-11-09 | [Which Claude model should you build with?](https://claude.dev/blog/which-claude-model-should-you-build-with/) | Nada a aproveitar: escolha de modelo, que as skills deixam para a sessão. A exceção é a `arena`, que compara três modelos |
| [F] | 2026-11-09 | [Safely scaling multi-agent teams with Claude Fable 5.2](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) | Nada a aproveitar: segurança de times com centenas de agentes |
| [A] | 2026-11-06 | [The components of agent memory](https://www.anthropic.com/engineering/components-of-agent-memory) | Nada a aproveitar: nenhuma skill daqui grava memória |
| [B] | sem data, lida em 2026-12-30 | [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) | F3, F14, F15 |
| docs | sem data, lida em 2026-12-30 | [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) | Nada nas skills, por causa da E5. Para a sessão: o Opus 5.6 começa em `medium`, e o `xhigh` é para o caso difícil |
| docs | sem data | [Prompting best practices](https://platform.claude.com/docs/pt-BR/build-with-claude/prompt-engineering/claude-prompting-best-practices) | E3, E4, F3 |
| docs | sem data | [Guia do Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | E6, E7, F12 |
| docs | sem data | Guias do [Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) e do [Haiku 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5), lidos em parte | E3, E6, E7, F1 |
