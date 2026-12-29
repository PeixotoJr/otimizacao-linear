# %% [markdown]
# # OTL-T16 — Otimização em redes
#
# Dijkstra, Ford, CPM, Kruskal, Ford-Fulkerson e simplex para redes nas redes
# didáticas dos slides, com validação pelo NetworkX (Capítulo 4).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

import networkx as nx
from otimizacao import redes
from otimizacao.dados import carregar

# %% [markdown]
# ## Dijkstra (tabela de iterações)

# %%
rd = carregar("rede_dijkstra_6nos")
arcos = [tuple(a) for a in rd["arcos"]]
d, pred, iteracoes = redes.dijkstra(arcos, rd["origem_caminho"])
for k, it in enumerate(iteracoes, start=1):
    rot = {v: (dist, p) for v, (dist, p) in it["rotulos"].items()}
    print(f"It. {k}: permanente {it['permanente']} (d = {it['d_permanente']}); temporários {rot}")
print("Caminho 1->6:", redes.caminho(pred, 6), "comprimento", d[6])

# %% [markdown]
# ## Código NetworkX dos slides

# %%
G = nx.DiGraph()
G.add_weighted_edges_from([(1, 2, 4), (1, 3, 2), (3, 2, 1), (2, 4, 5), (3, 4, 8),
                           (3, 5, 10), (4, 5, 2), (4, 6, 6), (5, 6, 3)])
dist, cam = nx.single_source_dijkstra(G, 1)
print(dist[6], cam[6])                      # 13 [1, 3, 2, 4, 5, 6]

F = nx.DiGraph()
for u, v, cap in [("s", "a", 10), ("s", "b", 8), ("a", "b", 2), ("a", "c", 6), ("a", "d", 4),
                  ("b", "d", 7), ("d", "c", 3), ("c", "t", 9), ("d", "t", 6)]:
    F.add_edge(u, v, capacity=cap)
valor, fluxo = nx.maximum_flow(F, "s", "t")
print(valor)                                # 15
print(nx.minimum_cut_value(F, "s", "t"))    # 15 (teorema fluxo max = corte min)

# %% [markdown]
# ## Arcos negativos: Ford

# %%
rf = carregar("rede_ford_4nos")
arcos_f = [tuple(a) for a in rf["arcos"]]
d_ford, _ = redes.ford(arcos_f, 1)
print("Ford:", d_ford)
try:
    redes.dijkstra(arcos_f, 1)
except ValueError as erro:
    print("Dijkstra:", erro)

# %% [markdown]
# ## Caminho crítico (CPM)

# %%
proj = carregar("projeto_cpm")["atividades"]
r = redes.cpm({k: (v["duracao"], v["predecessoras"]) for k, v in proj.items()})
for a, t in r["tabela"].items():
    print(a, t)
print("Duração:", r["duracao"], "| crítico:", "-".join(r["criticas"]))

# %% [markdown]
# ## Árvore geradora mínima (Kruskal)

# %%
arestas = [tuple(a) for a in carregar("rede_kruskal_6nos")["arestas"]]
arvore, custo, passos = redes.kruskal(arestas)
for e, aceita in passos:
    print(e, "aceita" if aceita else "rejeitada (ciclo)")
print("Custo total:", custo)

# %% [markdown]
# ## Fluxo máximo: Ford-Fulkerson com os caminhos da aula

# %%
rfm = carregar("rede_fluxo_maximo")
ff = redes.ford_fulkerson([tuple(a) for a in rfm["arcos"]], "s", "t",
                          caminhos=rfm["caminhos_aula"])
print("Aumentos:", ff["aumentos"])
print("Fluxo máximo:", ff["valor"], "| corte S =", sorted(ff["corte"]))

# %% [markdown]
# ## Simplex para redes

# %%
rs = carregar("rede_simplex_4nos")
b = {int(k): v for k, v in rs["b"].items()}
custos = {(i, j): c for i, j, c in rs["arcos"]}
sr = redes.simplex_redes(b, custos, [tuple(a) for a in rs["arvore_inicial"]])
for k, it in enumerate(sr["iteracoes"]):
    print(f"It. {k}: árvore {it['arvore']}, custo {it['custo']:g}, u = {it['u']}, "
          f"custos relativos = {it['c_rel']}, entra {it['entra']}, theta = {it['theta']}, "
          f"sai {it['sai']}")
print("Custo ótimo:", sr["custo"])
M = nx.DiGraph()
for v, bv in b.items():
    M.add_node(v, demand=-bv)
for (i, j), c in custos.items():
    M.add_edge(i, j, weight=c)
print("NetworkX min_cost_flow:", nx.min_cost_flow_cost(M))
