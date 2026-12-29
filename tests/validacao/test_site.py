"""Validação do portal (scripts/construir_site.py) e do catálogo dos laboratórios.

Constrói o portal numa pasta temporária e verifica: as 11 áreas e as 16 páginas de
tópico, links e recursos locais existentes em todas as páginas, requisitos básicos
de acessibilidade e o contraste da paleta (WCAG 2.1 AA).
"""

import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

import pytest

RAIZ = Path(__file__).resolve().parents[2]
MODULOS = json.loads((RAIZ / "laboratorios/modulos.json").read_text(encoding="utf-8"))["modulos"]


class Coletor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.ids, self.imgs, self.h1, self.lang, self.titulo = (
            [],
            set(),
            [],
            0,
            None,
            False,
        )
        self._em_titulo = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for chave in ("href", "src"):
            if a.get(chave):
                self.refs.append(a[chave])
        if tag == "img":
            self.imgs.append(a)
        if tag == "h1":
            self.h1 += 1
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._em_titulo = True

    def handle_data(self, data):
        if self._em_titulo and data.strip():
            self.titulo = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._em_titulo = False


@pytest.fixture(scope="module")
def site(tmp_path_factory) -> Path:
    saida = tmp_path_factory.mktemp("site")
    proc = subprocess.run(
        [sys.executable, str(RAIZ / "scripts/construir_site.py"), "--saida", str(saida)],
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert proc.returncode == 0, proc.stderr
    return saida


def paginas(site: Path) -> list[Path]:
    return sorted(site.rglob("*.html"))


def test_indice_dos_laboratorios_atualizado():
    proc = subprocess.run(
        [sys.executable, str(RAIZ / "scripts/construir_site.py"), "--verificar"],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_areas_e_topicos(site):
    for pagina in (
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
    ):
        assert (site / pagina).exists(), pagina
    assert len(list((site / "aulas").glob("t[0-9][0-9].html"))) == 16
    assert len(list((site / "codigos").glob("t[0-9][0-9].html"))) == 16
    inicio = (site / "index.html").read_text(encoding="utf-8")
    assert "OTIMIZAÇÃO LINEAR" in inicio
    assert (
        "Da decisão ao modelo: aprendendo a formular, resolver e interpretar problemas"
        " de otimização."
        in inicio
    )


def test_todos_os_links_locais_existem(site):
    quebrados = []
    for pag in paginas(site):
        c = Coletor()
        c.feed(pag.read_text(encoding="utf-8"))
        for ref in c.refs:
            u = urlparse(ref)
            if u.scheme or ref.startswith(("#", "//", "data:")):
                continue
            alvo = (pag.parent / unquote(u.path)).resolve()
            if not alvo.exists() or not alvo.is_relative_to(site.resolve()):
                quebrados.append(f"{pag.relative_to(site)} -> {ref}")
    assert not quebrados, "\n".join(quebrados[:30])


def test_sem_links_externos_inventados(site):
    """Sem repositório configurado, não pode haver links para GitHub, Colab ou Binder."""
    config = json.loads((RAIZ / "site/config.json").read_text(encoding="utf-8"))
    if config.get("repositorio"):
        pytest.skip("repositório configurado")
    for pag in paginas(site):
        texto = pag.read_text(encoding="utf-8")
        assert not re.search(r'href="https://(github\.com|colab\.research|mybinder)', texto), pag


def test_acessibilidade_basica(site):
    for pag in paginas(site):
        c = Coletor()
        c.feed(pag.read_text(encoding="utf-8"))
        nome = pag.relative_to(site)
        assert c.lang == "pt-BR", nome
        assert c.titulo, nome
        assert c.h1 == 1, f"{nome}: {c.h1} elementos h1"
        assert all("alt" in img for img in c.imgs), nome
        if "assets/vendor" not in str(nome):
            assert 'class="pular"' in pag.read_text(encoding="utf-8"), (
                f"{nome}: sem link para pular ao conteúdo"
            )


def test_catalogo_dos_laboratorios_corresponde_aos_arquivos():
    pastas = {p.name for p in (RAIZ / "laboratorios/modulos").iterdir() if p.is_dir()}
    for m in MODULOS:
        if m["situacao"] == "pronto":
            assert (RAIZ / f"laboratorios/modulos/{m['id']}/index.html").exists(), m["id"]
            assert (RAIZ / f"laboratorios/modulos/{m['id']}/lab.js").exists(), m["id"]
        else:
            assert m["situacao"] == "em desenvolvimento" and m["id"] not in pastas, m["id"]
    assert pastas <= {m["id"] for m in MODULOS}


def test_paginas_dos_laboratorios_tem_os_elementos_exigidos():
    """Conceito, entrada de dados, controles passo a passo, equações e relação com o curso."""
    for m in (m for m in MODULOS if m["situacao"] == "pronto"):
        texto = (RAIZ / f"laboratorios/modulos/{m['id']}/index.html").read_text(encoding="utf-8")
        for marca in (
            'class="conceito"',
            'id="controles"',
            'class="painel equacoes"',
            'id="resultado"',
            'class="painel relacionados"',
            "<textarea",
            'id="narracao"',
        ):
            if marca == "<textarea" and m["id"] == "fluxo-maximo":
                marca = 'id="arcos"'
            assert marca in texto, f"{m['id']}: falta {marca}"


def luminancia(hexa: str) -> float:
    canais = [int(hexa[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contraste(a: str, b: str) -> float:
    la, lb = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


@pytest.mark.parametrize(
    "texto, fundo",
    [
        ("#004af7", "#ffffff"),  # links (Anil) sobre branco
        ("#ffffff", "#132190"),  # cabeçalho
        ("#ffffff", "#004af7"),  # botão primário
        ("#132190", "#e4f2fe"),  # títulos de tabela sobre Gelo
        ("#0f1733", "#87b7fe"),  # texto sobre Azul claro (região factível)
        ("#3d4766", "#f4f8fe"),  # texto suave sobre fundo alternativo
        ("#b3261e", "#ffffff"),  # valores negativos
        ("#132190", "#fff3bf"),  # pivô destacado
    ],
)
def test_contraste_wcag_aa(texto, fundo):
    assert contraste(texto, fundo) >= 4.5, f"{texto} sobre {fundo}: {contraste(texto, fundo):.2f}"
