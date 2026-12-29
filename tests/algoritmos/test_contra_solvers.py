"""Valida as implementações didáticas contra HiGHS (SciPy) e NetworkX.

Instâncias aleatórias geradas com sementes fixas (reprodutíveis).
"""

import itertools

import networkx as nx
import numpy as np
import pytest
from otimizacao import redes
from otimizacao.inteira import branch_and_bound
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.simplex import duas_fases, simplex_revisado, simplex_tabelas
from scipy.optimize import linprog

SEMENTES = range(25)


def pl_factivel_limitado(semente):
    """max c^T x, A x <= b, x >= 0 com A, b, c > 0 (factível e limitado)."""
    rng = np.random.default_rng(semente)
    m, n = rng.integers(2, 5), rng.integers(2, 5)
    A = rng.integers(1, 10, size=(m, n))
    b = rng.integers(10, 50, size=m)
    c = rng.integers(1, 10, size=n)
    return A, b, c


@pytest.mark.parametrize("semente", SEMENTES)
def test_simplex_revisado_e_tabelas_vs_highs(semente):
    A, b, c = pl_factivel_limitado(semente)
    m, n = A.shape
    A_pad = np.hstack([A, np.eye(m, dtype=int)])
    c_pad = np.concatenate([-c, np.zeros(m, dtype=int)])
    base = list(range(n, n + m))
    ref = linprog(-c, A_ub=A, b_ub=b, method="highs")
    for regra in ("dantzig", "bland"):
        rev = simplex_revisado(A_pad, b, c_pad, base, regra=regra)
        tab = simplex_tabelas(A_pad, b, c_pad, base, regra=regra)
        assert rev.f == pytest.approx(ref.fun, abs=1e-7)
        assert float(tab.f) == pytest.approx(ref.fun, abs=1e-7)


@pytest.mark.parametrize("semente", SEMENTES)
def test_duas_fases_vs_highs(semente):
    """Igualdades e desigualdades mistas: factível, infactível ou ilimitado."""
    rng = np.random.default_rng(1000 + semente)
    m, n = rng.integers(2, 4), rng.integers(3, 6)
    A = rng.integers(-5, 6, size=(m, n))
    b = rng.integers(-10, 11, size=m)
    c = rng.integers(-5, 6, size=n)
    ref = linprog(c, A_eq=A, b_eq=b, method="highs")
    res = duas_fases(A, b, c)
    esperado = {0: "otimo", 2: "infactivel", 3: "ilimitado"}[ref.status]
    assert res.status == esperado
    if esperado == "otimo":
        assert float(res.f) == pytest.approx(ref.fun, abs=1e-7)


@pytest.mark.parametrize("semente", range(15))
def test_branch_and_bound_vs_milp(semente):
    rng = np.random.default_rng(2000 + semente)
    n = int(rng.integers(2, 5))
    A = rng.integers(1, 10, size=(2, n))
    b = rng.integers(10, 30, size=2)
    c = rng.integers(1, 10, size=n)
    p = ProblemaLinear("max", c, A, ["<=", "<="], b, inteiras=[True] * n)
    bb = branch_and_bound(p)
    ref = resolver(p)
    assert bb.status == ref.status == "otimo"
    assert bb.z == pytest.approx(ref.valor, abs=1e-6)


def grafo_aleatorio(semente, negativos=False):
    rng = np.random.default_rng(3000 + semente)
    n = 7
    arcos = []
    for i, j in itertools.permutations(range(1, n + 1), 2):
        if rng.random() < 0.35:
            w = int(rng.integers(-2 if negativos and i < j else 1, 15))
            arcos.append((i, j, w))
    return arcos


@pytest.mark.parametrize("semente", range(15))
def test_dijkstra_e_ford_vs_networkx(semente):
    arcos = grafo_aleatorio(semente)
    G = nx.DiGraph()
    G.add_nodes_from(range(1, 8))
    G.add_weighted_edges_from(arcos)
    ref = nx.single_source_dijkstra_path_length(G, 1)
    d, _, _ = redes.dijkstra(arcos, 1)
    d_ford, _ = redes.ford(arcos, 1)
    for v in ref:
        assert d[v] == ref[v] and d_ford[v] == ref[v]


@pytest.mark.parametrize("semente", range(15))
def test_ford_com_arcos_negativos_vs_networkx(semente):
    arcos = grafo_aleatorio(semente, negativos=True)   # negativos só em i < j: sem circuito
    G = nx.DiGraph()
    G.add_weighted_edges_from(arcos)
    if 1 not in G:
        pytest.skip("nó de origem isolado")
    ref = nx.single_source_bellman_ford_path_length(G, 1)
    d, _ = redes.ford(arcos, 1)
    for v, dist in ref.items():
        assert d[v] == dist


@pytest.mark.parametrize("semente", range(15))
def test_kruskal_vs_networkx(semente):
    rng = np.random.default_rng(4000 + semente)
    arestas = [(i, j, int(rng.integers(1, 20)))
               for i, j in itertools.combinations(range(1, 8), 2) if rng.random() < 0.6]
    G = nx.Graph()
    G.add_weighted_edges_from(arestas)
    if not nx.is_connected(G):
        pytest.skip("grafo desconexo")
    _, custo, _ = redes.kruskal(arestas)
    assert custo == nx.minimum_spanning_tree(G).size(weight="weight")


@pytest.mark.parametrize("semente", range(15))
def test_ford_fulkerson_vs_networkx(semente):
    rng = np.random.default_rng(5000 + semente)
    nos = ["s", "a", "b", "c", "d", "t"]
    arcos = [(i, j, int(rng.integers(1, 12))) for i, j in itertools.permutations(nos, 2)
             if i != "t" and j != "s" and rng.random() < 0.45]
    G = nx.DiGraph()
    G.add_nodes_from(nos)
    for i, j, u in arcos:
        G.add_edge(i, j, capacity=u)
    ref = nx.maximum_flow_value(G, "s", "t")
    ff = redes.ford_fulkerson(arcos, "s", "t")
    assert ff["valor"] == ref
    corte = sum(u for i, j, u in arcos if i in ff["corte"] and j not in ff["corte"])
    assert corte == ref                              # fluxo máximo = corte mínimo


@pytest.mark.parametrize("semente", range(15))
def test_simplex_redes_vs_networkx(semente):
    """Arborescência a partir do nó 1 garante árvore inicial factível."""
    rng = np.random.default_rng(6000 + semente)
    n = 6
    arvore = [(int(rng.integers(1, j)), j) for j in range(2, n + 1)]
    custos = {a: int(rng.integers(5, 15)) for a in arvore}
    for i, j in itertools.permutations(range(1, n + 1), 2):
        if (i, j) not in custos and (j, i) not in custos and rng.random() < 0.3:
            custos[(i, j)] = int(rng.integers(1, 15))
    demandas = {v: int(rng.integers(0, 5)) for v in range(2, n + 1)}
    b = {1: sum(demandas.values()), **{v: -d for v, d in demandas.items()}}
    res = redes.simplex_redes(b, custos, arvore)
    M = nx.DiGraph()
    for v, bv in b.items():
        M.add_node(v, demand=-bv)
    for (i, j), c in custos.items():
        M.add_edge(i, j, weight=c)
    assert res["status"] == "otimo"
    assert res["custo"] == pytest.approx(nx.min_cost_flow_cost(M))
