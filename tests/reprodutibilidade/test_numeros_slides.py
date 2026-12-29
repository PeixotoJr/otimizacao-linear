"""Confere os números escritos nos slides com os valores calculados pelo código.

Cada caso declara o trecho literal do ``.tex`` e recalcula o valor. Se alguém mudar o
slide sem mudar o código (ou o contrário), o teste falha. Os números do MRP do Cap. 1
dependem dos dados do livro (não distribuídos): esses casos são pulados quando o
arquivo local ``dados/livro/mrp_secao_1_3.json`` não existe.
"""

import contextlib
import io
import itertools
import os
import runpy
from functools import cache
from pathlib import Path

import numpy as np
import pytest
from otimizacao import dados, redes
from otimizacao.dual_simplex import adicionar_restricao, dual_simplex
from otimizacao.dualidade import construir_dual
from otimizacao.inteira import branch_and_bound
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.sensibilidade import faixas_custos, faixas_rhs
from otimizacao.simplex import simplex_tabelas
from scipy.optimize import linprog

pytestmark = pytest.mark.reprodutibilidade

RAIZ = Path(__file__).resolve().parents[2]
DECKS = {
    1: RAIZ / "slides/cap01/cap01_introducao_po.tex",
    2: RAIZ / "slides/cap02/cap02_otimizacao_linear.tex",
    3: RAIZ / "slides/cap03/cap03_otimizacao_discreta.tex",
    4: RAIZ / "slides/cap04/cap04_otimizacao_redes.tex",
}
TEM_LIVRO = (RAIZ / "dados/livro/mrp_secao_1_3.json").exists() and not os.environ.get(
    "OTL_SEM_DADOS_LIVRO")


@cache
def exemplo(topico: str) -> dict:
    """Executa um exemplo (sem imprimir) e devolve suas variáveis globais."""
    os.environ.setdefault("MPLBACKEND", "Agg")
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(RAIZ / f"python/topicos/{topico}/exemplo.py"),
                              run_name="__main__")


def guia() -> ProblemaLinear:
    return ProblemaLinear.de_dict(dados.carregar("inversores"))


A_PAD = [[1, 1, 1, 0, 0], [2, 1, 0, 1, 0], [0, 1, 0, 0, 1]]
B_PAD, C_PAD = [40, 60, 30], [-40, -30, 0, 0, 0]


# ---------------------------------------------------------------- cálculos
def mistura():
    d = dados.carregar("mistura_racao")
    ing, req = d["ingredientes"], d["requisitos"]
    r = linprog([i["custo"] for i in ing],
                A_ub=[[-i["proteina"] for i in ing], [i["fibra"] for i in ing]],
                b_ub=[-req["proteina_min"], req["fibra_max"]],
                A_eq=[[1] * len(ing)], b_eq=[1], method="highs")
    return round(r.fun, 3), [round(v, 3) for v in r.x]


def transporte():
    d = dados.carregar("transporte_2x3")
    origens, D = list(d["origens"]), list(d["destinos"])
    c = [d["custos"][o][j] for o in origens for j in D]
    A_ub = [[1 if k // len(D) == i else 0 for k in range(len(c))] for i in range(len(origens))]
    A_eq = [[1 if k % len(D) == j else 0 for k in range(len(c))] for j in range(len(D))]
    r = linprog(c, A_ub=A_ub, b_ub=list(d["origens"].values()), A_eq=A_eq,
                b_eq=list(d["destinos"].values()), method="highs")
    return round(r.fun)


def corte():
    d = dados.carregar("corte_bobinas")
    W, itens, padroes = d["largura_mestre"], d["itens"], d["padroes"]
    rend = [[p["quantidades"][i] * it["largura"] / W for p in padroes]
            for i, it in enumerate(itens)]
    r = linprog([1] * len(padroes), A_ub=-np.array(rend),
                b_ub=[-it["demanda"] for it in itens], method="highs")
    return round(r.fun, 1)


def tabela_otima():
    return simplex_tabelas(A_PAD, B_PAD, C_PAD, [2, 3, 4]).iteracoes[-1]


def jogo():
    G = np.array(dados.carregar("jogo_2x3")["ganhos"], dtype=float)
    m, n = G.shape
    # max v s.a. sum_i p_i G_ij >= v, sum p = 1  (variáveis p, v)
    r = linprog([0] * m + [-1], A_ub=np.hstack([-G.T, np.ones((n, 1))]), b_ub=[0] * n,
                A_eq=[[1] * m + [0]], b_eq=[1], bounds=[(0, None)] * m + [(None, None)],
                method="highs")
    return [round(x, 4) for x in r.x[:m]], round(-r.fun, 4)


def cobertura():
    d = dados.carregar("cobertura_ambulancias")
    nomes = list(d["bases"])
    melhor = None
    for k in range(1, len(nomes) + 1):
        for comb in itertools.combinations(nomes, k):
            cobre = set().union(*(d["bases"][b]["cobre"] for b in comb))
            custo = sum(d["bases"][b]["custo"] for b in comb)
            if cobre >= set(d["bairros"]) and (melhor is None or custo < melhor[0]):
                melhor = (custo, comb)
    return melhor


def pcv_forca_bruta():
    D = dados.carregar("pcv_5cidades")["distancias"]
    n = len(D)
    return min(sum(D[r[i]][r[(i + 1) % n]] for i in range(n))
               for r in ((0, *p) for p in itertools.permutations(range(1, n))))


def rede_simplex():
    rs = dados.carregar("rede_simplex_4nos")
    b = {int(k): v for k, v in rs["b"].items()}
    custos = {(i, j): c for i, j, c in rs["arcos"]}
    return redes.simplex_redes(b, custos, [tuple(a) for a in rs["arvore_inicial"]])


# ---------------------------------------------------------------- casos
CASOS = [
    # (id, capítulo, literal no .tex, função que devolve o valor, valor esperado)
    ("mistura", 2, r"custo $\approx$ \textbf{R\$ 0,957/kg}", mistura,
     (0.957, [0.496, 0.258, 0.246])),
    ("transporte", 2, r"$4(30)+9(20)+3(40)+7(30)=$ \textbf{R\$ 630}", transporte, 630),
    ("corte", 2, r"Total: \textbf{214,8 t}", corte, 214.8),
    ("guia-grafico", 2, r"$x^* = (20, 20)$, $z^* = $ \textbf{R\$ 1400/dia}",
     lambda: (resolver(guia()).x.tolist(), resolver(guia()).valor), ([20, 20], 1400)),
    ("guia-tabela-final", 2, r"$\hat{c}$ & 0 & 0 & 20 & 10 & 0 & 1400",
     lambda: ([int(v) for v in tabela_otima().c_rel], int(tabela_otima().menos_f)),
     ([0, 0, 20, 10, 0], 1400)),
    ("dual", 2, r"$40(20) + 60(10) + 30(0) = 1400 = z^*$",
     lambda: (resolver(guia()).duais.tolist(), resolver(construir_dual(guia())).valor),
     ([20, 10, 0], 1400)),
    ("faixa-c1", 2, r"Com $c_2=30$: $\; 30 \le c_1 \le 60$",
     lambda: tuple(-v for v in faixas_custos(np.array(A_PAD, float), np.array(C_PAD, float),
                                             [1, 0, 4])[0])[::-1], (30, 60)),
    ("faixa-b1", 2, r"Pagar até R\$ 20 por hora extra de montagem é vantajoso (até +5 h)",
     lambda: (resolver(guia()).duais[0],
              faixas_rhs(np.array(A_PAD, float), np.array(B_PAD, float), [1, 0, 4])[0][1]
              - B_PAD[0]), (20, 5)),
    ("metas-w15", 2, r"R\$ 15/h & 15 & 30 & 5 h & 0 & 1500",
     lambda: {k: v for k, v in exemplo("t09")["resolver_metas"](15).items() if k != "status"},
     {"x1": 15, "x2": 30, "horas_extras": 5, "falta_lucro": 0, "lucro": 1500}),
    ("metas-w50", 2, r"R\$ 50/h & 20 & 20 & 0 & 100 & 1400",
     lambda: {k: v for k, v in exemplo("t09")["resolver_metas"](50).items() if k != "status"},
     {"x1": 20, "x2": 20, "horas_extras": 0, "falta_lucro": 100, "lucro": 1400}),
    ("dual-simplex", 2, r"$z^*=40(15)+30(25)=$ \textbf{R\$ 1350}",
     lambda: (lambda r: (r.x[:2], -r.f))(dual_simplex(adicionar_restricao(
         tabela_otima(), [1, 0, 0, 0, 0], 15))), ([15, 25], 1350)),
    ("jogo", 2, r"$p^*=(0{,}6;\,0{,}4)$, valor do jogo $v^*=1$", jogo, ([0.6, 0.4], 1.0)),
    ("mochila", 3, r"itens 1, 2, 4 (peso 15) $\Rightarrow$ \textbf{57}",
     lambda: (lambda z, x: (z, [j + 1 for j, v in enumerate(x) if v > 0.5]))(
         *exemplo("t14")["mochila"]("Binary")), (57, [1, 2, 4])),
    ("pcv", 3, r"Rota ótima: $10+2+8+3+9 = $ \textbf{32 km}", pcv_forca_bruta, 32),
    ("localizacao-fraca", 3, r"Relaxação linear (limitante inferior) & 33,8 & \textbf{47,0}",
     lambda: (round(exemplo("t14")["localizacao"](False, False), 1),
              round(exemplo("t14")["localizacao"](True, False), 1)), (33.8, 47.0)),
    ("localizacao-inteira", 3, r"Ótimo inteiro & 47,0 & 47,0",
     lambda: round(exemplo("t14")["localizacao"](False, True), 1), 47.0),
    ("branch-and-bound", 3, r"$x^*=(3,2)$, $z^*=23$; foram resolvidas 5 relaxações",
     lambda: (lambda r: (r.x.tolist(), r.z, len(r.nos)))(
         branch_and_bound(ProblemaLinear.de_dict(dados.carregar("bb_2variaveis")))),
     ([3, 2], 23, 5)),
    ("bb-raiz", 3, r"$\bar z = 23{,}75$",
     lambda: resolver(ProblemaLinear.de_dict(dados.carregar("bb_2variaveis")),
                      relaxar=True).valor, 23.75),
    ("dijkstra", 4, r"comprimento $2+1+5+2+3=13$",
     lambda: (lambda d, p, _: (d[6], redes.caminho(p, 6)))(*redes.dijkstra(
         [tuple(a) for a in dados.carregar("rede_dijkstra_6nos")["arcos"]], 1)),
     (13, [1, 3, 2, 4, 5, 6])),
    ("kruskal", 4, r"\textbf{Custo total: 18.}",
     lambda: redes.kruskal([tuple(a) for a in dados.carregar("rede_kruskal_6nos")["arestas"]]
                           )[1], 18),
    ("fluxo-maximo", 4, r"Corte: $(a,c)+(d,c)+(d,t) = 6+3+6 = 15$",
     lambda: redes.ford_fulkerson([tuple(a) for a in dados.carregar("rede_fluxo_maximo")
                                   ["arcos"]], "s", "t")["valor"], 15),
    ("simplex-redes-inicial", 4, r"fluxos $4,0,4$; custo 24",
     lambda: (lambda it: (it["c_rel"][(1, 2)], it["custo"]))(rede_simplex()["iteracoes"][0]),
     (-1, 24)),
    ("simplex-redes-otimo", 4, r"Potenciais: $u_2=-2$, $u_3=-3$, $u_4=-5$",
     lambda: (lambda r: (r["status"], r["iteracoes"][-1]["u"][2], r["iteracoes"][-1]["u"][3],
                         r["iteracoes"][-1]["u"][4]))(rede_simplex()), ("otimo", -2, -3, -5)),
    ("cobertura", 3, None, cobertura, (8, ("B", "C", "E"))),
]


@pytest.mark.parametrize("caso", CASOS, ids=[c[0] for c in CASOS])
def test_numero_do_slide_confere(caso):
    _, cap, literal, calcular, esperado = caso
    if literal is not None:
        assert literal in DECKS[cap].read_text(encoding="utf-8"), "literal não está no slide"
    obtido = calcular()
    if isinstance(esperado, dict):
        assert obtido == pytest.approx(esperado)
    elif isinstance(esperado, tuple) and any(isinstance(e, (list, tuple)) for e in esperado):
        for o, e in zip(obtido, esperado, strict=True):
            assert (o == e) if isinstance(e, tuple) and isinstance(e[0], str) \
                else o == pytest.approx(e)
    else:
        assert obtido == pytest.approx(esperado)


@pytest.mark.skipif(not TEM_LIVRO, reason="dados do livro (MRP, Seção 1.3) ausentes")
def test_mrp_cap01_com_dados_do_livro():
    texto = DECKS[1].read_text(encoding="utf-8")
    for literal in (r"\mathbf{4825}", r"\textbf{Custo ótimo: 5700}",
                    "economia de 1500, ou 20,8\\%"):
        assert literal in texto
    g = exemplo("t01")
    assert g["lote_a_lote"] == pytest.approx(7200)
    assert g["custo_sc"] == pytest.approx(4825)
    assert g["custo"] == pytest.approx(5700)
    assert round(100 * (7200 - 5700) / 7200, 1) == 20.8
