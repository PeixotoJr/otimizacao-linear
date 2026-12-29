# %% [markdown]
# # OTL-T13 — Otimização linear em teoria de jogos
#
# Jogo de soma zero 2x3: estratégia mista ótima do jogador linha por otimização
# linear; a estratégia do jogador coluna sai das variáveis duais (Seção 2.11).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

import pulp
from otimizacao.dados import carregar

jogo = carregar("jogo_2x3")
G = jogo["ganhos"]
L, C = range(len(G)), range(len(G[0]))

# %% [markdown]
# ## Problema do jogador linha
#
# $\max v$ s.a. $\sum_i a_{ij} p_i \ge v\;\forall j$, $\sum_i p_i = 1$, $p \ge 0$.

# %%
m = pulp.LpProblem("jogo", pulp.LpMaximize)
p = [pulp.LpVariable(f"p{i + 1}", lowBound=0) for i in L]
v = pulp.LpVariable("v")
m += v
m += pulp.lpSum(p) == 1, "probabilidades"
for j in C:
    m += pulp.lpSum(G[i][j] * p[i] for i in L) >= v, jogo["colunas"][j]
m.solve(pulp.PULP_CBC_CMD(msg=0))
print("Status:", pulp.LpStatus[m.status])
print("Estratégia da linha:", {jogo["linhas"][i]: p[i].varValue for i in L})
print("Valor do jogo:", v.varValue)

# %% [markdown]
# ## Estratégia do jogador coluna (variáveis duais)

# %%
q = {jogo["colunas"][j]: abs(m.constraints[jogo["colunas"][j]].pi) for j in C}
print("Estratégia da coluna:", q)
ganho_vs_q = [sum(G[i][j] * q[jogo["colunas"][j]] for j in C) for i in L]
print("Ganho esperado de cada linha contra q:", ganho_vs_q)
