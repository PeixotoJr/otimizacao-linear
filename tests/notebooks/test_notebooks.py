"""Notebooks: sincronia com os scripts e execução completa.

Os notebooks ``python/topicos/tNN/exemplo.ipynb`` são gerados a partir de
``exemplo.py`` por ``scripts/gerar_notebooks.py``; edite o script e regenere.
A execução é marcada como ``lento`` (use ``pytest -m "not lento"`` para pular).
"""

import os
import subprocess
import sys
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[2]
NOTEBOOKS = sorted((RAIZ / "python" / "topicos").glob("t[0-9][0-9]/exemplo.ipynb"))


def test_um_notebook_por_topico():
    assert len(NOTEBOOKS) == 16


def test_notebooks_sincronizados_com_scripts():
    proc = subprocess.run(
        [sys.executable, str(RAIZ / "scripts/gerar_notebooks.py"), "--verificar"],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


@pytest.mark.parametrize("nb", NOTEBOOKS, ids=lambda p: p.parent.name)
def test_notebook_valido_e_sem_saidas(nb):
    doc = nbformat.read(nb, as_version=4)
    nbformat.validate(doc)
    assert all(not c.get("outputs") for c in doc.cells if c.cell_type == "code")


@pytest.mark.lento
@pytest.mark.parametrize("nb", NOTEBOOKS, ids=lambda p: p.parent.name)
def test_notebook_executa(nb, monkeypatch):
    monkeypatch.setenv("OTL_SEM_DADOS_LIVRO", "1")
    monkeypatch.setenv("MPLBACKEND", "Agg")
    doc = nbformat.read(nb, as_version=4)
    NotebookClient(
        doc, timeout=300, kernel_name="python3", resources={"metadata": {"path": str(nb.parent)}}
    ).execute()
    erros = [o for c in doc.cells for o in c.get("outputs", []) if o.output_type == "error"]
    assert not erros
    assert os.environ["OTL_SEM_DADOS_LIVRO"] == "1"


def test_celula_do_colab(monkeypatch):
    """Com repositório configurado, a célula de ambiente é criada e só age no Colab."""
    import importlib.util
    import types

    spec = importlib.util.spec_from_file_location(
        "gerar_notebooks", RAIZ / "scripts/gerar_notebooks.py"
    )
    gerador = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gerador)
    script = RAIZ / "python/topicos/t07/exemplo.py"
    sem = gerador.notebook(script.read_text(encoding="utf-8"), "t07")
    assert all(c["id"] != "celula-colab" for c in sem["cells"]) or gerador.CONFIG.get(
        "repositorio"
    )

    monkeypatch.setitem(gerador.CONFIG, "repositorio", "dono-ficticio/otimizacao-linear")
    nb = gerador.notebook(script.read_text(encoding="utf-8"), "t07")
    celula = nb["cells"][1]
    assert celula["id"] == "celula-colab"
    codigo = "".join(celula["source"])
    comandos = []
    monkeypatch.setattr(subprocess, "run", lambda c, **k: comandos.append(c))
    monkeypatch.setattr(os, "chdir", lambda p: comandos.append(["chdir", p]))
    exec(codigo, {})  # fora do Colab: nada acontece
    assert comandos == []
    monkeypatch.setitem(sys.modules, "google", types.ModuleType("google"))
    monkeypatch.setitem(sys.modules, "google.colab", types.ModuleType("google.colab"))
    exec(codigo, {})
    assert comandos[0][:2] == ["git", "clone"]
    assert "https://github.com/dono-ficticio/otimizacao-linear.git" in comandos[0]
    assert comandos[1][-1].startswith("pulp==")
    assert comandos[2] == ["chdir", "/content/otimizacao-linear/python/topicos/t07"]
