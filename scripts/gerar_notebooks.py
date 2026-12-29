"""Gera ``exemplo.ipynb`` a partir de ``exemplo.py`` em cada tópico.

O script Python é a **fonte única**: células são delimitadas por ``# %%`` (código)
e ``# %% [markdown]`` (texto, com ``# `` no início de cada linha).

Uso (na raiz do repositório)::

    python scripts/gerar_notebooks.py            # gera/atualiza todos
    python scripts/gerar_notebooks.py --verificar  # falha se algum estiver desatualizado

Se ``site/config.json`` tiver ``repositorio`` (o repositório real no GitHub), cada
notebook ganha, após o título, uma célula que só age no Google Colab: clona o
repositório, instala o PuLP fixado e entra na pasta do tópico. Fora do Colab ela
não faz nada. Sem repositório configurado, a célula não é criada.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
TOPICOS = RAIZ / "python" / "topicos"
CONFIG = json.loads((RAIZ / "site" / "config.json").read_text(encoding="utf-8"))

CELULA_COLAB = """# Ambiente: somente no Google Colab (fora dele, esta célula não faz nada).
# Baixa o repositório da disciplina (pacote `otimizacao` e instâncias) e instala o PuLP.
import os
import subprocess
import sys

if "google.colab" in sys.modules:
    destino = "/content/otimizacao-linear"
    if not os.path.isdir(destino):
        subprocess.run(["git", "clone", "--depth", "1", "-b", "{ramo}",
                        "https://github.com/{repositorio}.git", destino], check=True)
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "{pulp}"], check=True)
    os.chdir(f"{{destino}}/python/topicos/{topico}")"""


def versao_pulp() -> str:
    linha = next(
        ln
        for ln in (RAIZ / "requirements.txt").read_text().splitlines()
        if ln.startswith("pulp==")
    )
    return linha.strip()


def celulas(fonte: str) -> list[dict]:
    """Divide o script em células de notebook."""
    blocos: list[tuple[str, list[str]]] = []
    for linha in fonte.splitlines():
        if linha.startswith("# %%"):
            tipo = "markdown" if "[markdown]" in linha else "code"
            blocos.append((tipo, []))
        elif blocos:
            blocos[-1][1].append(linha)
    saida = []
    for tipo, linhas in blocos:
        while linhas and not linhas[-1].strip():
            linhas.pop()
        while linhas and not linhas[0].strip():
            linhas.pop(0)
        if not linhas:
            continue
        if tipo == "markdown":
            linhas = [ln[2:] if ln.startswith("# ") else ln.lstrip("#") for ln in linhas]
        texto = [ln + "\n" for ln in linhas]
        texto[-1] = texto[-1].rstrip("\n")
        celula = {
            "cell_type": tipo,
            "id": f"celula-{len(saida):02d}",
            "metadata": {},
            "source": texto,
        }
        if tipo == "code":
            celula.update(execution_count=None, outputs=[])
        saida.append(celula)
    return saida


def notebook(fonte: str, topico: str | None = None) -> dict:
    """Monta o dicionário do notebook (nbformat 4)."""
    cels = celulas(fonte)
    if topico and CONFIG.get("repositorio"):
        texto = CELULA_COLAB.format(
            repositorio=CONFIG["repositorio"],
            ramo=CONFIG.get("ramo", "main"),
            pulp=versao_pulp(),
            topico=topico,
        )
        linhas = [ln + "\n" for ln in texto.split("\n")]
        linhas[-1] = linhas[-1].rstrip("\n")
        cels.insert(
            1,
            {
                "cell_type": "code",
                "id": "celula-colab",
                "metadata": {},
                "source": linhas,
                "execution_count": None,
                "outputs": [],
            },
        )
    return {
        "cells": cels,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def serializar(nb: dict) -> str:
    """Serializa de forma estável (diffs limpos no Git)."""
    return json.dumps(nb, ensure_ascii=False, indent=1) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--verificar",
        action="store_true",
        help="apenas verifica se os notebooks estão atualizados",
    )
    args = parser.parse_args()
    desatualizados = []
    for script in sorted(TOPICOS.glob("t*/exemplo.py")):
        destino = script.with_suffix(".ipynb")
        conteudo = serializar(notebook(script.read_text(encoding="utf-8"), script.parent.name))
        atual = destino.read_text(encoding="utf-8") if destino.exists() else None
        if atual != conteudo:
            desatualizados.append(destino.relative_to(RAIZ))
            if not args.verificar:
                destino.write_text(conteudo, encoding="utf-8")
    if args.verificar and desatualizados:
        print("Notebooks desatualizados (rode scripts/gerar_notebooks.py):")
        print("\n".join(f"  {d}" for d in desatualizados))
        return 1
    total = len(list(TOPICOS.glob("t*/exemplo.py")))
    if args.verificar:
        print(f"{total} notebook(s) verificados: todos atualizados.")
    else:
        print(f"{len(desatualizados)} de {total} notebook(s) gerados/atualizados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
