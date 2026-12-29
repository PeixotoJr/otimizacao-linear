# %% [markdown]
# # OTL-T15 — Branch-and-bound e corte de Gomory
#
# Árvore de *branch-and-bound* do problema didático dos slides e corte de Gomory
# a partir da tabela simplex ótima (Seções 3.9.1 e 3.9.2).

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
from otimizacao.inteira import (
    branch_and_bound,
    corte_gomory,
    corte_nas_variaveis_originais,
)
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.simplex import simplex_tabelas

# %% [markdown]
# ## Branch-and-bound (profundidade, ramo $\le$ primeiro)

# %%
p = ProblemaLinear.de_dict(carregar("bb_2variaveis"))
bb = branch_and_bound(p)
for no in bb.nos:
    x = "—" if no.x is None else tuple(round(float(v), 4) for v in no.x)
    z = "—" if no.z is None else f"{no.z:.4g}"
    pai = "" if no.pai is None else f" (pai P{no.pai}, {no.ramo})"
    print(f"P{no.id}{pai}: x = {x}, z = {z} -> {no.decisao}")
print(f"Ótimo inteiro: x = {bb.x.tolist()}, z = {bb.z:g}; nós resolvidos: {len(bb.nos)}")
print("HiGHS (MILP):", resolver(p).valor)

# %% [markdown]
# ## Corte de Gomory

# %%
g = ProblemaLinear.de_dict(carregar("gomory_2variaveis"))
fp = para_forma_padrao(g)
res = simplex_tabelas(fp.A.astype(int), fp.b.astype(int), fp.c.astype(int), base=[2, 3])
otima = res.iteracoes[-1]
print(otima.como_texto(["x1", "x2", "x3", "x4"]))
linha = otima.linhas[otima.base.index(1)]          # linha de x2 (termo 3/2)
nao_basicas = [j for j in range(4) if j not in otima.base]
coef, f0 = corte_gomory(linha, nao_basicas)
print("Corte:", " + ".join(f"{c}*x{j + 1}" for j, c in enumerate(coef) if c), ">=", f0)
gx, h = corte_nas_variaveis_originais(coef, f0, fp.A[:, :2], fp.b, folgas=[2, 3])
print(f"Nas variáveis originais: {gx[0]:g}*x1 + {gx[1]:g}*x2 <= {h:g}")
com_corte = resolver(g.com_restricao(gx, "<=", h), relaxar=True)
print("Relaxação com o corte: z =", com_corte.valor)
