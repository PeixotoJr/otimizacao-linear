"""Executa cada ``python/topicos/tNN/exemplo.py`` e compara a saída com o README.

O bloco ``text`` sob "## Saída esperada" do README de cada exemplo foi gerado pela
execução do script. Este teste garante que os números documentados continuam sendo
os produzidos pelo código. O T01 roda com ``OTL_SEM_DADOS_LIVRO=1``, isto é, com a
instância autoral (os dados do livro não são distribuídos).
"""

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
EXEMPLOS = sorted((RAIZ / "python" / "topicos").glob("t[0-9][0-9]/exemplo.py"))


def saida_documentada(readme: Path) -> str:
    texto = readme.read_text(encoding="utf-8")
    bloco = re.search(r"## Saída esperada.*?```text\n(.*?)```", texto, re.S)
    assert bloco, f"{readme} sem bloco ```text em 'Saída esperada'"
    return bloco.group(1)


def normalizar(s: str) -> list[str]:
    return [linha.rstrip() for linha in s.strip().splitlines()]


def test_ha_16_exemplos():
    assert [p.parent.name for p in EXEMPLOS] == [f"t{i:02d}" for i in range(1, 17)]


@pytest.mark.reprodutibilidade
@pytest.mark.parametrize("script", EXEMPLOS, ids=lambda p: p.parent.name)
def test_saida_igual_ao_readme(script, tmp_path):
    env = {**os.environ, "OTL_SEM_DADOS_LIVRO": "1", "MPLBACKEND": "Agg"}
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True,
                          env=env, cwd=tmp_path, timeout=300)
    assert proc.returncode == 0, proc.stderr
    assert normalizar(proc.stdout) == normalizar(saida_documentada(script.parent / "README.md"))
