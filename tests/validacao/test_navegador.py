"""Abre o portal num navegador real (Playwright) e verifica que não há erros.

- todas as páginas do portal carregam sem erro de JavaScript nem recurso ausente;
- cada laboratório pronto é executado até o último passo, em todos os exemplos do
  seletor "exemplo" quando houver, sem erros, e termina com um resultado.

Opcional: requer `pip install playwright` e um Chromium (`playwright install chromium`)
ou o caminho de um Chrome em OTL_CHROME. Marcado como lento.
"""

import functools
import http.server
import json
import os
import subprocess
import sys
import threading
from pathlib import Path

import pytest

playwright = pytest.importorskip("playwright.sync_api")

RAIZ = Path(__file__).resolve().parents[2]
MODULOS = [
    m
    for m in json.loads((RAIZ / "laboratorios/modulos.json").read_text(encoding="utf-8"))[
        "modulos"
    ]
    if m["situacao"] == "pronto"
]
pytestmark = pytest.mark.lento


class _Silencioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture(scope="module")
def servidor(tmp_path_factory):
    saida = tmp_path_factory.mktemp("site")
    subprocess.run(
        [sys.executable, str(RAIZ / "scripts/construir_site.py"), "--saida", str(saida)],
        check=True,
        capture_output=True,
        timeout=300,
    )
    srv = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(_Silencioso, directory=str(saida))
    )
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}", saida
    srv.shutdown()


@pytest.fixture(scope="module")
def navegador():
    with playwright.sync_playwright() as p:
        try:
            nav = p.chromium.launch(
                executable_path=os.environ.get("OTL_CHROME") or None, args=["--no-sandbox"]
            )
        except Exception as erro:  # navegador não instalado
            pytest.skip(f"Chromium indisponível: {erro}")
        yield nav
        nav.close()


def abrir(navegador, url):
    pg = navegador.new_page(viewport={"width": 1280, "height": 900})
    erros = []
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.on("requestfailed", lambda r: erros.append(f"falhou {r.url}"))
    pg.on(
        "response", lambda r: erros.append(f"HTTP {r.status} {r.url}") if r.status >= 400 else None
    )
    pg.goto(url)
    pg.wait_for_load_state("networkidle")
    return pg, erros


def test_paginas_do_portal_sem_erros(servidor, navegador):
    base, saida = servidor
    problemas = []
    for arq in sorted(saida.rglob("*.html")):
        rel = arq.relative_to(saida).as_posix()
        if "/modulos/" in rel:
            continue
        pg, erros = abrir(navegador, f"{base}/{rel}")
        if erros:
            problemas.append(f"{rel}: {erros[:3]}")
        pg.close()
    assert not problemas, "\n".join(problemas)


@pytest.mark.parametrize("modulo", [m["id"] for m in MODULOS])
def test_laboratorio_executa_ate_o_fim(servidor, navegador, modulo):
    base, _ = servidor
    pg, erros = abrir(navegador, f"{base}/laboratorios/modulos/{modulo}/index.html")
    exemplos = (
        pg.eval_on_selector_all("#exemplo option", "os => os.map(o => o.value)")
        if pg.query_selector("#exemplo")
        else [None]
    )
    for ex in exemplos:
        if ex is not None:
            pg.select_option("#exemplo", ex)
            pg.wait_for_timeout(150)
        for _ in range(200):
            if pg.is_disabled("[data-acao=avancar]"):
                break
            pg.click("[data-acao=avancar]")
        assert pg.text_content("#resultado").strip(), f"{modulo}/{ex}: sem resultado"
        assert not pg.text_content("#erro").strip() if pg.query_selector("#erro") else True, (
            f"{modulo}/{ex}: {pg.text_content('#erro')}"
        )
    assert not erros, erros
    pg.close()


def test_paginas_cabem_em_tela_de_celular(servidor, navegador):
    """Nenhuma página do portal (laboratórios incluídos) rola na horizontal a 390 px."""
    base, saida = servidor
    pg = navegador.new_page(viewport={"width": 390, "height": 800})
    largas = []
    for arq in sorted(saida.rglob("*.html")):
        rel = arq.relative_to(saida).as_posix()
        pg.goto(f"{base}/{rel}")
        pg.wait_for_load_state("networkidle")
        largura = pg.evaluate("document.documentElement.scrollWidth")
        if largura > 392:
            largas.append(f"{rel}: {largura}px")
    pg.close()
    assert not largas, "\n".join(largas)
