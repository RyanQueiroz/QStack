# Q-mode no QStack

O `q-mode` é o `poteto-mode` do pstack, que foi escrito para o Cursor. Este arquivo diz o que muda aqui e vale por cima dele, dos playbooks e das skills copiadas. Os nomes do Cursor se traduzem por [claude-code.md](claude-code.md) no Claude Code e por [codex.md](codex.md) no Codex.

## Nomes

No Claude Code. No Codex, pule esta parte: vale a de [codex.md](codex.md).

- **Skill:** a tool `Skill` recusa quase todas as do pstack. Abra `skills/<nome>/SKILL.md` deste plugin e siga. Para o usuário digitar, é `/qstack:<nome>`.
- **Agente:** `qstack:q-agent` e `qstack:comment-sicko`.
- **Modelo:** o `q-agent` não traz modelo. Passe `model` e `effort` em toda chamada, pela linha do papel em `~/.claude/rules/pstack-models.md`. Sem esse arquivo, use o padrão do `q-mode`, traduzido.

## Trocas

| Onde o pstack manda | Aqui |
| --- | --- |
| **architect** | `qstack:architect`, a versão do QStack |
| **Opening a PR** | `qstack:abrir-pr` diz o branch de destino, o formato, o CI e o que é privado. O PR nasce pronto para revisão, a não ser que a skill em uso mande abrir rascunho |
| **`/deslop`** | releia o diff e corte o excesso |
| **`control-ui`, `control-cli`** | suba o app com `qstack:subir-aplicacao` e use o navegador ou o terminal da sessão |
| modelo de outro fornecedor | outro modelo do fornecedor da sessão, e diga isso no relato |

## Quem vence

Em conflito, vale nesta ordem: o usuário, as regras do repositório, a skill do QStack que chamou o `q-mode`, este arquivo e o `q-mode`. O que a skill manda esperar pelo usuário espera, mesmo que o `q-mode` libere.

## Quem recebe trabalho

O `worker.md` só cede ao que o pedido diz com todas as letras. Por isso, quando uma skill do QStack está no comando, o pedido de cada subagente traz, depois da primeira linha que o `q-mode` manda:

- a pasta de trabalho e os arquivos que são dele;
- o que ele entrega e a prova que se espera;
- o que ele não faz, como commit, envio, PR, escrita em conta real, gasto novo, mensagem a uma pessoa e migração de banco compartilhado. Sem isso, ele entende que pode.

## Escrita

Escreva no idioma do usuário. A **unslop** foi feita para o inglês: aplique a ideia de cada regra, e não a lista de palavras. No que o usuário lê, dê o motivo da decisão em palavras comuns, em vez do nome do princípio.
