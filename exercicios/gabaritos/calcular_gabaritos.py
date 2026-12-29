"""Calcula os números de todos os gabaritos dos exercícios.

Uso:
    python exercicios/gabaritos/calcular_gabaritos.py          # todos
    python exercicios/gabaritos/calcular_gabaritos.py E07      # um exercício

Cada bloco começa com ``== Exx ==``. Os gabaritos em ``exercicios/gabaritos/*.md``
reproduzem esses blocos, e ``tests/reprodutibilidade/test_gabaritos.py`` confere que
continuam iguais. Usa apenas instâncias autorais de ``dados/didaticos/``.
"""

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(RAIZ / "python"))

import networkx as nx  # noqa: E402
import numpy as np  # noqa: E402
import pulp  # noqa: E402
from otimizacao import dados, redes  # noqa: E402
from otimizacao.grafico import otimo_por_vertices  # noqa: E402
from otimizacao.inteira import branch_and_bound  # noqa: E402
from otimizacao.modelos import ProblemaLinear  # noqa: E402
from otimizacao.sensibilidade import faixas_custos  # noqa: E402

CBC = pulp.PULP_CBC_CMD(msg=0)


def fmt(v: float) -> str:
    return f"{v:g}"


# ------------------------------------------------------------------ T01
def mrp(cap: float) -> tuple[str, float | None]:
    d = dados.carregar("mrp_didatico")
    T, ITENS = range(1, d["semanas"] + 1), (1, 2)
    dem = {t: d["demanda_item1"][t - 1] for t in T}
    h = {i: d["custo_estoque"][str(i)] for i in ITENS}
    S = {i: d["custo_setup"][str(i)] for i in ITENS}
    c = {i: d["custo_unitario"][str(i)] for i in ITENS}
    a = {i: d["horas_por_unidade"][str(i)] for i in ITENS}
    M = sum(dem.values())
    m = pulp.LpProblem("MRP", pulp.LpMinimize)
    x = pulp.LpVariable.dicts("x", (ITENS, T), lowBound=0)
    e = pulp.LpVariable.dicts("I", (ITENS, T), lowBound=0)
    y = pulp.LpVariable.dicts("y", (ITENS, T), cat="Binary")
    m += pulp.lpSum(S[i] * y[i][t] + c[i] * x[i][t] + h[i] * e[i][t] for i in ITENS for t in T)
    for t in T:
        m += e[1][t] == (e[1][t - 1] if t > 1 else 0) + x[1][t] - dem[t]
        m += e[2][t] == (e[2][t - 1] if t > 1 else 0) + x[2][t] - x[1][t]
        m += pulp.lpSum(a[i] * x[i][t] for i in ITENS) <= cap
        for i in ITENS:
            m += x[i][t] <= M * y[i][t]
    m.solve(CBC)
    status = pulp.LpStatus[m.status]
    return status, (pulp.value(m.objective) if status == "Optimal" else None)


def e02():
    print("Capacidade (h/semana) | status | custo ótimo")
    for cap in (60, 70, 80, 90, 100, 120):
        status, custo = mrp(cap)
        print(f"{cap:>5} | {status} | {fmt(custo) if custo is not None else '-'}")


# ------------------------------------------------------------------ T04
def e03():
    A, b = [[1, 1], [2, 1], [0, 1]], [40, 60, 30]
    for c1 in (40, 70):
        x, z = otimo_por_vertices([c1, 30], A, b)
        print(f"lucro de A = {c1}: x* = ({fmt(x[0])}, {fmt(x[1])}), z* = {fmt(z)}")
    # faixa de c1 (forma de minimização: custo -c1) que mantém a base {x1, x2, f3}
    A_pad = np.array([[1, 1, 1, 0, 0], [2, 1, 0, 1, 0], [0, 1, 0, 0, 1]], dtype=float)
    lo, hi = faixas_custos(A_pad, np.array([-40, -30, 0, 0, 0], dtype=float), [1, 0, 4])[0]
    print(f"(20, 20) permanece ótimo para {fmt(-hi)} <= c1 <= {fmt(-lo)}; "
          f"acima de {fmt(-lo)} o ótimo passa a (30, 0)")


# ------------------------------------------------------------------ T11
def e04():
    tr = dados.carregar("transporte_2x3")
    origens, D = list(tr["origens"]), list(tr["destinos"])
    m = pulp.LpProblem("transporte", pulp.LpMinimize)
    x = pulp.LpVariable.dicts("x", (origens, D), lowBound=0)
    m += pulp.lpSum(tr["custos"][o][d] * x[o][d] for o in origens for d in D)
    for o in origens:
        m += pulp.lpSum(x[o][d] for d in D) <= tr["origens"][o], f"oferta_{o}"
    for d in D:
        m += pulp.lpSum(x[o][d] for o in origens) >= tr["destinos"][d], f"demanda_{d}"
    m.solve(CBC)
    print(f"Transporte: custo {fmt(pulp.value(m.objective))}")
    for nome, r in m.constraints.items():
        print(f"  {nome}: pi = {fmt(r.pi + 0.0)}, slack = {fmt(r.slack + 0.0)}")

    co = dados.carregar("corte_bobinas")
    W, itens, padroes = co["largura_mestre"], co["itens"], co["padroes"]
    m = pulp.LpProblem("corte", pulp.LpMinimize)
    t = {p["nome"]: pulp.LpVariable(p["nome"], lowBound=0) for p in padroes}
    m += pulp.lpSum(t.values())
    for i, it in enumerate(itens):
        m += pulp.lpSum(p["quantidades"][i] * it["largura"] / W * t[p["nome"]]
                        for p in padroes) >= it["demanda"], f"demanda_{it['nome']}"
    m.solve(CBC)
    print(f"Corte: total {pulp.value(m.objective):.2f} t; "
          + ", ".join(f"{k} = {v.varValue:.2f}" for k, v in t.items()))
    for nome, r in m.constraints.items():
        print(f"  {nome}: pi = {r.pi + 0.0:.4f}, slack = {fmt(round(r.slack, 9) + 0.0)}")


# ------------------------------------------------------------------ T14/T15
def e05():
    mo = dados.carregar("mochila_5itens")
    n = len(mo["pesos"])
    A = [mo["pesos"]] + [[1 if j == k else 0 for j in range(n)] for k in range(n)]
    p = ProblemaLinear("max", mo["valores"], A, ["<="] * (n + 1),
                       [mo["capacidade"]] + [1] * n, inteiras=[True] * n)
    r = branch_and_bound(p)
    for no in r.nos:
        x = "-" if no.x is None else "(" + ", ".join(f"{v:.3g}" for v in no.x) + ")"
        z = "-" if no.z is None else f"{no.z:.4g}"
        print(f"P{no.id} [{no.ramo}] x = {x}, z = {z}: {no.decisao}")
    print(f"Ótimo: itens {[j + 1 for j in range(n) if r.x[j] > 0.5]}, valor {fmt(r.z)}, "
          f"{len(r.nos)} nós")


def e06():
    D = dados.carregar("pcv_5cidades")["distancias"]
    n = len(D)
    cortes: list[list[int]] = []
    while True:
        m = pulp.LpProblem("pcv", pulp.LpMinimize)
        x = {(i, j): pulp.LpVariable(f"x_{i}_{j}", cat="Binary")
             for i in range(n) for j in range(n) if i != j}
        m += pulp.lpSum(D[i][j] * x[i, j] for i, j in x)
        for i in range(n):
            m += pulp.lpSum(x[i, j] for j in range(n) if j != i) == 1
            m += pulp.lpSum(x[j, i] for j in range(n) if j != i) == 1
        for S in cortes:
            m += pulp.lpSum(x[i, j] for i in S for j in S if i != j) <= len(S) - 1
        m.solve(CBC)
        prox = {i: j for (i, j), v in x.items() if v.varValue > 0.5}
        ciclos, resto = [], set(prox)
        while resto:
            c = [min(resto)]
            while prox[c[-1]] != c[0]:
                c.append(prox[c[-1]])
            ciclos.append(c)
            resto -= set(c)
        print(f"{len(cortes)} corte(s): custo {fmt(pulp.value(m.objective))}, "
              f"subrotas {[[k + 1 for k in c] for c in ciclos]}")
        if len(ciclos) == 1:
            print("Rota ótima:", "-".join(str(k + 1) for k in ciclos[0] + ciclos[0][:1]))
            return
        cortes.append(min(ciclos, key=len))


# ------------------------------------------------------------------ T16
def e07():
    arcos = [tuple(a) for a in dados.carregar("rede_dijkstra_6nos")["arcos"]]
    d, pred, it = redes.dijkstra(arcos, 3)
    print("Ordem de rotulação permanente:", [p["permanente"] for p in it])
    for v in sorted(d):
        cam = redes.caminho(pred, v) if d[v] < float("inf") else "inalcançável"
        print(f"  nó {v}: d = {fmt(d[v])}, caminho {cam}")


def e08():
    rf = dados.carregar("rede_fluxo_maximo")
    arcos = [tuple(a) for a in rf["arcos"]]
    ordens = {
        "aula": rf["caminhos_aula"],
        "alternativa": [["s", "b", "d", "t"], ["s", "a", "c", "t"], ["s", "a", "d", "c", "t"]],
        "busca em largura (automática)": None,
    }
    for nome, caminhos in ordens.items():
        r = redes.ford_fulkerson(arcos, "s", "t", caminhos=caminhos)
        aum = "; ".join(f"{'-'.join(c)} (+{fmt(v)})" for c, v in r["aumentos"])
        print(f"{nome}: valor {fmt(r['valor'])}; aumentos {aum}")
        print(f"  corte S = {sorted(r['corte'])}")


def e09():
    tr = dados.carregar("transporte_2x3")
    G = nx.DiGraph()
    for o, of in tr["origens"].items():
        G.add_node(o, demand=-of)
    for d, dem in tr["destinos"].items():
        G.add_node(d, demand=dem)
    excesso = sum(tr["origens"].values()) - sum(tr["destinos"].values())
    G.add_node("folga", demand=excesso)            # absorve a oferta não usada
    for o in tr["origens"]:
        G.add_edge(o, "folga", weight=0)
        for d in tr["destinos"]:
            G.add_edge(o, d, weight=tr["custos"][o][d])
    fluxo = nx.min_cost_flow(G)
    custo = nx.cost_of_flow(G, fluxo)
    print(f"Custo (nx.min_cost_flow): {fmt(custo)}")
    for o in tr["origens"]:
        envios = {d: q for d, q in fluxo[o].items() if q and d != "folga"}
        print(f"  {o}: {envios}, sobra {fluxo[o]['folga']}")


EXERCICIOS = {"E02": e02, "E03": e03, "E04": e04, "E05": e05, "E06": e06, "E07": e07,
              "E08": e08, "E09": e09}

if __name__ == "__main__":
    for chave in sys.argv[1:] or EXERCICIOS:
        print(f"== {chave} ==")
        EXERCICIOS[chave]()
