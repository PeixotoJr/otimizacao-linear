# %% [markdown]
# # OTL-T14 — Otimização inteira: modelagem e formulações
#
# Mochila 0-1 (código dos slides), cobertura de conjuntos, caixeiro-viajante com
# cortes de subrota e formulações fraca × forte da localização (Seções 3.2–3.8).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

import itertools

import pulp
from otimizacao.dados import carregar

CBC = pulp.PULP_CBC_CMD(msg=0)

# %% [markdown]
# ## Mochila 0-1 e sua relaxação linear

# %%
moch = carregar("mochila_5itens")
w, v, W = moch["pesos"], moch["valores"], moch["capacidade"]
J = range(len(w))


def mochila(cat: str) -> tuple[float, list]:
    m = pulp.LpProblem("Mochila", pulp.LpMaximize)
    x = pulp.LpVariable.dicts("x", J, lowBound=0, upBound=1, cat=cat)
    m += pulp.lpSum(v[j] * x[j] for j in J)
    m += pulp.lpSum(w[j] * x[j] for j in J) <= W, "capacidade"
    m.solve(CBC)
    return pulp.value(m.objective), [x[j].varValue for j in J]


z_int, x_int = mochila("Binary")
z_rel, x_rel = mochila("Continuous")
print(z_int, [j + 1 for j in J if x_int[j] > 0.5])
print(f"Relaxação linear: {z_rel:g}, x = {x_rel}")

# %% [markdown]
# ## Cobertura: bases de ambulâncias

# %%
cob = carregar("cobertura_ambulancias")
bases, bairros = cob["bases"], cob["bairros"]
m = pulp.LpProblem("cobertura", pulp.LpMinimize)
y = {k: pulp.LpVariable(f"y_{k}", cat="Binary") for k in bases}
m += pulp.lpSum(bases[k]["custo"] * y[k] for k in bases)
for i in bairros:
    m += pulp.lpSum(y[k] for k in bases if i in bases[k]["cobre"]) >= 1, f"bairro_{i}"
m.solve(CBC)
print("Cobertura: abrir", [k for k in bases if y[k].varValue > 0.5],
      "custo =", pulp.value(m.objective))
coberturas3 = sorted(
    sum(bases[k]["custo"] for k in S) for S in itertools.combinations(bases, 3)
    if set().union(*(bases[k]["cobre"] for k in S)) == set(bairros))
print("Custos de todas as coberturas com 3 bases:", coberturas3)

# %% [markdown]
# ## Caixeiro-viajante: cortes de subrota iterativos

# %%
D = carregar("pcv_5cidades")["distancias"]
n = len(D)


def designacao(cortes):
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
    arcos = {i: j for (i, j), var in x.items() if var.varValue > 0.5}
    return pulp.value(m.objective), arcos


def subrotas(arcos):
    restantes, ciclos = set(arcos), []
    while restantes:
        i = min(restantes)
        ciclo = [i]
        while arcos[ciclo[-1]] != i:
            ciclo.append(arcos[ciclo[-1]])
        ciclos.append(ciclo)
        restantes -= set(ciclo)
    return ciclos


cortes = []
while True:
    custo, arcos = designacao(cortes)
    ciclos = subrotas(arcos)
    print(f"custo {custo:g}: subrotas {[[c + 1 for c in ciclo] for ciclo in ciclos]}")
    if len(ciclos) == 1:
        break
    cortes.append(min(ciclos, key=len))
print("Rota ótima:", "-".join(str(c + 1) for c in ciclos[0] + [ciclos[0][0]]))

# %% [markdown]
# ## Localização: formulação fraca × forte

# %%
loc = carregar("localizacao_3x5")
f, cl = loc["custos_fixos"], loc["custos_atendimento"]
Ii, Jj = range(len(f)), range(len(cl[0]))


def localizacao(forte: bool, inteira: bool) -> float:
    m = pulp.LpProblem("loc", pulp.LpMinimize)
    y = [pulp.LpVariable(f"y{i}", 0, 1, cat="Binary" if inteira else "Continuous")
         for i in Ii]
    x = [[pulp.LpVariable(f"x{i}{j}", 0, 1) for j in Jj] for i in Ii]
    m += pulp.lpSum(f[i] * y[i] for i in Ii) + pulp.lpSum(
        cl[i][j] * x[i][j] for i in Ii for j in Jj)
    for j in Jj:
        m += pulp.lpSum(x[i][j] for i in Ii) == 1
    for i in Ii:
        if forte:
            for j in Jj:
                m += x[i][j] <= y[i]
        else:
            m += pulp.lpSum(x[i][j] for j in Jj) <= len(Jj) * y[i]
    m.solve(CBC)
    return pulp.value(m.objective)


for nome, forte in (("fraca", False), ("forte", True)):
    print(f"Formulação {nome}: relaxação = {localizacao(forte, False):.1f}, "
          f"inteiro = {localizacao(forte, True):.1f}")
