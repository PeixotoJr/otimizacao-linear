"""Executa os testes do núcleo JavaScript (node:test) e confere as referências do Python.

Os testes JS comparam os cálculos dos laboratórios com laboratorios/testes/referencias.json,
gerado pelo pacote Python (scripts/gerar_referencias_labs.py).
"""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]


def test_referencias_dos_laboratorios_atualizadas():
    proc = subprocess.run(
        [sys.executable, str(RAIZ / "scripts/gerar_referencias_labs.py"), "--verificar"],
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js não instalado")
def test_nucleo_js_contra_python():
    arquivos = sorted(str(p) for p in (RAIZ / "laboratorios/testes").glob("*.test.js"))
    proc = subprocess.run(
        ["node", "--test", *arquivos], capture_output=True, text=True, timeout=600
    )
    assert proc.returncode == 0, proc.stdout[-4000:] + proc.stderr[-2000:]
    assert "# fail 0" in proc.stdout


@pytest.mark.skipif(
    not (RAIZ / "laboratorios/node_modules/.bin/eslint").exists(),
    reason="ESLint não instalado (cd laboratorios && npm ci)",
)
def test_eslint_dos_laboratorios():
    proc = subprocess.run(
        [str(RAIZ / "laboratorios/node_modules/.bin/eslint"), "."],
        cwd=RAIZ / "laboratorios",
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
