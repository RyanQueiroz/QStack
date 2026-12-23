#!/usr/bin/env python3
"""Baixa as fontes oficiais de práticas do Claude e diz o que é novo.

    fontes.py baixar [--dias 60] [--pasta DIR]   baixa os textos e mostra o que mudou
    fontes.py registrar --pasta DIR              marca essa leitura como feita

`registrar` é separado para que uma leitura interrompida apareça como nova na
próxima vez. Usa só a biblioteca padrão e o `curl`.
"""

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

ESTADO = Path(__file__).resolve().parent.parent / "references" / "estado.json"

CLAUDE_DEV = "https://claude.dev/posts.json"
ENGENHARIA = "https://www.anthropic.com/engineering"
GUIAS = "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/"
# O original em inglês, porque a tradução pt-BR pode atrasar.
PAGINA = GUIAS + "claude-prompting-best-practices"


class FonteMudou(Exception):
    """A fonte respondeu, mas não no formato esperado."""


def buscar(url):
    r = subprocess.run(
        ["curl", "-fsSL", "--max-time", "60", "--retry", "2", "-A", "Mozilla/5.0 (compatible; docs-reader)", url],
        capture_output=True,
    )
    if r.returncode != 0:
        raise OSError(r.stderr.decode("utf-8", "replace").strip() or f"curl saiu com {r.returncode}")
    return r.stdout.decode("utf-8", "replace")


def resumo(texto):
    return hashlib.sha256(re.sub(r"\s+", " ", texto).strip().encode()).hexdigest()[:16]


def html_para_texto(pagina):
    achado = re.search(r"<article.*?</article>", pagina, re.S) or re.search(r"<main.*?</main>", pagina, re.S)
    if not achado:
        raise FonteMudou("artigo sem <article> nem <main>")
    t = re.sub(r"<(script|style|svg)\b.*?</\1>", "", achado.group(0), flags=re.S)
    t = re.sub(r"<h([1-6])[^>]*>", lambda m: "\n\n" + "#" * int(m.group(1)) + " ", t)
    t = re.sub(r"<li[^>]*>", "\n- ", t)
    t = re.sub(r"</(p|h\d|li|div|tr|pre|figcaption)>|<br\s*/?>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return re.sub(r"\n\s*\n+", "\n\n", t).strip() + "\n"


def artigos_claude_dev(desde):
    posts = json.loads(buscar(CLAUDE_DEV)).get("posts")
    if not posts:
        raise FonteMudou("posts.json sem a lista `posts`")
    for p in posts:
        if not p.get("draft") and p["date"] >= desde:
            url = p["url"].rstrip("/")
            yield {"fonte": "claude.dev", "data": p["date"], "titulo": p["title"], "url": url, "baixar": url + ".md"}


def artigos_engenharia(desde):
    # A lista vem num JSON embutido na página, com as aspas escapadas.
    pagina = buscar(ENGENHARIA).replace('\\"', '"')
    padrao = r'"publishedOn":"(\d{4}-\d\d-\d\d)".{0,600}?"current":"([^"]+)"\},"title":"([^"]+)"'
    vistos = {slug: (data, titulo) for data, slug, titulo in re.findall(padrao, pagina, re.S)}
    if not vistos:
        raise FonteMudou("nenhum artigo reconhecido na página")
    for slug, (data, titulo) in vistos.items():
        if data >= desde:
            url = f"{ENGENHARIA}/{slug}"
            yield {"fonte": "engineering", "data": data, "titulo": html.unescape(titulo).strip(), "url": url, "baixar": url}


def paginas_docs():
    texto = buscar(PAGINA + ".md")
    if "## " not in texto:
        raise FonteMudou("página de boas práticas sem seções")
    yield PAGINA, texto
    slugs = sorted(set(re.findall(r"prompt-engineering/(prompting-claude-[a-z0-9-]+)", texto)))
    if not slugs:
        raise FonteMudou("página de boas práticas sem os guias por modelo")
    for slug in slugs:
        yield GUIAS + slug, buscar(GUIAS + slug + ".md")


def secoes(texto):
    partes = re.split(r"^(#{2,3} .+)$", texto, flags=re.M)
    corpos = {"(abertura)": partes[0]}
    for i in range(1, len(partes), 2):
        titulo = partes[i].lstrip("# ").strip()
        corpos[titulo] = corpos.get(titulo, "") + partes[i + 1]
    return {titulo: resumo(corpo) for titulo, corpo in corpos.items()}


def ler_estado():
    if ESTADO.exists():
        return json.loads(ESTADO.read_text(encoding="utf-8"))
    return {"rodada": None, "artigos": {}, "paginas": {}}


def baixar(dias, pasta):
    hoje = date.today()
    desde = (hoje - timedelta(days=dias)).isoformat()
    pasta.mkdir(parents=True, exist_ok=True)
    estado = ler_estado()
    indice = {"rodada": hoje.isoformat(), "desde": desde, "artigos": {}, "paginas": {}}
    falhas = []

    print(f"Janela: {desde} a {hoje.isoformat()} ({dias} dias)")
    print(f"Última leitura registrada: {estado['rodada'] or 'nenhuma'}")
    print(f"Textos em: {pasta}\n")

    print("## Artigos na janela\n")
    for nome, listar in (("claude.dev", artigos_claude_dev), ("engineering", artigos_engenharia)):
        try:
            artigos = sorted(listar(desde), key=lambda a: a["data"], reverse=True)
        except (OSError, ValueError, KeyError, FonteMudou) as e:
            falhas.append(f"{nome}: {e}")
            continue
        if not artigos:
            print(f"- {nome}: nada publicado na janela")
        for a in artigos:
            try:
                bruto = buscar(a["baixar"])
                texto = bruto if a["baixar"].endswith(".md") else html_para_texto(bruto)
            except (OSError, FonteMudou) as e:
                falhas.append(f"{a['url']}: {e}")
                continue
            arquivo = pasta / f"{a['data']}-{a['url'].rsplit('/', 1)[1]}.md"
            arquivo.write_text(texto, encoding="utf-8")
            antes = estado["artigos"].get(a["url"])
            situacao = "NOVO" if not antes else "já lido" if antes["hash"] == resumo(texto) else "MUDOU"
            indice["artigos"][a["url"]] = {"data": a["data"], "titulo": a["titulo"], "hash": resumo(texto)}
            print(f"- [{situacao}] {a['data']} · {a['fonte']} · {a['titulo']} · {arquivo.name}")

    print("\n## Páginas da documentação (sem data de publicação)\n")
    try:
        for url, texto in paginas_docs():
            nome = url.rsplit("/", 1)[1]
            (pasta / f"docs-{nome}.md").write_text(texto, encoding="utf-8")
            antes = estado["paginas"].get(url)
            atuais = {}
            mudancas = []
            for titulo, h in secoes(texto).items():
                velha = (antes or {}).get(titulo)
                if antes is not None and (not velha or velha["hash"] != h):
                    atuais[titulo] = {"hash": h, "mudou": hoje.isoformat()}
                    mudancas.append(titulo)
                else:
                    atuais[titulo] = velha or {"hash": h, "mudou": None}
            mudancas += [f"{titulo} (saiu da página)" for titulo in antes or {} if titulo not in atuais]
            indice["paginas"][url] = atuais
            situacao = "NOVA" if antes is None else "MUDOU: " + "; ".join(mudancas) if mudancas else "igual"
            print(f"- [{situacao}] docs-{nome}.md")
    except (OSError, FonteMudou) as e:
        falhas.append(f"documentação: {e}")

    vencidos = {u: a for u, a in estado["artigos"].items() if a["data"] < desde}
    if vencidos:
        print("\n## Saíram da janela desde a última leitura\n")
        for u, a in vencidos.items():
            print(f"- {a['data']} · {a['titulo']} · {u}")

    (pasta / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=2), encoding="utf-8")
    if falhas:
        print("\n## FALHOU\n")
        for f in falhas:
            print(f"- {f}")
    return 1 if falhas else 0


def registrar(pasta):
    indice = json.loads((pasta / "indice.json").read_text(encoding="utf-8"))
    estado = ler_estado()
    # Fonte que falhou nesta leitura mantém o que se sabia dela.
    estado["paginas"].update(indice["paginas"])
    juntos = {**estado["artigos"], **indice["artigos"]}
    estado["artigos"] = {u: a for u, a in juntos.items() if a["data"] >= indice["desde"]}
    estado["rodada"] = indice["rodada"]
    ESTADO.write_text(json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Leitura de {estado['rodada']} registrada em {ESTADO}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="comando", required=True)
    b = sub.add_parser("baixar")
    b.add_argument("--dias", type=int, default=60)
    b.add_argument("--pasta", type=Path)
    r = sub.add_parser("registrar")
    r.add_argument("--pasta", type=Path, required=True)
    a = p.parse_args()
    if a.comando == "registrar":
        return registrar(a.pasta)
    return baixar(a.dias, a.pasta or Path(tempfile.mkdtemp(prefix="praticas-")))


if __name__ == "__main__":
    sys.exit(main())
