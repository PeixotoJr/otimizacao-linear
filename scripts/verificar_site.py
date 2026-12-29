"""Verifica um portal já gerado (por padrão, _site/) antes da publicação.

Uso:  python scripts/verificar_site.py [_site] [--repositorio dono/nome]

Confere: páginas obrigatórias (11 áreas, 16 tópicos, laboratórios prontos), todo
`href`/`src` local aponta para arquivo existente dentro do site, cada página tem
`lang="pt-BR"`, título e um único `h1`, e links externos para GitHub/Colab/Binder só
aparecem com repositório informado (--repositorio ou site/config.json) e apontam para ele.
Sai com código 1 se encontrar problema. No GitHub Actions, escreve um resumo.
"""

import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

RAIZ = Path(__file__).resolve().parents[1]
OBRIGATORIAS = [
    "index.html",
    "plano-de-ensino.html",
    "conteudo.html",
    "aulas/index.html",
    "codigos/index.html",
    "dados/index.html",
    "laboratorios/index.html",
    "exercicios/index.html",
    "projetos.html",
    "avaliacoes.html",
    "referencias.html",
    ".nojekyll",
] + [f"aulas/t{n:02d}.html" for n in range(1, 17)]


class Coletor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs: list[str] = []
        self.h1 = 0
        self.lang = None
        self.tem_titulo = False
        self._titulo = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.refs += [a[k] for k in ("href", "src") if a.get(k)]
        self.h1 += tag == "h1"
        if tag == "html":
            self.lang = a.get("lang")
        self._titulo = tag == "title"

    def handle_data(self, data):
        if self._titulo and data.strip():
            self.tem_titulo = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._titulo = False


def verificar(site: Path, repo: str | None = None) -> list[str]:
    problemas = []
    modulos = json.loads((RAIZ / "laboratorios/modulos.json").read_text(encoding="utf-8"))[
        "modulos"
    ]
    obrigatorias = OBRIGATORIAS + [
        f"laboratorios/modulos/{m['id']}/index.html" for m in modulos if m["situacao"] == "pronto"
    ]
    problemas += [f"falta {p}" for p in obrigatorias if not (site / p).exists()]
    for pagina in sorted(site.rglob("*.html")):
        rel = pagina.relative_to(site).as_posix()
        c = Coletor()
        c.feed(pagina.read_text(encoding="utf-8"))
        if c.lang != "pt-BR":
            problemas.append(f"{rel}: lang={c.lang!r}")
        if not c.tem_titulo:
            problemas.append(f"{rel}: sem <title>")
        if c.h1 != 1:
            problemas.append(f"{rel}: {c.h1} elementos h1")
        for ref in c.refs:
            u = urlparse(ref)
            if u.scheme in ("http", "https"):
                if re.match(
                    r"(github\.com|colab\.research\.google\.com|mybinder\.org)$", u.netloc
                ):
                    if repo is None or f"/{repo}/" not in ref.replace("/gh/", "/") + "/":
                        problemas.append(f"{rel}: link externo sem repositório configurado: {ref}")
                continue
            if u.scheme or ref.startswith(("#", "//", "data:")):
                continue
            alvo = (pagina.parent / unquote(u.path)).resolve()
            if not alvo.exists() or not alvo.is_relative_to(site.resolve()):
                problemas.append(f"{rel}: link quebrado {ref}")
    return problemas


def main() -> int:
    args = sys.argv[1:]
    repo = None
    if "--repositorio" in args:
        k = args.index("--repositorio")
        repo = args[k + 1]
        del args[k : k + 2]
    repo = repo or json.loads((RAIZ / "site/config.json").read_text(encoding="utf-8")).get(
        "repositorio"
    )
    site = Path(args[0] if args else RAIZ / "_site")
    if not site.is_dir():
        print(f"pasta {site} não existe: rode scripts/construir_site.py")
        return 1
    problemas = verificar(site, repo)
    n = sum(1 for _ in site.rglob("*.html"))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(
                f"### Verificação do portal\n\n{n} páginas HTML; {len(problemas)} problema(s).\n\n"
            )
            f.writelines(f"- {p}\n" for p in problemas[:50])
    for p in problemas:
        print("  -", p)
    print(f"{n} páginas verificadas; {len(problemas)} problema(s).")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
