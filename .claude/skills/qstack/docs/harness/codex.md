# QStack no Codex

As skills do QStack foram escritas para o Claude Code, e as do pstack, para o Cursor. Leia este arquivo uma vez por sessão e traduza por ele. Vale por cima do que a skill diz sobre ferramenta, modelo e caminho. O que a skill manda fazer e provar continua igual.

`<qstack>` é a pasta que contém `skills/` e `docs/`. Conferido no Codex CLI 0.180, em 2026-12-29. Se a sessão mostrar uma ferramenta diferente da descrita aqui, vale a da sessão.

## Ferramentas

| Na skill | No Codex |
| --- | --- |
| outra skill: `qstack:<nome>`, `/<nome>`, "the **nome** skill" | abra `<qstack>/skills/<nome>/SKILL.md` e siga. A maioria não aparece na sua lista de skills, e isso não quer dizer que falte. Para o usuário digitar, é `$qstack:<nome>` |
| `Task`, `Agent`, subagente | `spawn_agent` |
| `qstack:q-agent` | `spawn_agent` com o pedido começando por `Read <qstack>/skills/q-mode/worker.md before anything else.` e, na linha seguinte, `Read <qstack>/skills/q-mode/SKILL.md in full before any work.` |
| `qstack:comment-sicko` | `spawn_agent` com o texto de `<qstack>/skills/no-comments/references/comment-sicko.md` e o escopo |
| `AskQuestion`, `AskUserQuestion` | pergunte na resposta final, com opções numeradas, e termine o turno. `request_user_input_async` não espera a resposta: use só quando dá para seguir sem ela |
| lista de tarefas, `TodoWrite` | `update_plan`, se existir. Sem ele, mantenha a lista nas mensagens e marque cada etapa |
| `/goal` | o mesmo comando, digitado pelo usuário, com `$qstack:` no lugar de `qstack:`. Quem confere a condição é você, e não um avaliador de fora: só marque `complete` com a prova de cada item na mão |
| `/loop` | não existe. Espere dentro do turno, com `clock.sleep` entre as checagens |
| `${CLAUDE_SKILL_DIR}` | a pasta do `SKILL.md` que você está lendo |
| regra do projeto, `CLAUDE.md` | `AGENTS.md`. Se o repositório só tem `CLAUDE.md`, leia-o você, porque o Codex não o carrega |
| skill nova do projeto, em `.claude/skills/` ou `.cursor/skills/` | `.agents/skills/` |
| conversas anteriores | `~/.codex/sessions/AAAA/MM/DD/rollout-*.jsonl`, só os arquivos em que `payload.cwd` da primeira linha é este repositório |
| `Bugbot`, Automations, agente na nuvem do Cursor | não existem. Pule o passo e diga isso em uma linha |

A resposta final se sustenta sozinha: o que você mostrou no meio do trabalho fica recolhido, e o usuário pode não ter lido.

## Subagentes

Quando uma skill do QStack manda abrir subagente, isso é a instrução explícita que o Codex pede para usar `spawn_agent` e para passar modelo e esforço.

- **Modelo próprio pede `fork_turns: "none"`.** Com a conversa junto, o subagente herda o seu modelo e recusa outro. Sem ela, ele não sabe nada: o pedido leva o objetivo, os caminhos e a prova esperada.
- **Cabem poucos ao mesmo tempo.** O limite está nas suas instruções, em geral quatro contando com você, o que dá três de cada vez. Acima disso, abra os outros conforme os primeiros terminam. Limite atingido não se resolve trocando de modelo.
- **Todos dividem a mesma pasta.** `spawn_agent` não isola nada. Quem escreve recebe um caminho só dele no pedido: um worktree em `/tmp` ou, quando o `.git` está bloqueado, `git clone --shared . /tmp/<nome>`, que funciona no sandbox padrão. O clone não leva o que ainda não foi commitado.
- **`wait_agent` volta com o aviso de qualquer um** e não traz o resultado. Leia a mensagem final de cada um antes de contar com ela.
- **Só leitura é combinado, e não trava.** Escreva "não mude arquivo" no pedido e confira o `git status` na volta.
- **Conserto e nova tentativa** vão para um agente novo. A volta ao mesmo revisor é `followup_task`.

## Modelos

Passe `model` e `reasoning_effort` em todo `spawn_agent`:

| Papel | Padrão |
| --- | --- |
| feature, refactoring | `gpt-6.2-sol` high |
| bug-fix, perf-issue, hillclimb | `gpt-6.3-astra` xhigh |
| judgment and prose | `gpt-6.2-sol` high |
| arena runners, interrogate reviewers | `gpt-6.3-astra` high, `gpt-6.2-sol` high, `gpt-6.1-terra` high |
| arena cross-judge pool | `gpt-6.3-astra` high |
| swarm workers | `gpt-6.2-sol` high |

- **O que o usuário configurou vence a tabela:** primeiro `~/.agents/pstack-models.md`, depois as linhas desses papéis no `AGENTS.md`. O texto depois de `@` é o esforço.
- **Modelo que `list_agent_models` não mostra** vira o mais novo da mesma família (`astra`, `sol`, `terra`, `luna`). Sem nenhum da família, omita o modelo e diga isso no relato.
- **Nome de modelo do Claude ou do Gemini** numa skill: Fable é `astra`, Opus é `sol`, Sonnet e Gemini são `terra`, Haiku é `luna`.
- **Nenhum papel passa de `xhigh`.** O `-fast` não se aplica, e a regra que guarda o Fable para casos raros também não vale para o `astra`.
- **O juiz da arena** é do mesmo fornecedor dos candidatos. Abra-o sem a conversa e não conte qual modelo fez o quê.

A `setup-pstack` grava em `~/.agents/pstack-models.md`, com os valores no formato `gpt-6.2-sol high` e esta tabela no lugar dos padrões dela. Os níveis do orçamento descem a partir daqui. O sandbox costuma bloquear essa pasta: nesse caso, entregue ao usuário o conteúdo do arquivo.

## Sandbox

O sandbox padrão, `workspace-write`, bloqueia a rede e a escrita em `.git`. Ali não funcionam `git commit`, `git push`, `git worktree add`, `gh`, a instalação de dependência e o teste que chama um serviço.

Antes de um trabalho que termina em commit, PR ou aplicação no ar, veja nas suas instruções o que está liberado. Se falta algo:

- **com aprovação sob demanda,** peça a permissão no comando que precisa dela;
- **com aprovação `never`,** o comando é recusado e pedir não adianta. Diga isso ao usuário na primeira mensagem, junto das outras perguntas, com o perfil abaixo. Se não há outra pergunta que segure o trabalho, comece sem esperar: trabalhe e faça os commits num `git clone --shared` em `/tmp`. No fim, entregue os comandos que faltam para ele rodar no repositório: `git fetch /tmp/<nome> <branch>:<branch>`, o envio e o PR. Envio e PR que ele ainda vai fazer aparecem como pendentes.

O perfil vai em `~/.codex/config.toml`:

```toml
[permissions.qstack]
extends = ":workspace"

[permissions.qstack.filesystem.":project_roots"]
".git" = "write"

[permissions.qstack.network]
enabled = true
```

E a sessão abre com `codex -c 'default_permissions="qstack"'`. Ele libera a rede inteira e a escrita no `.git`, que inclui os hooks do git, então é o usuário quem decide usar.

Abra a sessão no checkout principal e crie os worktrees em `/tmp`: assim o commit funciona dentro deles. Aberta num worktree, o commit é recusado mesmo com o perfil, a não ser que ele traga também os caminhos completos de `<principal>/.git` e de `<principal>/.git/worktrees/<nome>`, com `"write"`.

## Instalar

```bash
codex plugin marketplace add RyanQueiroz/QStack
codex plugin add qstack@qstack
```

Depois, abra o `codex`, digite `/hooks` e aprove o do QStack. Desde a versão 0.176, o Codex mostra ao modelo só o nome de cada skill, e com isso um pedido como "implemente a fatia 1" às vezes é feito sem ela. O hook entrega, no começo da sessão, a lista de `hooks/codex-skills.md`, que diz quando usar cada uma. Sem ele, chame pelo nome: `$qstack:implementar`.

Para atualizar, `codex plugin marketplace upgrade qstack` e uma conversa nova. Se o hook mudou, o Codex pede a aprovação de novo.

O pstack, ou uma versão dele como o pstack-claude, repete quase todas estas skills. Com os dois ligados, chame sempre com o prefixo `qstack:`, ou desligue o outro.
