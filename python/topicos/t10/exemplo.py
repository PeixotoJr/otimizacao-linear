# %% [markdown]
# # OTL-T10 — Dualidade
#
# Construção do dual do exemplo-guia pelas regras de correspondência, dualidade
# forte e folgas complementares (Seções 2.10.1 e 2.10.2).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

from otimizacao.dados import carregar
from otimizacao.dualidade import construir_dual, folgas_complementares
from otimizacao.modelos import ProblemaLinear, resolver

primal = ProblemaLinear.de_dict(carregar("inversores"))
dual = construir_dual(primal)

# %% [markdown]
# ## Problema dual

# %%
print(f"Dual: {dual.sentido} {dual.c.tolist()} . y")
for nome, linha, tipo, rhs in zip(dual.restricoes, dual.A.tolist(), dual.tipos,
                                  dual.b.tolist(), strict=True):
    print(f"  {nome}: {linha} . y {tipo} {rhs:g}")
print("  sinais das variáveis duais:", dict(zip(dual.variaveis, dual.sinais, strict=True)))

# %% [markdown]
# ## Dualidade forte

# %%
rp, rd = resolver(primal), resolver(dual)
print(f"Primal: x* = {rp.x.tolist()}, z* = {rp.valor:g}")
print(f"Dual:   y* = {rd.x.tolist()}, w* = {rd.valor:g}")
print("Duais do primal (derivada de z* em relação a b):", rp.duais.tolist())

# %% [markdown]
# ## Folgas complementares

# %%
fc = folgas_complementares(primal, rp.x, rd.x)
print("y_i * folga_i =", fc["y_vezes_folga_primal"].tolist())
print("x_j * folga_dual_j =", fc["x_vezes_folga_dual"].tolist())
print("Satisfeitas:", fc["satisfeitas"])
