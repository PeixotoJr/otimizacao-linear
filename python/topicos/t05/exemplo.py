# %% [markdown]
# # OTL-T05 — Soluções básicas
#
# Enumeração das partições básicas da forma padrão do exemplo-guia e
# correspondência entre soluções básicas factíveis e vértices (Seção 2.6.1).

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
from otimizacao.modelos import ProblemaLinear
from otimizacao.simplex import enumerar_solucoes_basicas, passo_revisado

fp = para_forma_padrao(ProblemaLinear.de_dict(carregar("inversores")))
nomes = ["x1", "x2", "x3", "x4", "x5"]  # x3, x4, x5: folgas (notação dos slides)

# %% [markdown]
# ## Todas as partições básicas (3 colunas entre 5)

# %%
solucoes = enumerar_solucoes_basicas(fp.A, fp.b, fp.c)
for s in solucoes:
    base = ",".join(nomes[j] for j in s["base"])
    x = [round(float(v), 4) for v in s["x"]]
    estado = "factível" if s["factivel"] else "infactível"
    print(f"base {{{base}}}: x = {x}  f = {s['f']:g}  ({estado})")
factiveis = [s for s in solucoes if s["factivel"]]
print(f"{len(solucoes)} partições não singulares; {len(factiveis)} factíveis (vértices)")

# %% [markdown]
# ## Quantidades do método simplex na base inicial de folgas

# %%
info = passo_revisado(fp.A, fp.b, fp.c, base=[2, 3, 4])
print("x_B =", info["x_B"].tolist())
print("lambda =", info["lam"].tolist())
print("custos relativos =", {nomes[j]: v for j, v in info["c_rel"].items()})
print("entra:", nomes[info["k"]], "| y =", info["y"].tolist())
print("razões:", {nomes[[2, 3, 4][i]]: r for i, r in info["razoes"].items()})
print("sai:", nomes[[2, 3, 4][info["l"]]], "| passo =", info["passo"])
