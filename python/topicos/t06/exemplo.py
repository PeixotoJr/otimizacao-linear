# %% [markdown]
# # OTL-T06 — Algoritmo simplex revisado
#
# Execução do algoritmo da Seção 2.6.3 no exemplo-guia, com as quantidades de
# cada iteração, e validação contra o HiGHS.

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

from otimizacao.dados import carregar
from otimizacao.forma_padrao import para_forma_padrao
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.simplex import simplex_revisado

p = ProblemaLinear.de_dict(carregar("inversores"))
fp = para_forma_padrao(p)
nomes = ["x1", "x2", "x3", "x4", "x5"]

# %% [markdown]
# ## Iterações

# %%
res = simplex_revisado(fp.A, fp.b, fp.c, base=[2, 3, 4])
for it_num, it in enumerate(res.iteracoes):
    base = [nomes[j] for j in it["base"]]
    print(f"Iteração {it_num}: base = {base}, x_B = {it['x_B'].tolist()}, f = {it['f']:g}")
    print(f"  custos relativos = { {nomes[j]: v for j, v in it['c_rel'].items()} }")
    if it["status"] == "continua":
        print(f"  entra {nomes[it['k']]}, y = {it['y'].tolist()}, "
              f"passo = {it['passo']:g}, sai {nomes[it['base'][it['l']]]}")
print("Status:", res.status, "| x =", res.x.tolist(), "| f =", res.f)

# %% [markdown]
# ## Validação contra o HiGHS

# %%
ref = resolver(p)
print(f"HiGHS: x = {ref.x.tolist()}, z = {ref.valor:g}")
assert abs(-res.f - ref.valor) < 1e-9
