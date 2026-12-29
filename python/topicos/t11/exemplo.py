# %% [markdown]
# # OTL-T11 — Análise de sensibilidade e preços-sombra
#
# Faixas de validade dos recursos e dos lucros do exemplo-guia (Seção 2.10.3) e
# leitura de preços-sombra e folgas no PuLP (código dos slides).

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
from otimizacao.forma_padrao import para_forma_padrao
from otimizacao.modelos import ProblemaLinear
from otimizacao.sensibilidade import faixas_custos, faixas_rhs, multiplicadores

dados = carregar("inversores")
fp = para_forma_padrao(ProblemaLinear.de_dict(dados))
BASE_OTIMA = [1, 0, 4]  # x2, x1, x5 (tabela ótima)

# %% [markdown]
# ## Código PuLP dos slides

# %%
m = pulp.LpProblem("Inversores", pulp.LpMaximize)
x1 = pulp.LpVariable("x1", lowBound=0)     # inversor A / dia
x2 = pulp.LpVariable("x2", lowBound=0)     # inversor B / dia
m += 40 * x1 + 30 * x2                     # lucro (R$/dia)
m += x1 + x2 <= 40, "montagem"
m += 2 * x1 + x2 <= 60, "teste"
m += x2 <= 30, "placa"
m.solve(pulp.PULP_CBC_CMD(msg=0))
print(pulp.LpStatus[m.status], x1.varValue, x2.varValue, pulp.value(m.objective))
for nome, r in m.constraints.items():
    print(nome, "preco-sombra =", r.pi, "folga =", r.slack)

# %% [markdown]
# ## Faixas de validade dos recursos

# %%
lam = multiplicadores(fp.A, fp.c, BASE_OTIMA)
for r, (lo, hi), lam_i in zip(dados["restricoes"], faixas_rhs(fp.A, fp.b, BASE_OTIMA),
                             lam, strict=True):
    print(f"{r['nome']}: atual {r['rhs']}, faixa [{lo:g}, {hi:g}], "
          f"preço-sombra (lucro) = {-lam_i + 0.0:g}")

# %% [markdown]
# ## Faixas de validade dos lucros (com o outro lucro fixo)

# %%
for j, nome in enumerate(["x1 (inversor A)", "x2 (inversor B)"]):
    lo, hi = faixas_custos(fp.A, fp.c, BASE_OTIMA)[j]
    # forma padrão minimiza -lucro: a faixa do lucro é [-hi, -lo]
    print(f"lucro de {nome}: atual {dados['c'][j]}, faixa [{-hi:g}, {-lo:g}]")
