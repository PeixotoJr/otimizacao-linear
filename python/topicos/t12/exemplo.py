# %% [markdown]
# # OTL-T12 — Dual simplex e reotimização
#
# Inclusão da restrição $x_1 \le 15$ (limite de fornecimento) na tabela ótima do
# exemplo-guia e reotimização pelo dual simplex (Seções 2.10.4 a 2.10.6).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

from otimizacao.dados import carregar
from otimizacao.dual_simplex import adicionar_restricao, dual_simplex
from otimizacao.forma_padrao import para_forma_padrao
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.simplex import simplex_tabelas

dados = carregar("inversores")
p = ProblemaLinear.de_dict(dados)
fp = para_forma_padrao(p)
nomes = ["x1", "x2", "x3", "x4", "x5", "x6"]
otima = simplex_tabelas(fp.A.astype(int), fp.b.astype(int), fp.c.astype(int),
                        base=[2, 3, 4]).iteracoes[-1]

# %% [markdown]
# ## Nova restrição na tabela ótima

# %%
nova = dados["restricao_adicional"]
coef = list(nova["coef"]) + [0, 0, 0]          # x1 <= 15 nas colunas x1..x5
tab = adicionar_restricao(otima, coef, nova["rhs"])
print(tab.como_texto(nomes))
print("A folga x6 é negativa: a solução atual viola a nova restrição.")

# %% [markdown]
# ## Dual simplex

# %%
res = dual_simplex(tab)
for t in res.iteracoes:
    if t.entra is not None:
        print(f"sai {nomes[t.sai]}, entra {nomes[t.entra]}")
print(res.iteracoes[-1].como_texto(nomes))
z_antes, z_depois = otima.menos_f, -res.f      # z = -f (problema de lucro)
print(f"Novo ótimo: x1 = {res.x[0]}, x2 = {res.x[1]}, z = {z_depois}; "
      f"a restrição custa {z_antes - z_depois} R$/dia")

# %% [markdown]
# ## Validação contra o HiGHS

# %%
ref = resolver(p.com_restricao(nova["coef"], nova["tipo"], nova["rhs"]))
print(f"HiGHS: x = {ref.x.tolist()}, z = {ref.valor:g}")
assert abs(float(-res.f) - ref.valor) < 1e-9
