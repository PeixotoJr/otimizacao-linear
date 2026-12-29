# %% [markdown]
# # OTL-T07 — Método simplex em tabelas
#
# Tabelas do exemplo-guia com frações exatas, idênticas às dos slides do
# Capítulo 2 (Seção 2.7). A linha de custos relativos traz, à direita, $-f$.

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
from otimizacao.simplex import simplex_tabelas

fp = para_forma_padrao(ProblemaLinear.de_dict(carregar("inversores")))
nomes = ["x1", "x2", "x3", "x4", "x5"]

# %% [markdown]
# ## Tabelas (regra de Dantzig: entra o menor custo relativo)

# %%
res = simplex_tabelas(fp.A.astype(int), fp.b.astype(int), fp.c.astype(int), base=[2, 3, 4])
for k, t in enumerate(res.iteracoes):
    print(f"Iteração {k}")
    print(t.como_texto(nomes))
    if t.entra is not None:
        print(f"-> entra {nomes[t.entra]}, sai {nomes[t.sai]}\n")
print(f"\nÓtimo: x = {[str(v) for v in res.x]}, f = {res.f}, z = {-res.f}")

# %% [markdown]
# ## Interpretação
#
# Os custos relativos das folgas na tabela ótima (20 e 10) são os preços-sombra
# de montagem e teste; a placa tem custo relativo zero porque sobra.
