"""Gera os valores de referência dos laboratórios a partir do pacote Python.

Uso:  python scripts/gerar_referencias_labs.py [--verificar]

Escreve ``laboratorios/testes/referencias.json``. Os testes do núcleo JavaScript
(``laboratorios/testes/nucleo.test.js``) comparam seus cálculos com esse arquivo;
``--verificar`` falha se o arquivo estiver desatualizado. Números racionais vão
como texto ("7/2"); os demais, como números. Instâncias aleatórias usam
``np.random.default_rng`` com sementes fixas e são resolvidas por HiGHS (SciPy).
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

RAIZ = Path(__file__).resolve().parents[1]
try:
    import otimizacao  # noqa: F401
except ImportError:
    sys.path.insert(0, str(RAIZ / "python"))

from otimizacao import dados, redes  # noqa: E402
from otimizacao.dual_simplex import adicionar_restricao, dual_simplex  # noqa: E402
from otimizacao.inteira import (  # noqa: E402
    branch_and_bound,
    corte_gomory,
    corte_nas_variaveis_originais,
)
from otimizacao.modelos import ProblemaLinear  # noqa: E402
from otimizacao.sensibilidade import faixas_custos, faixas_rhs, multiplicadores  # noqa: E402
from otimizacao.simplex import (  # noqa: E402
    ErroSimplex,
    duas_fases,
    enumerar_solucoes_basicas,
    passo_revisado,
    simplex_tabelas,
)

DESTINO = RAIZ / "laboratorios" / "testes" / "referencias.json"


def q(v):
    """Fração ou número -> texto/número para JSON."""
    if isinstance(v, Fraction):
        return str(v)
    if isinstance(v, (list, tuple)):
        return [q(x) for x in v]
    if isinstance(v, (np.floating, float)):
        return float(round(v, 9)) + 0.0
    if isinstance(v, np.integer):
        return int(v)
    return v


def tabela(t):
    return {
        "base": list(t.base),
        "linhas": q(t.linhas),
        "cRel": q(t.c_rel),
        "menosF": q(t.menos_f),
        "entra": t.entra,
        "sai": t.sai,
    }


def problema_js(d):
    return {
        "sentido": d["sentido"],
        "c": d["c"],
        "A": [r["coef"] for r in d["restricoes"]],
        "tipos": [r["tipo"] for r in d["restricoes"]],
        "b": [r["rhs"] for r in d["restricoes"]],
    }


def guia():
    A = [[1, 1, 1, 0, 0], [2, 1, 0, 1, 0], [0, 1, 0, 0, 1]]
    b, c = [40, 60, 30], [-40, -30, 0, 0, 0]
    ref = {"A": A, "b": b, "c": c, "base": [2, 3, 4]}
    for regra in ("dantzig", "bland"):
        r = simplex_tabelas(A, b, c, [2, 3, 4], regra=regra)
        ref[regra] = {"status": r.status, "f": q(r.f), "tabelas": [tabela(t) for t in r.iteracoes]}
    # simplex revisado: as mesmas bases da sequência de Dantzig
    revisado = []
    base = [2, 3, 4]
    while True:
        p = passo_revisado(A, b, c, base)
        revisado.append(
            {k: q(list(v)) if isinstance(v, np.ndarray) else q(v) for k, v in p.items()}
        )
        if p["status"] != "continua":
            break
        base = list(base)
        base[p["l"]] = p["k"]
    ref["revisado"] = revisado
    ref["basicas"] = [
        {
            "base": list(s["base"]),
            "factivel": bool(s["factivel"]),
            "x": q(list(s["x"])),
            "f": q(s["f"]),
        }
        for s in enumerar_solucoes_basicas(A, b, c)
    ]
    otima = simplex_tabelas(A, b, c, [2, 3, 4]).iteracoes[-1]
    nova = adicionar_restricao(otima, [1, 0, 0, 0, 0], 15)
    ds = dual_simplex(nova)
    ref["dualSimplex"] = {
        "coef": [1, 0, 0, 0, 0],
        "rhs": 15,
        "inicial": tabela(nova),
        "status": ds.status,
        "f": q(ds.f),
        "x": q(ds.x),
        "tabelas": [tabela(t) for t in ds.iteracoes],
    }
    return ref


def beale():
    F = Fraction
    A = [
        [F(1, 4), -8, -1, 9, 1, 0, 0],
        [F(1, 2), -12, F(-1, 2), 3, 0, 1, 0],
        [0, 0, 1, 0, 0, 0, 1],
    ]
    b, c = [0, 0, 1], [F(-3, 4), 20, F(-1, 2), 6, 0, 0, 0]
    try:
        simplex_tabelas(A, b, c, [4, 5, 6], max_iter=50)
        cicla = False
    except ErroSimplex:
        cicla = True
    bland = simplex_tabelas(A, b, c, [4, 5, 6], regra="bland")
    return {
        "A": q(A),
        "b": b,
        "c": q(c),
        "base": [4, 5, 6],
        "dantzigCicla": cicla,
        "bland": {"status": bland.status, "f": q(bland.f), "iteracoes": len(bland.iteracoes)},
    }


def fase_i():
    A, b, c = [[1, 2, -1, 0], [3, 1, 0, -1]], [4, 6], [1, 1, 0, 0]
    r = duas_fases(A, b, c)
    return {"A": A, "b": b, "c": c, "status": r.status, "f": q(r.f), "x": q(r.x)}


def aleatorios():
    """PLs aleatórios (igualdades) resolvidos por HiGHS: ótimo, infactível, ilimitado."""
    casos = []
    for semente in range(30):
        rng = np.random.default_rng(7000 + semente)
        m, n = int(rng.integers(2, 4)), int(rng.integers(3, 6))
        A = rng.integers(-5, 6, size=(m, n)).tolist()
        b = rng.integers(-10, 11, size=m).tolist()
        c = rng.integers(-5, 6, size=n).tolist()
        r = linprog(c, A_eq=A, b_eq=b, method="highs")
        status = {0: "otimo", 2: "infactivel", 3: "ilimitado"}[r.status]
        casos.append(
            {
                "semente": 7000 + semente,
                "A": A,
                "b": b,
                "c": c,
                "status": status,
                "f": float(r.fun) if status == "otimo" else None,
            }
        )
    for semente in range(20):  # desigualdades <= com A, b, c > 0 (sempre ótimo)
        rng = np.random.default_rng(8000 + semente)
        m, n = int(rng.integers(2, 5)), int(rng.integers(2, 5))
        A = rng.integers(1, 10, size=(m, n)).tolist()
        b = rng.integers(10, 50, size=m).tolist()
        c = rng.integers(1, 10, size=n).tolist()
        r = linprog([-v for v in c], A_ub=A, b_ub=b, method="highs")
        casos.append(
            {
                "semente": 8000 + semente,
                "problema": {"sentido": "max", "c": c, "A": A, "tipos": ["<="] * m, "b": b},
                "status": "otimo",
                "valor": float(-r.fun),
            }
        )
    return casos


def inteira():
    ref = {}
    for nome in ("bb_2variaveis",):
        d = dados.carregar(nome)
        r = branch_and_bound(ProblemaLinear.de_dict(d))
        ref[nome] = {
            "problema": problema_js(d),
            "z": q(r.z),
            "x": q(list(r.x)),
            "nos": [
                {
                    "id": n.id,
                    "pai": n.pai,
                    "ramo": n.ramo,
                    "decisao": n.decisao,
                    "z": q(n.z),
                    "x": None if n.x is None else q(list(n.x)),
                }
                for n in r.nos
            ],
        }
    mo = dados.carregar("mochila_5itens")
    k = len(mo["pesos"])
    A = [mo["pesos"]] + [[1 if j == i else 0 for j in range(k)] for i in range(k)]
    p = {
        "sentido": "max",
        "c": mo["valores"],
        "A": A,
        "tipos": ["<="] * (k + 1),
        "b": [mo["capacidade"]] + [1] * k,
    }
    r = branch_and_bound(
        ProblemaLinear(p["sentido"], p["c"], A, p["tipos"], p["b"], inteiras=[True] * k)
    )
    ref["mochila"] = {
        "problema": p,
        "z": q(r.z),
        "decisoes": [n.decisao for n in r.nos],
        "ramos": [n.ramo for n in r.nos],
    }
    for semente in range(15):
        rng = np.random.default_rng(9000 + semente)
        n = int(rng.integers(2, 4))
        A = rng.integers(1, 10, size=(2, n)).tolist()
        b = rng.integers(10, 30, size=2).tolist()
        c = rng.integers(1, 10, size=n).tolist()
        rr = branch_and_bound(ProblemaLinear("max", c, A, ["<=", "<="], b, inteiras=[True] * n))
        ref.setdefault("aleatorios", []).append(
            {
                "problema": {"sentido": "max", "c": c, "A": A, "tipos": ["<=", "<="], "b": b},
                "z": q(rr.z),
                "nos": len(rr.nos),
            }
        )
    g = dados.carregar("gomory_2variaveis")
    linha = [0, 1, Fraction(1, 4), Fraction(1, 4), Fraction(3, 2)]
    coef, f0 = corte_gomory(linha, nao_basicas=[2, 3])
    gx, h = corte_nas_variaveis_originais(coef, f0, [[3, 2], [-3, 2]], [6, 0], [2, 3])
    ref["gomory"] = {
        "problema": problema_js(g),
        "linha": q(linha),
        "naoBasicas": [2, 3],
        "coef": q(coef),
        "f0": q(f0),
        "g": q(list(gx)),
        "h": q(h),
    }
    return ref


def grafos():
    rd = dados.carregar("rede_dijkstra_6nos")
    arcos = [tuple(a) for a in rd["arcos"]]
    ref = {"dijkstra": {}}
    for origem in (1, 3):
        d, pred, it = redes.dijkstra(arcos, origem)
        ref["dijkstra"][str(origem)] = {
            "arcos": rd["arcos"],
            "d": {str(k): (None if v == np.inf else v) for k, v in d.items()},
            "ordem": [p["permanente"] for p in it],
            "caminho6": redes.caminho(pred, 6) if d[6] != np.inf else None,
        }
    rf = dados.carregar("rede_ford_4nos")
    d, _ = redes.ford([tuple(a) for a in rf["arcos"]], 1)
    ref["ford"] = {"arcos": rf["arcos"], "d": {str(k): v for k, v in d.items()}}
    dj, _, _ = redes.dijkstra([(i, j, max(w, 0)) for i, j, w in rf["arcos"]], 1)
    fm = dados.carregar("rede_fluxo_maximo")
    ref["fluxoMaximo"] = {"arcos": fm["arcos"], "caminhosAula": fm["caminhos_aula"]}
    for nome, cams in (("aula", fm["caminhos_aula"]), ("bfs", None)):
        r = redes.ford_fulkerson([tuple(a) for a in fm["arcos"]], "s", "t", caminhos=cams)
        ref["fluxoMaximo"][nome] = {
            "valor": r["valor"],
            "corte": sorted(r["corte"]),
            "aumentos": [[c, v] for c, v in r["aumentos"]],
        }
    rk = dados.carregar("rede_kruskal_6nos")
    arv, custo, _ = redes.kruskal([tuple(a) for a in rk["arestas"]])
    ref["kruskal"] = {"arestas": rk["arestas"], "custo": custo, "arvore": [list(a) for a in arv]}
    return ref


def sensibilidade():
    """Faixas de b e c na base ótima: exemplo-guia e instâncias aleatórias (<=, dados > 0)."""

    def faixa(par):
        return [None if not np.isfinite(v) else float(round(v, 9)) + 0.0 for v in par]

    casos = []
    instancias = [([[1, 1], [2, 1], [0, 1]], [40, 60, 30], [40, 30])]
    for semente in range(12):
        rng = np.random.default_rng(10_000 + semente)
        m, n = int(rng.integers(2, 4)), int(rng.integers(2, 4))
        instancias.append(
            (
                rng.integers(1, 10, size=(m, n)).tolist(),
                rng.integers(10, 60, size=m).tolist(),
                rng.integers(1, 10, size=n).tolist(),
            )
        )
    for A0, b, lucro in instancias:
        m, n = len(A0), len(A0[0])
        A = [list(linha) + [1 if i == k else 0 for k in range(m)] for i, linha in enumerate(A0)]
        c = [-v for v in lucro] + [0] * m
        base = simplex_tabelas(A, b, c, list(range(n, n + m))).base
        casos.append(
            {
                "A": A,
                "b": b,
                "c": c,
                "base": list(base),
                "lam": q(list(multiplicadores(A, c, base))),
                "rhs": [faixa(p) for p in faixas_rhs(A, b, base)],
                "custos": [faixa(p) for p in faixas_custos(A, c, base)],
            }
        )
    return casos


def gerar() -> str:
    ref = {
        "_gerado_por": "scripts/gerar_referencias_labs.py",
        "guia": guia(),
        "beale": beale(),
        "faseI": fase_i(),
        "aleatorios": aleatorios(),
        "sensibilidade": sensibilidade(),
        "inteira": inteira(),
        "grafos": grafos(),
    }
    return json.dumps(ref, ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    texto = gerar()
    if "--verificar" in sys.argv:
        if not DESTINO.exists() or DESTINO.read_text(encoding="utf-8") != texto:
            sys.exit(f"{DESTINO.relative_to(RAIZ)} desatualizado: rode o script sem --verificar")
        print("referências atualizadas")
    else:
        DESTINO.parent.mkdir(parents=True, exist_ok=True)
        DESTINO.write_text(texto, encoding="utf-8")
        print(f"escrito {DESTINO.relative_to(RAIZ)}")
