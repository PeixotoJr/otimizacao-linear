"""Confere que os números dos gabaritos são os produzidos por calcular_gabaritos.py."""

import re
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
EX = RAIZ / "exercicios"
GABARITOS = sorted((EX / "gabaritos").glob("E[0-9][0-9]-*.md"))


@pytest.fixture(scope="module")
def blocos() -> dict[str, str]:
    saida = subprocess.run([sys.executable, str(EX / "gabaritos/calcular_gabaritos.py")],
                           capture_output=True, text=True, check=True, timeout=600).stdout
    return dict(re.findall(r"== (E\d\d) ==\n(.*?)(?=== E\d\d ==|\Z)", saida, re.S))


def test_cada_enunciado_tem_gabarito():
    enunciados = {p.name for p in EX.glob("nivel-*/E[0-9][0-9]-*.md")}
    assert enunciados == {p.name for p in GABARITOS}
    assert len(enunciados) >= 9


@pytest.mark.reprodutibilidade
@pytest.mark.parametrize("gabarito", GABARITOS, ids=lambda p: p.name[:3])
def test_numeros_do_gabarito(gabarito, blocos):
    chave = gabarito.name[:3]
    texto = gabarito.read_text(encoding="utf-8")
    documentado = re.search(r"```text\n(.*?)```", texto, re.S)
    if chave not in blocos:
        assert documentado is None, f"{chave} tem números mas não é calculado pelo script"
        return
    assert documentado, f"{gabarito.name} sem bloco de resultados"
    assert documentado.group(1).strip() == blocos[chave].strip()
