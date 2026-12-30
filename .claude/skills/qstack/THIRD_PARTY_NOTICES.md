# Avisos de terceiros

O QStack usa partes do [pstack](https://github.com/cursor/plugins/tree/main/pstack) e uma skill do [lenny-skills](https://github.com/RefoundAI/lenny-skills), cada um com a sua licença abaixo.

## Adaptadas

As skills `architect`, `bro`, `ketchup` e `ketchup-video` são adaptações, em português e para o Claude Code, das skills de mesmo nome.

## Copiadas

Vieram, em inglês, do [espelho de backnotprop](https://github.com/backnotprop/pstack), no commit `8b6f0a1f7f2bb11009816b76701f03ed5ebb56c7`:

- **skills:** `arena`, `automate-me`, `benchmark-checklist`, `blast-radius`, `correct`, `create-formal-verification-skill`, `create-verification-skill`, `figure-it-out`, `how`, `in-your-own-words`, `interrogate`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `make-bot-ui`, `no-comments`, `no-prose`, `q-help` (era `poteto-help`), `q-mode` (era `poteto-mode`), `principle-attack-the-premise`, `principle-boundary-discipline`, `principle-build-the-lever`, `principle-encode-lessons-in-structure`, `principle-exhaust-the-design-space`, `principle-experience-first`, `principle-explain-the-number`, `principle-fix-root-causes`, `principle-foundational-thinking`, `principle-guard-the-context-window`, `principle-laziness-protocol`, `principle-make-operations-idempotent`, `principle-migrate-callers-then-delete-legacy-apis`, `principle-minimize-reader-load`, `principle-model-the-domain`, `principle-never-block-on-the-human`, `principle-outcome-oriented-execution`, `principle-prove-it-works`, `principle-redesign-from-first-principles`, `principle-separate-before-serializing-shared-state`, `principle-sequence-verifiable-units`, `principle-subtract-before-you-add`, `principle-test-behavior-not-implementation`, `principle-type-system-discipline`, `recall`, `reflect`, `reframe`, `setup-pstack`, `sharpen`, `show-me-your-work`, `statechart`, `swarm`, `tdd`, `teach`, `technical-writing`, `typescript-best-practices`, `unslop`, `why`;
- **agentes:** `q-agent` (era `poteto-agent`) e `comment-sicko`;
- **documentos:** `docs/guide/` e `docs/harness/`, menos `docs/harness/qstack.md` e `docs/harness/codex.md`, que são do QStack.

O que mudou na cópia:

- `poteto-mode`, `poteto-agent` e `poteto-help` viraram `q-mode`, `q-agent` e `q-help`, no nome e em todo texto que os cita. Os scripts mantêm o nome interno antigo;
- `q-mode/SKILL.md` ganhou a linha que manda ler `docs/harness/qstack.md`;
- a `arena` pode ser chamada por outra skill e pelo pedido do usuário. No Claude Code, ela e a `interrogate` usam Fable, Opus e Sonnet, com o Opus de juiz da `arena`, porque o Gemini não existe ali. `setup-pstack` e `docs/harness/claude-code.md` seguem o mesmo;
- o prefixo dos comandos virou `qstack:` em `q-help`, `docs/guide/01-setup.md` e `docs/harness/claude-code.md`;
- os links para arquivos que não vieram foram trocados, em `q-help` e `docs/guide/07-overnight.md`;
- as skills que citam ferramenta do Cursor ganharam a linha que aponta para `docs/harness/codex.md`, e a `q-help`, o parágrafo sobre o Codex. A linha e os `agents/openai.yaml` são postos pelo `scripts/codex.py` do repositório: rode-o depois de cada cópia nova;
- ficaram de fora os testes dos scripts, as imagens do guia e a automação `benny`, que só roda no Cursor.

## Consultado

O suporte ao Codex segue o caminho do [pstack-claude](https://github.com/michael-denyer/pstack-claude), de Michael Denyer, também MIT: um tronco só de skills, com um mapeamento e a política de cada skill. O texto daqui é próprio.

## Licença do pstack

```text
MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Lenny skills

A `escrever-prd` é a `writing-prds` do [lenny-skills](https://github.com/RefoundAI/lenny-skills), da Refound AI, no commit `13598cc54e09399bc1bc1398b0fca284110efb2f`. O texto em inglês e os arquivos de `references/` são os originais. O que mudou:

- o nome e a descrição, em português;
- saiu a lista "Related Skills", que cita skills que não vieram;
- entrou a seção "No QStack", com a língua, o modelo padrão, o tamanho, quem lê, um objetivo por PRD, o limite com a spec, as decisões do usuário e o lugar do arquivo.

A licença MIT abaixo cobre a estrutura e a organização das skills. Segundo a origem, o conteúdo é de Lenny Rachitsky e dos convidados do [Lenny's Podcast](https://www.lennyspodcast.com/) e da [Lenny's Newsletter](https://www.lennysnewsletter.com/), usado com atribuição.

```text
MIT License

Copyright (c) 2025 Refound AI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
