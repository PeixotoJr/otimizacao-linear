"""Testes básicos do pacote ``otimizacao``."""

import tomllib
from pathlib import Path

import otimizacao

RAIZ = Path(__file__).resolve().parents[2]


def test_versao_coincide_com_pyproject():
    """A versão do pacote deve ser a mesma declarada em pyproject.toml."""
    dados = tomllib.loads((RAIZ / "pyproject.toml").read_text(encoding="utf-8"))
    assert otimizacao.__version__ == dados["project"]["version"]


def test_requirements_fixa_versoes():
    """Toda dependência em requirements.txt deve ter versão exata (==)."""
    texto = (RAIZ / "requirements.txt").read_text(encoding="utf-8")
    linhas = [linha.split("#")[0].strip() for linha in texto.splitlines()]
    pacotes = [linha for linha in linhas if linha]
    assert pacotes, "requirements.txt está vazio"
    sem_versao = [p for p in pacotes if "==" not in p]
    assert not sem_versao, f"Dependências sem versão fixada: {sem_versao}"


def test_pulp_api_classica():
    """O curso usa PuLP 2.x (API clássica com CBC embutido)."""
    import pulp

    assert pulp.__version__.startswith("2."), pulp.__version__
    assert "PULP_CBC_CMD" in pulp.listSolvers(onlyAvailable=True)
