"""Coerência das referências ao livro-base com docs/livro-base-referencias.json.

O JSON foi conferido contra o livro na Fase 5 (ver docs/verificacao-bibliografica.md).
Estes testes impedem que READMEs, laboratórios e exercícios voltem a divergir dele.
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REF = json.loads((RAIZ / "docs/livro-base-referencias.json").read_text(encoding="utf-8"))
SECOES = REF["pagina_inicial_das_secoes"]
TOPICOS = sorted((RAIZ / "aulas").glob("*/t[0-9][0-9]-*/README.md"))


def cabecalho(readme: Path) -> re.Match:
    padrao = (r"\*\*Livro-base:\*\* Arenales et al\. \(2011\), "
              r"Seç(ão|ões) ([\d.]+)(?:–([\d.]+))? \(pp\. (\d+)–(\d+)\)")
    m = re.search(padrao, readme.read_text(encoding="utf-8"))
    assert m, f"{readme}: cabeçalho do livro-base fora do padrão"
    return m


def test_secoes_e_paginas_dos_topicos():
    for readme in TOPICOS:
        cod = readme.parent.name[:3].upper()
        m = cabecalho(readme)
        plural, a, b = m.group(1), m.group(2), m.group(3) or m.group(2)
        assert a in SECOES and b in SECOES, f"{cod}: seção inexistente"
        assert (plural == "ões") == (m.group(3) is not None), f"{cod}: singular/plural de 'Seção'"
        assert [int(m.group(4)), int(m.group(5))] == REF["faixas_dos_topicos"][cod], cod


def test_exercicios_do_livro_atribuidos_uma_vez():
    atribuidos: dict[tuple[int, int], list[str]] = {}
    for readme in TOPICOS:
        linha = re.search(r"\*\*Livro \(citados apenas pelo número\):\*\*(.*)",
                          readme.read_text(encoding="utf-8")).group(1)
        if "Sem exercício específico" in linha or "não possui" in linha:
            continue
        for a, b in re.findall(r"(\d\.\d+)(?:\s*(?:a|–)\s*(\d\.\d+))?", linha):
            cap, i = map(int, a.split("."))
            j = int(b.split(".")[1]) if b else i
            for k in range(i, j + 1):
                atribuidos.setdefault((cap, k), []).append(readme.parent.name[:3])
    for secao, total in REF["exercicios"].items():
        cap = int(secao[0])
        esperados = {(cap, k) for k in range(1, total + 1)}
        obtidos = {x for x in atribuidos if x[0] == cap}
        assert obtidos == esperados, f"Cap. {cap}: {sorted(obtidos ^ esperados)}"
    assert all(len(v) == 1 for v in atribuidos.values())


def test_secoes_citadas_nos_laboratorios_existem():
    catalogo = (RAIZ / "laboratorios/modulos.json").read_text(encoding="utf-8")
    modulos = json.loads(catalogo)["modulos"]
    for m in modulos:
        for sec in re.findall(r"\d+(?:\.\d+)+", m["livro"]):
            assert sec in SECOES, f"{m['id']}: seção {sec}"
