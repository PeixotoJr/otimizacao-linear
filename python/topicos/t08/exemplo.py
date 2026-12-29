# %% [markdown]
# # OTL-T08 — Solução básica factível inicial: método das duas fases
#
# $\min x_1 + x_2$ s.a. $x_1 + 2x_2 \ge 4$, $3x_1 + x_2 \ge 6$, $x \ge 0$:
# não há base inicial óbvia (Seção 2.8).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

from fractions import Fraction

from otimizacao.dados import carregar
from otimizacao.forma_padrao import para_forma_padrao
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.simplex import duas_fases

p = ProblemaLinear.de_dict(carregar("fase_i_exemplo"))
fp = para_forma_padrao(p)
print("Forma padrão: colunas", fp.colunas)

# %% [markdown]
# ## Duas fases (Fase I com variáveis artificiais; regra de Bland)

# %%
res = duas_fases(fp.A.astype(int), fp.b.astype(int), fp.c.astype(int))
n_fase1 = sum(1 for t in res.iteracoes if len(t.c_rel) > fp.A.shape[1])  # com artificiais
print(f"Tabelas da Fase I: {n_fase1}; total de tabelas: {len(res.iteracoes)}")
print("Status:", res.status)
x = fp.recuperar([float(v) for v in res.x])
print(f"x* = ({Fraction(x[0]).limit_denominator()}, {Fraction(x[1]).limit_denominator()})"
      f" = {x.tolist()}, f* = {res.f}")

# %% [markdown]
# ## Casos especiais detectados pelas duas fases

# %%
infactivel = ProblemaLinear("min", [1, 1], [[1, 1], [1, 1]], ["<=", ">="], [2, 5])
fpi = para_forma_padrao(infactivel)
print("x1 + x2 <= 2 e x1 + x2 >= 5:",
      duas_fases(fpi.A.astype(int), fpi.b.astype(int), fpi.c.astype(int)).status)

# %% [markdown]
# ## Validação contra o HiGHS

# %%
ref = resolver(p)
print(f"HiGHS: x = {ref.x.tolist()}, f = {ref.valor:g}")
assert abs(float(res.f) - ref.valor) < 1e-9
