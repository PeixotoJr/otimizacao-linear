# %% [markdown]
# # OTL-T02 — Modelagem: mistura, transporte e corte
#
# Três aplicações da Seção 2.2 com instâncias didáticas autorais, resolvidas com
# PuLP/CBC.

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

CBC = pulp.PULP_CBC_CMD(msg=0)

# %% [markdown]
# ## 1. Mistura (ração de custo mínimo)
#
# $\min \sum_j c_j x_j$ s.a. $\sum_j x_j = 1$, proteína $\ge 20\%$, fibra $\le 5\%$.

# %%
mistura = carregar("mistura_racao")
ing = mistura["ingredientes"]
req = mistura["requisitos"]
m = pulp.LpProblem("mistura", pulp.LpMinimize)
x = {g["nome"]: pulp.LpVariable(g["nome"], lowBound=0) for g in ing}
m += pulp.lpSum(g["custo"] * x[g["nome"]] for g in ing)
m += pulp.lpSum(x.values()) == 1, "total"
m += pulp.lpSum(g["proteina"] * x[g["nome"]] for g in ing) >= req["proteina_min"], "proteina"
m += pulp.lpSum(g["fibra"] * x[g["nome"]] for g in ing) <= req["fibra_max"], "fibra"
m.solve(CBC)
print("Mistura:", pulp.LpStatus[m.status], f"custo = R$ {pulp.value(m.objective):.3f}/kg")
for nome, v in x.items():
    print(f"  {nome}: {v.varValue:.3f} kg/kg")
print("  folgas:", {n: round(r.slack, 6) for n, r in m.constraints.items()})

# %% [markdown]
# ## 2. Transporte (2 fábricas, 3 centros)

# %%
tr = carregar("transporte_2x3")
origens, destinos, C = tr["origens"], tr["destinos"], tr["custos"]
m = pulp.LpProblem("transporte", pulp.LpMinimize)
x = {(o, d): pulp.LpVariable(f"x_{o}_{d}", lowBound=0) for o in origens for d in destinos}
m += pulp.lpSum(C[o][d] * x[o, d] for o, d in x)
for o in origens:
    m += pulp.lpSum(x[o, d] for d in destinos) == origens[o], f"oferta_{o}"
for d in destinos:
    m += pulp.lpSum(x[o, d] for o in origens) == destinos[d], f"demanda_{d}"
m.solve(CBC)
print("Transporte:", pulp.LpStatus[m.status], f"custo = R$ {pulp.value(m.objective):.0f}")
print("  fluxos > 0:", {k: v.varValue for k, v in x.items() if v.varValue > 1e-9})

# %% [markdown]
# ## 3. Corte de bobinas (padrões de corte)
#
# Cada tonelada cortada no padrão $j$ produz toneladas de cada sub-bobina na
# proporção das larguras: $q_{ij} \cdot w_i / W$.

# %%
corte = carregar("corte_bobinas")
W = corte["largura_mestre"]
itens, padroes = corte["itens"], corte["padroes"]
rend = [[p["quantidades"][i] * it["largura"] / W for p in padroes]
        for i, it in enumerate(itens)]
m = pulp.LpProblem("corte", pulp.LpMinimize)
x = [pulp.LpVariable(p["nome"], lowBound=0) for p in padroes]
m += pulp.lpSum(x)
for i, it in enumerate(itens):
    m += pulp.lpSum(rend[i][j] * x[j] for j in range(len(x))) >= it["demanda"], it["nome"]
m.solve(CBC)
total = pulp.value(m.objective)
print("Corte:", pulp.LpStatus[m.status], f"total cortado = {total:.2f} t")
print("  padrões:", {v.name: round(v.varValue, 2) for v in x})
intuitivo = itens[0]["demanda"] / rend[0][0] + itens[1]["demanda"] / rend[1][2]
print(f"  solução intuitiva (P1 para A, P3 para B) = {intuitivo:.1f} t; "
      f"economia = {intuitivo - total:.1f} t")

# %% [markdown]
# ## Interpretação e limitações
#
# - Mistura: proteína e fibra ficam nos limites (restrições ativas).
# - Transporte: com dados inteiros, a solução é inteira (estrutura de rede).
# - Corte: combinar padrões reduz o aço cortado; a solução contínua ainda precisa
#   ser arredondada para bobinas inteiras (Cap. 3).
