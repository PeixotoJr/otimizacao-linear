"""Higiene dos arquivos versionados e referências cruzadas entre eles.

Verifica: UTF-8 sem BOM e sem CRLF; nada vazio além de .gitkeep em pastas vazias;
nomes portáveis; nenhum arquivo grande; links das páginas HTML dos laboratórios
(no repositório) existentes; cada instância de dados/didaticos documentada no
dicionário e usada por algum código, teste ou laboratório; cada exercício listado.
"""

import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

RAIZ = Path(__file__).resolve().parents[2]
PASTAS_IGNORADAS = {
    ".venv",
    ".git",
    "node_modules",
    "_site",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    "otimizacao_linear.egg-info",
}
GERADOS = re.compile(
    r"slides/cap\d\d/.*\.(pdf|aux|log|nav|out|snm|toc|vrb|bbl|bcf|blg|run\.xml|biber\.txt)$"
    r"|^dados/livro/.*\.json$|^python/topicos/.*\.png$|relatorio-pytest\.xml$"
)
BINARIOS = {".png", ".pdf", ".woff2", ".ipynb"}


def versionados() -> list[Path]:
    arquivos = []
    for p in RAIZ.rglob("*"):
        rel = p.relative_to(RAIZ)
        if (
            p.is_dir()
            or PASTAS_IGNORADAS.intersection(rel.parts)
            or GERADOS.search(rel.as_posix())
        ):
            continue
        arquivos.append(p)
    return sorted(arquivos)


ARQUIVOS = versionados()
TEXTO = [p for p in ARQUIVOS if p.suffix not in BINARIOS - {".ipynb"}]


def test_codificacao_e_finais_de_linha():
    problemas = []
    for p in TEXTO:
        dados = p.read_bytes()
        if p.suffix in BINARIOS - {".ipynb"}:
            continue
        try:
            dados.decode("utf-8")
        except UnicodeDecodeError:
            problemas.append(f"{p.relative_to(RAIZ)}: não é UTF-8")
            continue
        if dados.startswith(b"\xef\xbb\xbf"):
            problemas.append(f"{p.relative_to(RAIZ)}: BOM")
        if b"\r\n" in dados:
            problemas.append(f"{p.relative_to(RAIZ)}: CRLF")
    assert not problemas, problemas


def test_sem_arquivos_vazios_e_gitkeep_so_em_pastas_vazias():
    for p in ARQUIVOS:
        if p.name == ".gitkeep":
            irmaos = [q for q in p.parent.iterdir() if q.name != ".gitkeep"]
            assert not irmaos, f"{p.relative_to(RAIZ)}: pasta já tem conteúdo"
        elif p.name != "__init__.py":
            assert p.stat().st_size > 0, f"{p.relative_to(RAIZ)} está vazio"


def test_nomes_portaveis_e_tamanho():
    for p in ARQUIVOS:
        rel = p.relative_to(RAIZ).as_posix()
        assert re.fullmatch(r"[A-Za-z0-9._/-]+", rel), f"nome não portável: {rel}"
        assert p.stat().st_size < 1_000_000, f"{rel}: {p.stat().st_size} bytes"


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        self.refs += [v for k, v in attrs if k in ("href", "src") and v]


def test_links_das_paginas_html_do_repositorio():
    quebrados = []
    for p in ARQUIVOS:
        if p.suffix != ".html" or "templates" in p.parts or "vendor" in p.parts:
            continue
        coletor = _Links()
        coletor.feed(p.read_text(encoding="utf-8"))
        for ref in coletor.refs:
            u = urlparse(ref)
            if u.scheme or ref.startswith(("#", "//", "data:")):
                continue
            if not (p.parent / unquote(u.path)).exists():
                quebrados.append(f"{p.relative_to(RAIZ)} -> {ref}")
    assert not quebrados, quebrados


def test_instancias_documentadas_e_usadas():
    dicionario = (RAIZ / "dados/README.md").read_text(encoding="utf-8")
    fontes = "\n".join(
        p.read_text(encoding="utf-8")
        for p in ARQUIVOS
        if p.suffix in (".py", ".js") and "vendor" not in p.parts
    )
    for inst in sorted((RAIZ / "dados/didaticos").glob("*.json")):
        assert f"`{inst.stem}`" in dicionario, f"{inst.stem} fora do dicionário de dados"
        assert f'"{inst.stem}"' in fontes or f"'{inst.stem}'" in fontes, f"{inst.stem} não é usado"


def test_exercicios_listados_no_indice():
    indice = (RAIZ / "exercicios/README.md").read_text(encoding="utf-8")
    for e in sorted((RAIZ / "exercicios").glob("nivel-*/E*.md")):
        assert e.relative_to(RAIZ / "exercicios").as_posix() in indice, e.name
