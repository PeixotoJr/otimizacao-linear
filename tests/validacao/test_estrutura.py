"""Valida a estrutura do repositório, os README dos tópicos e os links internos."""

import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
# _site: portal gerado por scripts/construir_site.py
IGNORAR = {".venv", ".git", "node_modules", ".pytest_cache", ".ruff_cache", "_site"}

ARQUIVOS_OBRIGATORIOS = [
    "README.md", "LICENSE", "LICENSE-CONTEUDO.md", "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md", "CHANGELOG.md", "CITATION.cff", ".gitignore",
    "pyproject.toml", "requirements.txt",
    "docs/index.md", "docs/plano-de-ensino.md", "docs/objetivos-aprendizagem.md",
    "docs/metodologia.md", "docs/notacao.md", "docs/convencoes-de-sinal.md",
    "docs/referencias.md", "docs/faq.md",
    "python/otimizacao/__init__.py",
    "scripts/executar-exemplos.sh", "scripts/compilar-beamer.sh",
    "scripts/validar-projeto.sh",
    ".github/PULL_REQUEST_TEMPLATE.md",
]

SECOES_README_TOPICO = [
    "## Ementa", "## Objetivos de aprendizagem", "## Pré-requisitos",
    "## Conceitos e equações principais", "## Hipóteses do modelo", "## Slides",
    "## Códigos Python", "## Instâncias utilizadas", "## Exercícios",
    "## Laboratório", "## Bibliografia",
]


def _markdowns():
    return [
        p for p in RAIZ.rglob("*.md")
        if not IGNORAR.intersection(p.relative_to(RAIZ).parts)
    ]


def _topicos():
    return sorted((RAIZ / "aulas").glob("parte-*/t[0-9][0-9]-*"))


@pytest.mark.parametrize("caminho", ARQUIVOS_OBRIGATORIOS)
def test_arquivo_obrigatorio_existe(caminho):
    assert (RAIZ / caminho).is_file(), f"Arquivo ausente: {caminho}"


def test_dezesseis_topicos_numerados():
    numeros = [int(p.name[1:3]) for p in _topicos()]
    assert numeros == list(range(1, 17))


@pytest.mark.parametrize("topico", _topicos(), ids=lambda p: p.name)
def test_readme_do_topico_completo(topico):
    texto = (topico / "README.md").read_text(encoding="utf-8")
    numero = int(topico.name[1:3])
    assert texto.startswith(f"# OTL-T{numero:02d} — ")
    faltando = [s for s in SECOES_README_TOPICO if s not in texto]
    assert not faltando, f"Seções ausentes: {faltando}"
    for sub in ("slides", "notas-de-aula", "exercicios"):
        assert (topico / sub).is_dir()


def test_readme_principal_lista_todos_os_topicos():
    texto = (RAIZ / "README.md").read_text(encoding="utf-8")
    for n in range(1, 17):
        assert f"OTL-T{n:02d}" in texto


LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


@pytest.mark.parametrize(
    "arquivo", _markdowns(), ids=lambda p: str(p.relative_to(RAIZ))
)
def test_links_internos_existem(arquivo):
    """Nenhum link relativo em Markdown pode apontar para arquivo inexistente."""
    quebrados = []
    for alvo in LINK.findall(arquivo.read_text(encoding="utf-8")):
        if alvo.startswith(("http://", "https://", "mailto:", "#")):
            continue
        caminho = (arquivo.parent / alvo.split("#")[0]).resolve()
        if not caminho.exists():
            quebrados.append(alvo)
    assert not quebrados, f"Links quebrados: {quebrados}"


def test_livro_base_nao_versionado():
    """Nenhum PDF do livro-base pode estar no repositório."""
    pdfs = [
        p for p in RAIZ.rglob("*.pdf")
        if not IGNORAR.intersection(p.relative_to(RAIZ).parts)
        and re.search(r"arenales|pesquisa_operacional", p.name, re.IGNORECASE)
    ]
    assert not pdfs, f"PDF do livro-base encontrado: {pdfs}"


def test_citation_cff_campos_minimos():
    texto = (RAIZ / "CITATION.cff").read_text(encoding="utf-8")
    for campo in ("cff-version:", "title:", "authors:", "version:", "license:"):
        assert campo in texto
