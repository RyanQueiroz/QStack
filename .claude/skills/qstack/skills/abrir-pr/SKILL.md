---
name: abrir-pr
description: Abre ou atualiza um PR seguindo as regras do repositório e trata o CI. Traz como achar o branch de destino, o que rodar antes, o que a descrição mostra, como o CI dispara e o que fazer quando ele reprova. Use ao abrir, atualizar ou corrigir um PR, ao tratar CI reprovado ou conflito, e quando perguntarem como o CI funciona.
---

# Abrir um PR

No Codex, veja antes a parte Sandbox de [codex.md](../../docs/harness/codex.md), que diz o que ele bloqueia.

## Descubra as regras do repositório

Cada repositório tem as suas, e parte delas não está escrita. Antes de abrir, saiba responder:

- **Para que branch vai?** Procure em `CLAUDE.md`, `AGENTS.md` e `CONTRIBUTING.md`. Confirme com os últimos PRs aceitos: `gh pr list --state merged --limit 10 --json baseRefName,headRefName,title`. O branch padrão nem sempre é o de integração: em muitos repositórios ele é a produção, e só recebe o conjunto.
- **Qual é o formato?** O modelo de PR em `.github/`, o padrão de título e de commit dos últimos aceitos.
- **O que o CI exige?** Leia os arquivos do CI (`.github/workflows/` ou o equivalente): o que dispara, o que roda para cada pasta e o que é obrigatório para o merge.

Se o que está escrito e o que os PRs mostram não batem, pergunte ao usuário qual vale.

## Antes

Rode o lint, os tipos e os testes da área mexida, se ainda não rodaram depois da última mudança. A suíte inteira fica para o CI. Se a mudança é arriscada e pede a suíte antes disso, como no banco ou em código que todos usam, rode-a uma vez e, se ela demora, avise o usuário antes de começar. Sem CI no repositório, rode a suíte inteira aqui, a não ser que ela já tenha passado depois da última mudança.

## O PR

- O branch sai do branch de destino atualizado, e cada PR traz uma tarefa. Um PRD implementado de uma vez conta como uma, com um commit por fatia.
- A descrição mostra o que mudou, a área de cada mudança, a prova com o comando e a saída, e o que ficou fora do escopo.
- Se mudou um prompt ou outro texto que um modelo lê, mostre o texto novo e a medida de antes e depois, se houver.
- PRD e spec que ficam fora do git são privados: conte o comportamento com as suas palavras, sem link para eles.
- Credencial, token e dado pessoal, como nome, telefone e e-mail de cliente, ficam fora da descrição, do commit e do log. Mostre contagem, booleano ou status.
- Escrita em conta real de um serviço externo, feita durante o teste, aparece no registro que o repositório tiver para isso ou na descrição: o que foi gravado, onde e se foi desfeito.

## O CI

- **O disparo pode ser manual.** Se ele depende de etiqueta, comentário ou aprovação, alguém escolheu controlar quando roda, em geral porque é pago. Dispare só quando o usuário pedir.
- **O resultado vale para o commit testado.** Mudou depois disso, o PR precisa de uma rodada nova.
- **Filtro por pasta deixa passar mudança sem teste.** Se um teste lê um arquivo de fora da pasta filtrada, como um documento, esse arquivo entra no filtro.
- **PR com conflito pode não disparar o CI.** Resolva o conflito antes de procurar outro motivo.

## CI reprovado

Leia o erro (`gh run view <id> --log-failed` no GitHub), corrija, rode nesta máquina só os testes que falharam e envie. Se o disparo é manual, peça ao usuário a rodada nova. Rodar outra vez sem mudar nada só serve para falha que não se repete aqui, e isso vai dito no relato.

Corrija a causa e deixe o teste, a checagem e a regra do CI com a mesma força, porque são eles que dizem se a mudança está certa. Um teste muda quando a tarefa mudou de propósito o comportamento que ele cobre. Se o errado parece ser o próprio teste, mostre ao usuário antes de mexer.

Se a mesma checagem continua reprovando depois de três tentativas de correção, pare e mostre ao usuário o erro e o que você tentou. Nessa altura, o caminho costuma estar errado.
