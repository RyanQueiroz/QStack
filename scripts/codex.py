#!/usr/bin/env python3
"""Mantém nas skills o que só o Codex lê. Rode depois de criar, mudar ou copiar uma skill.

1. O Codex ignora `disable-model-invocation: true` e lê `agents/openai.yaml`. Cada
   skill com essa marca ganha o arquivo, e a que perdeu a marca perde o arquivo.
2. A skill copiada do pstack que cita ferramenta ou caminho do Cursor ganha a linha
   que manda ler `docs/harness/codex.md`.
3. O Codex mostra ao modelo só o nome das skills. `hooks/codex-skills.md` junta a
   descrição das que ele pode chamar sozinho, e o hook de início de sessão a entrega.

Uso: python3 scripts/codex.py [--check]
Com --check, não muda nada e sai com 1 se algo estiver desatualizado.
"""

import pathlib
import re
import sys

PLUGIN = pathlib.Path(__file__).resolve().parent.parent / ".claude/skills/qstack"
SKILLS = PLUGIN / "skills"
CATALOGO = PLUGIN / "hooks/codex-skills.md"
ABERTURA = """Skills do QStack e quando usar cada uma. Se o pedido do usuário bate com uma delas, abra o `SKILL.md` e siga antes de começar, mesmo que o trabalho pareça pequeno. Antes da primeira, leia `docs/harness/codex.md`, na pasta do plugin.

"""
MARCA = "# Gerado por scripts/codex.py a partir do SKILL.md. Não edite.\n"
POLITICA = MARCA + "policy:\n  allow_implicit_invocation: false\n"
LINHA = "In Codex, read [the Codex mapping](../../docs/harness/codex.md) first.\n"
CURSOR = re.compile(r"`Task`|\bsubagents?\b|AskQuestion|pstack-models|\.cursor\b|todolist")
JA_APONTA = re.compile(r"docs/harness/(codex|qstack)\.md")


def separar(texto: str, skill: pathlib.Path) -> tuple[str, str]:
    partes = re.match(r"(---\n.*?\n---\n)(.*)", texto, re.S)
    if not partes:
        sys.exit(f"sem frontmatter: {skill}")
    return partes[1], partes[2]


def com_linha(cabeca: str, corpo: str) -> str:
    if JA_APONTA.search(corpo) or not CURSOR.search(corpo):
        return cabeca + corpo
    titulo = re.match(r"\n*# .*\n", corpo)
    fim = titulo.end() if titulo else 0
    return cabeca + corpo[:fim] + "\n" + LINHA + "\n" + corpo[fim:].lstrip("\n")


def explicita(cabeca: str) -> bool:
    return "\ndisable-model-invocation: true\n" in cabeca


def linha_do_catalogo(cabeca: str, skill: pathlib.Path) -> str:
    descricao = re.search(r"^description: (.+)$", cabeca, re.M)
    if not descricao:
        sys.exit(f"sem description em uma linha: {skill}")
    return f"- `qstack:{skill.parent.name}`: {descricao[1].strip(chr(34))}\n"


def main() -> int:
    conferir = "--check" in sys.argv[1:]
    mudou: list[str] = []
    catalogo = ABERTURA

    for skill in sorted(SKILLS.glob("*/SKILL.md")):
        texto = skill.read_text(encoding="utf-8")
        cabeca, corpo = separar(texto, skill)

        novo = com_linha(cabeca, corpo)
        if novo != texto:
            mudou.append(str(skill.relative_to(SKILLS)))
            if not conferir:
                skill.write_text(novo, encoding="utf-8")

        if not explicita(cabeca):
            catalogo += linha_do_catalogo(cabeca, skill)

        politica = skill.parent / "agents/openai.yaml"
        atual = politica.read_text(encoding="utf-8") if politica.exists() else None
        if atual is not None and not atual.startswith(MARCA):
            print(f"escrito à mão, fica como está: {politica.relative_to(SKILLS)}")
            continue
        quer = POLITICA if explicita(cabeca) else None
        if atual == quer:
            continue
        mudou.append(str(politica.relative_to(SKILLS)))
        if conferir:
            continue
        if quer is None:
            politica.unlink()
            if not any(politica.parent.iterdir()):
                politica.parent.rmdir()
        else:
            politica.parent.mkdir(exist_ok=True)
            politica.write_text(quer, encoding="utf-8")

    if not CATALOGO.exists() or CATALOGO.read_text(encoding="utf-8") != catalogo:
        mudou.append(str(CATALOGO.relative_to(PLUGIN)))
        if not conferir:
            CATALOGO.parent.mkdir(exist_ok=True)
            CATALOGO.write_text(catalogo, encoding="utf-8")

    for nome in mudou:
        print(f"{'desatualizado' if conferir else 'atualizado'}: {nome}")
    print(f"{len(mudou)} arquivo(s) {'desatualizado(s)' if conferir else 'atualizado(s)'}.")
    return 1 if conferir and mudou else 0


if __name__ == "__main__":
    sys.exit(main())
