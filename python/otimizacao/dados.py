"""Carregamento das instâncias da disciplina.

As instâncias ficam em ``dados/`` na raiz do repositório:

- ``dados/didaticos/``: instâncias criadas para o curso (JSON), distribuídas;
- ``dados/livro/``: dados do livro-base, **não distribuídos**; o aluno cria o
  arquivo a partir do próprio exemplar (ver ``dados/livro/README.md``).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parents[2]
PASTA_DADOS = RAIZ / "dados"


def caminho(nome: str, pasta: str = "didaticos") -> Path:
    """Devolve o caminho do arquivo ``nome`` (com ou sem ``.json``) em ``dados/pasta``."""
    arquivo = nome if nome.endswith(".json") else f"{nome}.json"
    return PASTA_DADOS / pasta / arquivo


def listar(pasta: str = "didaticos") -> list[str]:
    """Lista os nomes (sem extensão) das instâncias JSON disponíveis em ``dados/pasta``."""
    return sorted(p.stem for p in (PASTA_DADOS / pasta).glob("*.json"))


def carregar(nome: str) -> dict[str, Any]:
    """Carrega uma instância didática de ``dados/didaticos``.

    Parâmetros
    ----------
    nome : str
        Nome da instância, por exemplo ``"inversores"``.

    Exceções
    --------
    FileNotFoundError
        Se a instância não existir; a mensagem lista as disponíveis.
    """
    arquivo = caminho(nome)
    if not arquivo.is_file():
        disponiveis = ", ".join(listar()) or "nenhuma"
        raise FileNotFoundError(
            f"Instância '{nome}' não encontrada em {arquivo.parent}. "
            f"Disponíveis: {disponiveis}."
        )
    return json.loads(arquivo.read_text(encoding="utf-8"))


def carregar_livro(nome: str) -> dict[str, Any]:
    """Carrega dados do livro-base digitados pelo aluno em ``dados/livro``.

    Esses arquivos não são versionados por razões de direitos autorais.

    Exceções
    --------
    FileNotFoundError
        Com instruções para criar o arquivo a partir do exemplar do livro.
    """
    arquivo = caminho(nome, pasta="livro")
    # OTL_SEM_DADOS_LIVRO=1 simula a ausência dos dados (usado nos testes e no CI)
    if os.environ.get("OTL_SEM_DADOS_LIVRO") or not arquivo.is_file():
        raise FileNotFoundError(
            f"Arquivo '{arquivo.name}' não encontrado em dados/livro/. Os dados do "
            "livro-base não são distribuídos; crie o arquivo a partir do seu exemplar "
            "seguindo o formato descrito em dados/livro/README.md."
        )
    return json.loads(arquivo.read_text(encoding="utf-8"))
