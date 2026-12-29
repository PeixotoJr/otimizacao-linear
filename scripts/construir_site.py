"""Constrói o portal da disciplina (GitHub Pages) a partir do conteúdo do repositório.

Uso:
    python scripts/construir_site.py                 # gera _site/ e laboratorios/index.html
    python scripts/construir_site.py --saida pasta   # outra pasta de saída
    python scripts/construir_site.py --verificar     # falha se laboratorios/index.html
                                                     # estiver desatualizado
    python scripts/construir_site.py --repositorio dono/otimizacao-linear --ramo main
                                                     # ativa links GitHub/Colab/Binder (CI)

Fonte única: os README.md e documentos Markdown do repositório. O gerador
- converte Markdown em HTML (equações $...$ preservadas para o KaTeX);
- copia laboratórios, instâncias, scripts e notebooks dos exemplos e, se já
  compilados, os PDFs dos slides;
- reescreve cada link relativo para a página ou arquivo publicado correspondente.
  Um link para algo que não é publicado vira link para o GitHub se
  `site/config.json` tiver `repositorio`; caso contrário, o texto fica sem link.
  Assim o portal nunca tem links quebrados (conferido por tests/validacao/test_site.py).
"""

from __future__ import annotations

import argparse
import html
import json
import posixpath
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

import markdown

RAIZ = Path(__file__).resolve().parents[1]
CONFIG_ARQUIVO = json.loads((RAIZ / "site" / "config.json").read_text(encoding="utf-8"))
CONFIG = dict(CONFIG_ARQUIVO)  # --repositorio/--ramo substituem estes valores (CI)
MODULOS = json.loads((RAIZ / "laboratorios" / "modulos.json").read_text(encoding="utf-8"))[
    "modulos"
]

AREAS = [  # (rótulo, página) — as 11 áreas do portal
    ("Início", "index.html"),
    ("Plano de ensino", "plano-de-ensino.html"),
    ("Conteúdo", "conteudo.html"),
    ("Aulas", "aulas/index.html"),
    ("Python", "codigos/index.html"),
    ("Dados", "dados/index.html"),
    ("Laboratórios", "laboratorios/index.html"),
    ("Exercícios", "exercicios/index.html"),
    ("Projetos", "projetos.html"),
    ("Avaliações", "avaliacoes.html"),
    ("Referências", "referencias.html"),
]

TOPICOS = sorted((RAIZ / "aulas").glob("*/t[0-9][0-9]-*"), key=lambda p: p.name)
PARTES = {
    "parte-1-fundamentos": "Parte 1 — Fundamentos de PO e modelagem",
    "parte-2-otimizacao-linear": "Parte 2 — Otimização linear",
    "parte-3-otimizacao-inteira": "Parte 3 — Otimização linear inteira",
    "parte-4-redes": "Parte 4 — Otimização em redes",
}


# ---------------------------------------------------------------------------
# Markdown com equações
# ---------------------------------------------------------------------------

MATH = re.compile(r"(\$\$.+?\$\$|(?<![\\$])\$(?!\s)[^$\n]+?(?<!\s)\$)", re.S)


def md_para_html(texto: str) -> str:
    """Converte Markdown preservando $...$ e $$...$$ para o KaTeX (auto-render)."""
    guardados: list[str] = []

    def guardar(m: re.Match) -> str:
        guardados.append(m.group(0))
        return f"\u0000MATH{len(guardados) - 1}\u0000"

    # não mexe em equações dentro de blocos de código
    partes = re.split(r"(```.*?```|`[^`\n]*`)", texto, flags=re.S)
    partes = [p if p.startswith("`") else MATH.sub(guardar, p) for p in partes]
    corpo = markdown.markdown(
        "".join(partes),
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
        output_format="html",
    )
    corpo = re.sub(
        "\u0000MATH(\\d+)\u0000",
        lambda m: html.escape(guardados[int(m.group(1))], quote=False),
        corpo,
    )
    corpo = re.sub(r"<table>", '<div class="tabela-rolavel"><table>', corpo)
    return corpo.replace("</table>", "</table></div>")


def titulo_md(texto: str, padrao: str) -> str:
    m = re.search(r"^#\s+(.+)$", texto, re.M)
    return re.sub(r"[*`]", "", m.group(1)).strip() if m else padrao


# ---------------------------------------------------------------------------
# Mapa repositório -> portal e reescrita de links
# ---------------------------------------------------------------------------


@dataclass
class Portal:
    saida: Path
    paginas: dict[str, str] = field(default_factory=dict)  # caminho no repo -> caminho no site
    copias: dict[str, str] = field(default_factory=dict)  # arquivo do repo copiado -> site
    sem_link: list[tuple[str, str]] = field(default_factory=list)

    def destino(self, alvo_repo: str) -> str | None:
        alvo_repo = alvo_repo.rstrip("/")
        for cand in (alvo_repo, f"{alvo_repo}/README.md", f"{alvo_repo}/index.html"):
            if cand in self.paginas:
                return self.paginas[cand]
            if cand in self.copias:
                return self.copias[cand]
        return None

    def reescrever(self, conteudo: str, origem_repo: str, pagina_site: str) -> str:
        """Reescreve href/src relativos de `conteudo` (HTML) gerado a partir de `origem_repo`."""
        base_repo = posixpath.dirname(origem_repo)
        base_site = posixpath.dirname(pagina_site)

        def trocar(m: re.Match) -> str:
            attr, aspas, url = m.group(1), m.group(2), html.unescape(m.group(3))
            if re.match(r"^(?:[a-z]+:|#|//|data:)", url):
                return m.group(0)
            caminho, _, ancora = url.partition("#")
            alvo = (
                posixpath.normpath(posixpath.join(base_repo, caminho)) if caminho else origem_repo
            )
            dest = self.destino(alvo)
            if dest is None and CONFIG.get("repositorio") and (RAIZ / alvo).exists():
                tipo = "tree" if (RAIZ / alvo).is_dir() else "blob"
                url_gh = f"https://github.com/{CONFIG['repositorio']}/{tipo}/{CONFIG.get('ramo', 'main')}/{alvo}"
                return f"{attr}={aspas}{html.escape(url_gh)}{aspas}"
            if dest is None:
                self.sem_link.append((origem_repo, alvo))
                return f"data-sem-link={aspas}{html.escape(alvo)}{aspas}"
            rel = posixpath.relpath(dest, base_site or ".")
            return f"{attr}={aspas}{html.escape(rel + ('#' + ancora if ancora else ''))}{aspas}"

        novo = re.sub(r'\b(href|src)=(["\'])([^"\']*)\2', trocar, conteudo)
        # <a data-sem-link=...>texto</a> -> <span class="sem-link">texto</span>
        return re.sub(
            r'<a ([^>]*?)data-sem-link=(["\'])[^"\']*\2([^>]*)>(.*?)</a>',
            r'<span class="sem-link" title="não publicado no portal">\4</span>',
            novo,
            flags=re.S,
        )


# ---------------------------------------------------------------------------
# Página
# ---------------------------------------------------------------------------


def layout(pagina: str, titulo: str, corpo: str, area: str, descricao: str = "") -> str:
    raiz = posixpath.relpath(".", posixpath.dirname(pagina) or ".")
    pre = "" if raiz == "." else raiz + "/"
    atual = ' aria-current="page"'
    nav = "\n".join(
        f'<li><a href="{pre}{href}"{atual if rot == area else ""}>{rot}</a></li>'
        for rot, href in AREAS
    )
    desc = html.escape(
        descricao or "Otimização Linear — material didático, códigos e laboratórios."
    )
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)} — Otimização Linear</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="{pre}laboratorios/assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="{pre}laboratorios/css/base.css">
<link rel="stylesheet" href="{pre}css/portal.css">
<script defer src="{pre}laboratorios/assets/vendor/katex/katex.min.js"></script>
<script defer src="{pre}laboratorios/assets/vendor/katex/contrib/auto-render.min.js"></script>
<script defer src="{pre}js/portal.js"></script>
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
 <div class="topo__barra">
  <a class="topo__marca" href="{pre}index.html"><img src="{pre}assets/unifor-simbolo.png" alt="" width="34" height="34"> OTIMIZAÇÃO LINEAR <small>UNIFOR</small></a>
  <button class="topo__menu" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav id="menu" aria-label="Áreas do portal"><ul>
{nav}
  </ul></nav>
 </div>
</header>
<main id="conteudo">
{corpo}
</main>
<footer class="rodape"><div>
 <p><img class="rodape__marca" src="{pre}assets/unifor-marca.png" alt="Universidade de Fortaleza" width="213" height="60"></p>
 <p>Disciplina Otimização Linear — Universidade de Fortaleza (UNIFOR). Livro-base: Arenales, Armentano, Morabito e Yanasse, <i>Pesquisa Operacional para Cursos de Engenharia</i> (Elsevier/ABEPRO, 2011). O livro não é distribuído aqui.</p>
 <p>Código sob <a href="{pre}licenca.html">licença MIT</a>; material didático conforme <a href="{pre}licenca-conteudo.html">LICENSE-CONTEUDO</a>. <a href="{pre}conduta.html">Código de conduta</a> · <a href="{pre}contribuir.html">Como contribuir</a>. Marca UNIFOR de uso institucional.</p>
</div></footer>
</body>
</html>
"""


def escrever(
    portal: Portal,
    pagina: str,
    titulo: str,
    corpo: str,
    area: str,
    origem: str | None = None,
    descricao: str = "",
) -> None:
    if origem:
        corpo = portal.reescrever(corpo, origem, pagina)
    destino = portal.saida / pagina
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(layout(pagina, titulo, corpo, area, descricao), encoding="utf-8")


def migalhas(*itens: tuple[str, str | None]) -> str:
    partes = [f'<a href="{h}">{html.escape(t)}</a>' if h else html.escape(t) for t, h in itens]
    return f'<p class="migalhas">{" › ".join(partes)}</p>'


# ---------------------------------------------------------------------------
# Conteúdo
# ---------------------------------------------------------------------------


def ler(rel: str) -> str:
    return (RAIZ / rel).read_text(encoding="utf-8")


def info_topico(pasta: Path) -> dict:
    texto = (pasta / "README.md").read_text(encoding="utf-8")
    cod = pasta.name[:3].upper()
    titulo = titulo_md(texto, cod).split("—", 1)[-1].strip()
    livro = re.search(r"\*\*Livro-base:\*\*\s*(.+)", texto)
    return {
        "cod": cod,
        "n": int(cod[1:]),
        "pasta": pasta,
        "rel": pasta.relative_to(RAIZ).as_posix(),
        "titulo": titulo,
        "livro": livro.group(1).strip() if livro else "",
        "parte": pasta.parent.name,
        "texto": texto,
    }


def secoes_livro(livro: str) -> str:
    """'Arenales et al. (2011), Seções 2.7 (pp. 93–98).' -> 'Seções 2.7'."""
    return re.sub(r" ?\(pp?\..*?\)", "", livro).replace("Arenales et al. (2011), ", "").rstrip(".")


def labs_do_topico(cod: str) -> list[dict]:
    return [m for m in MODULOS if m["topico"] == cod]


def link_lab(m: dict, pre: str) -> str:
    if m["situacao"] == "pronto":
        return f'<a href="{pre}laboratorios/modulos/{m["id"]}/index.html">{html.escape(m["titulo"])}</a>'
    return f'{html.escape(m["titulo"])} <span class="etiqueta etiqueta--dev">em desenvolvimento</span>'


def copiar(portal: Portal, rel: str, destino: str | None = None) -> str:
    destino = destino or rel
    alvo = portal.saida / destino
    alvo.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(RAIZ / rel, alvo)
    portal.copias[rel] = destino
    return destino


def copiar_arvore(
    portal: Portal,
    rel: str,
    ignorar=("testes", "node_modules", "package.json", "package-lock.json", "eslint.config.js"),
) -> None:
    origem = RAIZ / rel
    for arq in sorted(origem.rglob("*")):
        if arq.is_dir() or any(p in ignorar for p in arq.relative_to(origem).parts):
            continue
        copiar(portal, arq.relative_to(RAIZ).as_posix())


def registrar_paginas(portal: Portal, topicos: list[dict]) -> None:
    """Registra antes de escrever, para que todos os links possam ser resolvidos."""
    p = portal.paginas
    p["README.md"] = "index.html"
    p["docs/plano-de-ensino.md"] = "plano-de-ensino.html"
    p["docs/index.md"] = "plano-de-ensino.html"
    for doc in (
        "objetivos-aprendizagem",
        "metodologia",
        "notacao",
        "convencoes-de-sinal",
        "faq",
        "publicacao",
        "manutencao",
        "verificacao-bibliografica",
        "entrega-final",
    ):
        p[f"docs/{doc}.md"] = f"docs/{doc}.html"
    p["docs/referencias.md"] = "referencias.html"
    p["aulas/README.md"] = "aulas/index.html"
    p["python/README.md"] = "codigos/index.html"
    p["dados/README.md"] = "dados/index.html"
    p["dados/livro/README.md"] = "dados/livro.html"
    p["exercicios/README.md"] = "exercicios/index.html"
    p["projetos/README.md"] = "projetos.html"
    p["avaliacoes/README.md"] = "avaliacoes.html"
    p["LICENSE-CONTEUDO.md"] = "licenca-conteudo.html"
    p["LICENSE"] = "licenca.html"
    p["CODE_OF_CONDUCT.md"] = "conduta.html"
    p["CONTRIBUTING.md"] = "contribuir.html"
    p["CHANGELOG.md"] = "historico.html"
    p["laboratorios/README.md"] = "laboratorios/index.html"
    p["laboratorios/index.html"] = "laboratorios/index.html"
    for t in topicos:
        p[f"{t['rel']}/README.md"] = f"aulas/{t['cod'].lower()}.html"
        p[f"python/topicos/{t['cod'].lower()}/README.md"] = f"codigos/{t['cod'].lower()}.html"
    for arq in sorted((RAIZ / "exercicios").glob("*/E*.md")):
        rel = arq.relative_to(RAIZ).as_posix()
        p[rel] = "exercicios/" + rel.split("/", 1)[1].replace(".md", ".html")


def recursos_topico(t: dict, pre: str) -> str:
    cod = t["cod"].lower()
    itens = []
    deck = re.search(
        r"\[`(slides/cap\d\d/[^`]+\.tex)`\]\([^)]*\) — páginas ([^\n]+?) do PDF", t["texto"]
    )
    if deck:
        pdf = deck.group(1).replace(".tex", ".pdf")
        pdf_site = f"slides/{Path(pdf).name}"
        if (RAIZ / pdf).exists():
            itens.append(
                f'<li><strong>Slides:</strong> <a href="{pre}{pdf_site}">PDF do deck</a>, páginas {html.escape(deck.group(2))}.</li>'
            )
        else:
            itens.append(
                f"<li><strong>Slides:</strong> deck <code>{deck.group(1)}</code>, páginas {html.escape(deck.group(2))} (PDF gerado por <code>scripts/compilar-beamer.sh</code>).</li>"
            )
    nb = f"python/topicos/{cod}/exemplo.ipynb"
    links_nb = [
        f'<a href="{pre}{nb}" download>baixar notebook</a>',
        f'<a href="{pre}python/topicos/{cod}/exemplo.py" download>script</a>',
        f'<a href="{pre}codigos/{cod}.html">página do exemplo</a>',
    ]
    if CONFIG.get("repositorio"):
        repo, ramo = CONFIG["repositorio"], CONFIG.get("ramo", "main")
        # O Colab abre só o notebook: exige a célula de ambiente, criada por
        # scripts/gerar_notebooks.py quando o repositório está em site/config.json.
        # O Binder monta o repositório inteiro e funciona com o repositório do CI.
        if CONFIG_ARQUIVO.get("repositorio") == repo:
            links_nb.append(
                f'<a href="https://colab.research.google.com/github/{repo}/blob/{ramo}/{nb}">abrir no Google Colab</a>'
            )
        links_nb.append(
            f'<a href="https://mybinder.org/v2/gh/{repo}/{ramo}?labpath={nb}">abrir no Binder</a>'
        )
    itens.append(f"<li><strong>Python:</strong> {' · '.join(links_nb)}.</li>")
    labs = labs_do_topico(t["cod"])
    itens.append(
        "<li><strong>Laboratório:</strong> "
        + ("; ".join(link_lab(m, pre) for m in labs) if labs else "—")
        + ".</li>"
    )
    if not CONFIG.get("repositorio"):
        itens.append(
            '<li class="nota">Os botões do Google Colab e do Binder aparecem depois que o repositório for publicado no GitHub (campo <code>repositorio</code> em <code>site/config.json</code>).</li>'
        )
    elif not CONFIG_ARQUIVO.get("repositorio"):
        itens.append(
            '<li class="nota">O botão do Google Colab aparece quando o repositório estiver em <code>site/config.json</code> e os notebooks forem regenerados (<code>scripts/gerar_notebooks.py</code>).</li>'
        )
    return f'<aside class="recursos" aria-labelledby="rec-{cod}"><h2 id="rec-{cod}">Recursos do tópico</h2><ul>{"".join(itens)}</ul></aside>'


def pagina_md(
    portal: Portal,
    rel: str,
    pagina: str,
    area: str,
    trilha: list[tuple[str, str | None]] | None = None,
    antes: str = "",
    depois: str = "",
) -> None:
    texto = ler(rel)
    pre = posixpath.relpath(".", posixpath.dirname(pagina) or ".")
    pre = "" if pre == "." else pre + "/"
    titulo = titulo_md(texto, area)
    convertido = portal.reescrever(
        md_para_html(texto), rel, pagina
    )  # só o conteúdo vindo do repositório
    corpo = (
        (migalhas(*[(t, (pre + h) if h else None) for t, h in trilha]) if trilha else "")
        + antes
        + convertido
        + depois
    )
    escrever(portal, pagina, titulo, corpo, area)


def construir(saida: Path) -> Portal:
    if saida.exists():
        shutil.rmtree(saida)
    saida.mkdir(parents=True)
    portal = Portal(saida)
    topicos = [info_topico(p) for p in TOPICOS]

    # arquivos estáticos do portal e cópias publicadas
    for arq in ("css/portal.css", "js/portal.js"):
        copiar(portal, f"site/{arq}", arq)
    copiar(portal, "site/assets/unifor-simbolo.png", "assets/unifor-simbolo.png")
    copiar(portal, "site/assets/unifor-marca.png", "assets/unifor-marca.png")
    (saida / ".nojekyll").write_text("", encoding="utf-8")
    copiar_arvore(portal, "laboratorios")
    for arq in sorted((RAIZ / "dados" / "didaticos").glob("*.json")):
        copiar(portal, arq.relative_to(RAIZ).as_posix())
    for t in topicos:
        cod = t["cod"].lower()
        for nome in ("exemplo.py", "exemplo.ipynb"):
            copiar(portal, f"python/topicos/{cod}/{nome}")
    for pdf in sorted((RAIZ / "slides").glob("cap0*/*.pdf")):
        copiar(portal, pdf.relative_to(RAIZ).as_posix(), f"slides/{pdf.name}")
    copiar(portal, "exercicios/gabaritos/calcular_gabaritos.py")
    copiar(portal, "docs/livro-base-referencias.json")
    copiar(portal, "site/config.json")
    registrar_paginas(portal, topicos)

    # ---- Início
    cartoes = "".join(
        f'<li class="cartao"><h3><a href="{h}">{r}</a></h3><p>{d}</p></li>'
        for r, h, d in [
            (
                "Plano de ensino",
                "plano-de-ensino.html",
                "Ementa, objetivos, metodologia e avaliação.",
            ),
            (
                "Conteúdo programático",
                "conteudo.html",
                "16 tópicos em 4 partes, com as seções do livro.",
            ),
            (
                "Aulas",
                "aulas/index.html",
                "Uma página por tópico: slides, notebook, exercícios e laboratório.",
            ),
            (
                "Códigos em Python",
                "codigos/index.html",
                "Pacote <code>otimizacao</code> e um exemplo executável por tópico.",
            ),
            (
                "Instâncias e dados",
                "dados/index.html",
                "Instâncias didáticas em JSON com dicionário e solução de referência.",
            ),
            (
                "Laboratórios interativos",
                "laboratorios/index.html",
                "Simplex, sensibilidade, <i>branch-and-bound</i> e redes passo a passo.",
            ),
            (
                "Exercícios",
                "exercicios/index.html",
                "Exercícios autorais com gabarito verificado por teste.",
            ),
            ("Projetos", "projetos.html", "Projetos de modelagem com dados."),
            ("Avaliações", "avaliacoes.html", "Listas, quizzes, provas-modelo e rubricas."),
            (
                "Referências",
                "referencias.html",
                "Livro-base, bibliografia complementar e <i>software</i>.",
            ),
        ]
    )
    prontos = sum(m["situacao"] == "pronto" for m in MODULOS)
    trilha = " → ".join(
        [
            "Problema",
            "Modelo",
            "Geometria",
            "Algoritmo",
            "Python",
            "Dualidade e sensibilidade",
            "Simulação",
            "Interpretação",
            "Exercícios",
            "Avaliação",
        ]
    )
    inicio = f"""
<section class="destaque">
 <h1>OTIMIZAÇÃO LINEAR</h1>
 <p class="subtitulo">Da decisão ao modelo: aprendendo a formular, resolver e interpretar problemas de otimização.</p>
 <p class="trilha" aria-label="Percurso de aprendizagem">{trilha}</p>
 <p class="linha-botoes"><a class="botao" href="aulas/index.html">Começar pelas aulas</a> <a class="botao botao--sec" href="laboratorios/index.html">Abrir os laboratórios</a></p>
</section>
<h2>Áreas do portal</h2>
<ul class="cartoes">{cartoes}</ul>
<h2>Situação do material</h2>
<ul>
 <li>16 de 16 tópicos com página, slides (Caps. 1 a 4) e exemplo Python com saída verificada.</li>
 <li>{prontos} de {len(MODULOS)} laboratórios interativos prontos; os demais estão em desenvolvimento.</li>
 <li>Projetos e avaliações: em desenvolvimento.</li>
</ul>
"""
    escrever(portal, "index.html", "Início", inicio, "Início")

    # ---- Plano de ensino (+ documentos)
    docs_lista = "".join(
        f'<li><a href="docs/{d}.html">{n}</a></li>'
        for d, n in [
            ("objetivos-aprendizagem", "Objetivos de aprendizagem"),
            ("metodologia", "Metodologia"),
            ("notacao", "Notação do livro-base"),
            ("convencoes-de-sinal", "Convenções de sinal (livro, PuLP, SciPy)"),
            ("faq", "Perguntas frequentes"),
            ("publicacao", "Publicação no GitHub e no GitHub Pages"),
            ("manutencao", "Manutenção do repositório"),
            ("verificacao-bibliografica", "Verificação bibliográfica"),
            ("entrega-final", "Entrega final (Fase 5)"),
        ]
    )
    pagina_md(
        portal,
        "docs/plano-de-ensino.md",
        "plano-de-ensino.html",
        "Plano de ensino",
        depois=f"<h2>Documentos da disciplina</h2><ul>{docs_lista}</ul>",
    )
    for doc in (
        "objetivos-aprendizagem",
        "metodologia",
        "notacao",
        "convencoes-de-sinal",
        "faq",
        "publicacao",
        "manutencao",
        "verificacao-bibliografica",
        "entrega-final",
    ):
        pagina_md(
            portal,
            f"docs/{doc}.md",
            f"docs/{doc}.html",
            "Plano de ensino",
            trilha=[
                ("Plano de ensino", "plano-de-ensino.html"),
                (titulo_md(ler(f"docs/{doc}.md"), doc), None),
            ],
        )

    # ---- Conteúdo programático
    linhas = []
    for parte, nome in PARTES.items():
        linhas.append(f'<tr class="parte"><th colspan="4" scope="colgroup">{nome}</th></tr>')
        for t in (x for x in topicos if x["parte"] == parte):
            labs = labs_do_topico(t["cod"])
            lab = "; ".join(link_lab(m, "") for m in labs) if labs else "—"
            linhas.append(
                f'<tr><th scope="row"><a href="aulas/{t["cod"].lower()}.html">OTL-{t["cod"]}</a></th>'
                f"<td>{html.escape(t['titulo'])}</td><td>{html.escape(secoes_livro(t['livro']))}</td><td>{lab}</td></tr>"
            )
    conteudo = f"""<h1>Conteúdo programático</h1>
<p>A disciplina segue os Capítulos 1 a 4 de Arenales et al. (2011), com o Capítulo 2 como eixo central. Os Capítulos 5 a 7 (programação dinâmica e filas) não fazem parte desta disciplina.</p>
<div class="tabela-rolavel"><table><caption class="sr-only">Tópicos, seções do livro e laboratórios</caption>
<thead><tr><th scope="col">Tópico</th><th scope="col">Conteúdo</th><th scope="col">Seções do livro</th><th scope="col">Laboratório</th></tr></thead>
<tbody>{"".join(linhas)}</tbody></table></div>"""
    escrever(portal, "conteudo.html", "Conteúdo programático", conteudo, "Conteúdo")

    # ---- Aulas
    blocos = []
    for parte, nome in PARTES.items():
        itens = "".join(
            f'<li class="cartao"><span class="etiqueta">OTL-{t["cod"]}</span><h3><a href="{t["cod"].lower()}.html">{html.escape(t["titulo"])}</a></h3><p>{html.escape(t["livro"])}</p></li>'
            for t in topicos
            if t["parte"] == parte
        )
        blocos.append(f'<h2>{nome}</h2><ul class="cartoes">{itens}</ul>')
    escrever(
        portal,
        "aulas/index.html",
        "Aulas",
        "<h1>Aulas</h1><p>Cada tópico tem ementa, seções do livro, objetivos, conceitos e equações, slides, código, instâncias, exercícios e laboratório.</p>"
        + "".join(blocos),
        "Aulas",
    )
    for k, t in enumerate(topicos):
        pag = f"aulas/{t['cod'].lower()}.html"
        ant = topicos[k - 1] if k else None
        prox = topicos[k + 1] if k + 1 < len(topicos) else None
        navegacao = (
            '<nav class="paginacao" aria-label="Tópicos vizinhos">'
            + (
                f'<a href="{ant["cod"].lower()}.html">← OTL-{ant["cod"]}: {html.escape(ant["titulo"])}</a>'
                if ant
                else "<span></span>"
            )
            + (
                f'<a href="{prox["cod"].lower()}.html">OTL-{prox["cod"]}: {html.escape(prox["titulo"])} →</a>'
                if prox
                else ""
            )
            + "</nav>"
        )
        artigo = portal.reescrever(md_para_html(t["texto"]), f"{t['rel']}/README.md", pag)
        corpo = (
            migalhas(("Aulas", "index.html"), (f"OTL-{t['cod']}", None))
            + '<div class="topico-grade"><article>'
            + artigo
            + "</article>"
            + recursos_topico(t, "../")
            + "</div>"
            + navegacao
        )
        escrever(
            portal,
            pag,
            f"OTL-{t['cod']} — {t['titulo']}",
            corpo,
            "Aulas",
            descricao=f"{t['titulo']} ({t['livro']})",
        )

    # ---- Códigos
    lista = "".join(
        f'<li><a href="{t["cod"].lower()}.html">OTL-{t["cod"]} — {html.escape(t["titulo"])}</a></li>'
        for t in topicos
    )
    pagina_md(
        portal,
        "python/README.md",
        "codigos/index.html",
        "Python",
        depois=f"<h2>Exemplos por tópico</h2><ul>{lista}</ul>",
    )
    for t in topicos:
        cod = t["cod"].lower()
        downloads = (
            f'<p class="linha-botoes"><a class="botao" href="../python/topicos/{cod}/exemplo.ipynb" download>Baixar notebook</a> '
            f'<a class="botao botao--sec" href="../python/topicos/{cod}/exemplo.py" download>Baixar script</a> '
            f'<a class="botao botao--sec" href="../aulas/{cod}.html">Página do tópico</a></p>'
        )
        pagina_md(
            portal,
            f"python/topicos/{cod}/README.md",
            f"codigos/{cod}.html",
            "Python",
            trilha=[("Python", "codigos/index.html"), (f"OTL-{t['cod']}", None)],
            antes=downloads,
        )

    # ---- Dados, exercícios, projetos, avaliações, referências, licença
    pagina_md(portal, "dados/README.md", "dados/index.html", "Dados")
    pagina_md(
        portal,
        "dados/livro/README.md",
        "dados/livro.html",
        "Dados",
        trilha=[("Dados", "dados/index.html"), ("Dados do livro-base", None)],
    )
    pagina_md(portal, "exercicios/README.md", "exercicios/index.html", "Exercícios")
    for arq in sorted((RAIZ / "exercicios").glob("*/E*.md")):
        rel = arq.relative_to(RAIZ).as_posix()
        pagina_md(
            portal,
            rel,
            portal.paginas[rel],
            "Exercícios",
            trilha=[("Exercícios", "exercicios/index.html"), (arq.stem[:3], None)],
        )
    pagina_md(portal, "projetos/README.md", "projetos.html", "Projetos")
    pagina_md(portal, "avaliacoes/README.md", "avaliacoes.html", "Avaliações")
    pagina_md(portal, "docs/referencias.md", "referencias.html", "Referências")
    pagina_md(portal, "LICENSE-CONTEUDO.md", "licenca-conteudo.html", "Início")
    pagina_md(portal, "CODE_OF_CONDUCT.md", "conduta.html", "Início")
    pagina_md(portal, "CONTRIBUTING.md", "contribuir.html", "Início")
    pagina_md(portal, "CHANGELOG.md", "historico.html", "Início")
    escrever(
        portal,
        "licenca.html",
        "Licença do código (MIT)",
        f"<h1>Licença do código (MIT)</h1><pre>{html.escape(ler('LICENSE'))}</pre>",
        "Início",
    )

    # ---- Laboratórios: índice (também versionado em laboratorios/index.html)
    (saida / "laboratorios" / "index.html").write_text(indice_labs(portal=True), encoding="utf-8")
    # links dentro das páginas dos laboratórios (escritos com caminhos do repositório)
    for arq in sorted((saida / "laboratorios" / "modulos").glob("*/index.html")):
        rel = arq.relative_to(saida).as_posix()
        arq.write_text(
            portal.reescrever(arq.read_text(encoding="utf-8"), rel, rel), encoding="utf-8"
        )
    return portal


def indice_labs(portal: bool = False) -> str:
    """Índice dos laboratórios. No repositório, os links do topo apontam para o README."""
    topicos = {info_topico(p)["cod"]: info_topico(p) for p in TOPICOS}
    cartoes = []
    for m in MODULOS:
        t = topicos[m["topico"]]
        destino_topico = (
            f"../aulas/{m['topico'].lower()}.html" if portal else f"../{t['rel']}/README.md"
        )
        titulo = (
            f'<a href="modulos/{m["id"]}/index.html">{html.escape(m["titulo"])}</a>'
            if m["situacao"] == "pronto"
            else html.escape(m["titulo"])
        )
        etiqueta = (
            ""
            if m["situacao"] == "pronto"
            else ' <span class="etiqueta etiqueta--dev">em desenvolvimento</span>'
        )
        cartoes.append(
            f'<li class="cartao"><span class="etiqueta">OTL-{m["topico"]} · {html.escape(m["livro"])}</span>'
            f"<h3>{titulo}{etiqueta}</h3><p>{html.escape(m['resumo'])}</p>"
            f'<p><a href="{destino_topico}">Tópico OTL-{m["topico"]}</a></p></li>'
        )
    inicio = "../index.html" if portal else "../README.md"
    prontos = sum(m["situacao"] == "pronto" for m in MODULOS)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Laboratórios interativos — Otimização Linear</title>
<meta name="description" content="Laboratórios interativos de otimização linear: simplex, sensibilidade, branch-and-bound e redes.">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="css/base.css">
<link rel="stylesheet" href="css/lab.css">
<script type="module" src="js/ui/pagina.js"></script>
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
 <div class="topo__barra">
  <a class="topo__marca" href="index.html">Laboratórios <small>Otimização Linear · UNIFOR</small></a>
  <button class="topo__menu" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
  <nav id="menu" aria-label="Navegação"><ul><li><a href="{inicio}">Portal da disciplina</a></li></ul></nav>
 </div>
</header>
<main id="conteudo">
<h1>Laboratórios interativos</h1>
<p>Cada laboratório executa os algoritmos de verdade no navegador, passo a passo, com controle de velocidade e reinício. O núcleo de cálculo (<code>js/nucleo/</code>) usa frações exatas no simplex e no <i>branch-and-bound</i> e é validado contra o pacote Python <code>otimizacao</code>, o HiGHS e o NetworkX.</p>
<p>{prontos} de {len(MODULOS)} laboratórios prontos. Para usar a partir do repositório, sirva a pasta raiz por HTTP (por exemplo, <code>python -m http.server</code>) e abra <code>laboratorios/index.html</code>: os módulos JavaScript não carregam com <code>file://</code>.</p>
<ul class="cartoes">
{chr(10).join(cartoes)}
</ul>
</main>
<footer class="rodape"><div>Código sob licença MIT. Catálogo em <code>laboratorios/modulos.json</code>.</div></footer>
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--saida", default=str(RAIZ / "_site"))
    ap.add_argument("--verificar", action="store_true")
    ap.add_argument(
        "--repositorio",
        help="dono/nome no GitHub (substitui site/config.json; no CI: github.repository)",
    )
    ap.add_argument("--ramo", help="ramo publicado (padrão: o de site/config.json)")
    a = ap.parse_args()
    if a.repositorio:
        CONFIG["repositorio"] = a.repositorio
    if a.ramo:
        CONFIG["ramo"] = a.ramo
    indice = indice_labs(portal=False)
    arq = RAIZ / "laboratorios" / "index.html"
    if a.verificar:
        if not arq.exists() or arq.read_text(encoding="utf-8") != indice:
            sys.exit("laboratorios/index.html desatualizado: rode scripts/construir_site.py")
        print("laboratorios/index.html atualizado")
        return
    arq.write_text(indice, encoding="utf-8")
    portal = construir(Path(a.saida))
    n = sum(1 for _ in Path(a.saida).rglob("*.html"))
    print(
        f"portal gerado em {Path(a.saida).resolve().relative_to(RAIZ) if Path(a.saida).resolve().is_relative_to(RAIZ) else a.saida}: {n} páginas HTML"
    )
    if portal.sem_link:
        alvos = sorted({alvo for _, alvo in portal.sem_link})
        print(f"{len(alvos)} destino(s) não publicados ficaram como texto (sem link):")
        for alvo in alvos:
            print("  -", alvo)


if __name__ == "__main__":
    main()
