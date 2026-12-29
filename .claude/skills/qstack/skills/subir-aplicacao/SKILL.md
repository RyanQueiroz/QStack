---
name: subir-aplicacao
description: Sobe a aplicação do repositório na máquina, com todos os processos de que ela depende, e destrava migração e porta ocupada. Use para rodar, abrir ou conferir o app no navegador, quando uma tela carrega para sempre, quando a migração do banco falha com "already exists" e quando uma porta está em uso.
---

# Subir a aplicação

No Codex, veja antes a parte Sandbox de [codex.md](../../docs/harness/codex.md), que diz o que ele bloqueia.

A aplicação só funciona com todos os processos de pé e do mesmo checkout. O que falta nem sempre dá erro: sem o processo que executa a fila, por exemplo, a tela abre e carrega para sempre.

## 1. Liste os processos

Monte a lista completa antes de subir o primeiro: cada processo, o comando, a porta e do que ele depende. As fontes, em ordem:

1. `CLAUDE.md`, `AGENTS.md` e `README.md`;
2. `.claude/launch.json`, `Procfile`, `Makefile`, `docker-compose.yml` e os scripts do gerenciador de pacotes;
3. o código de entrada, para achar worker, fila ou agendador que ninguém documentou.

A lista está pronta quando cada serviço citado no `.env.example`, ou na configuração, tem um processo ou um endereço externo que responde por ele.

## 2. Suba

1. **Variáveis de ambiente.** O `.env` não vem no git, então um worktree novo nasce sem ele. Copie o do checkout principal, sem sobrescrever:

   ```bash
   cp -n "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")/.env" .env
   ```

   Num monorepo, repita para o `.env` de cada pacote. Sem `.env` em lugar nenhum, parta do `.env.example` e peça ao usuário os valores que faltam.
2. **Dependências,** com o gerenciador do arquivo de trava (`pnpm-lock.yaml`, `package-lock.json`, `bun.lock`, `uv.lock` e outros).
3. **Infraestrutura:** banco, fila e cache. Veja se já não estão de pé com `docker ps`.
4. **Migração.** Antes, confira que o endereço do banco é desta máquina. Se for de um banco remoto, pare e pergunte ao usuário.
5. **Aplicação,** cada comando num processo. Se a sessão tiver `preview_start`, use-o com os nomes do `.claude/launch.json`.

## 3. Confira

Cada processo da lista responde: a porta aceita conexão, o worker aparece em `ps` e o log dele não mostra erro. Depois abra uma tela que dependa de todos. Página inicial de pé não prova que o resto está.

No relato, diga o endereço, o que está rodando e o que ficou de fora. Se custou descobrir um passo que não está escrito, ofereça registrá-lo no `CLAUDE.md` ou no `AGENTS.md`, o que o repositório usar.

## Porta ocupada

Veja quem ocupa a porta com `lsof -nP -iTCP:<porta> -sTCP:LISTEN` e de que pasta ele roda com `lsof -a -p <pid> -d cwd`.

- **Deste checkout:** já está de pé. Use-o.
- **De outro worktree do mesmo projeto:** a tela falaria com o código de outro branch. Pode ser outra sessão trabalhando, então confirme com o usuário antes de parar o processo.
- **De outro projeto:** suba este em outra porta, e ajuste quem aponta para ela.

## Migração falha com `already exists`

Acontece quando vários branches usam o mesmo banco local: o schema fica no branch de quem migrou por último. O erro costuma dizer que outro branch aplicou a mesma mudança com outro nome ou número. Mantenha coluna e dado como estão e concilie o registro, nesta ordem:

1. **Compare.** Ponha lado a lado a tabela em que a ferramenta registra as migrações aplicadas e os arquivos de migração do branch. Ache o primeiro ponto em que diferem.
2. **Prove que é a mesma.** A migração registrada ali precisa ter o mesmo conteúdo de uma do branch atual, pelo hash ou pelo SQL. Veja também se a migração que falhou foi desfeita inteira ou parou no meio: nem todo banco desfaz mudança de schema.
3. **Concilie** com o comando da própria ferramenta para marcar uma migração como aplicada, como `prisma migrate resolve --applied`, `alembic stamp` ou `manage.py migrate --fake`. Se ela não tiver um, ajuste o registro numa transação: aplique as migrações que faltam, tire a linha antiga e insira as do branch.
4. **Rode a migração de novo.** Ela termina sem erro e sem nada pendente.

Se a migração do banco não tiver equivalente idêntica no branch, pare e pergunte ao usuário antes de mexer no schema.
