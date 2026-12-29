# %% [markdown]
# # OTL-T03 — Forma padrão
#
# Conversão do exemplo-guia (maximização com restrições $\le$) e de um problema
# com restrição $\ge$, igualdade e variável livre para a forma padrão
# $\min c^Tx$, $Ax = b$, $x \ge 0$ (Seção 2.4.2).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

import numpy as np
from otimizacao.dados import carregar
from otimizacao.forma_padrao import para_forma_padrao
from otimizacao.modelos import ProblemaLinear, resolver

# %% [markdown]
# ## Exemplo-guia

# %%
p = ProblemaLinear.de_dict(carregar("inversores"))
fp = para_forma_padrao(p)
print("Colunas:", fp.colunas)
print("c =", fp.c.tolist())
print("A =\n", fp.A)
print("b =", fp.b.tolist())

# %% [markdown]
# ## Problema com $\ge$, $=$ e variável livre (didático)
#
# $\max\; 2x_1 - x_2$ s.a. $x_1 + x_2 \ge 2$, $x_1 - x_2 = -1$, $x_1 \le 3$,
# $x_1 \ge 0$, $x_2$ livre.

# %%
q = ProblemaLinear("max", [2, -1], [[1, 1], [1, -1], [1, 0]], [">=", "=", "<="],
                   [2, -1, 3], sinais=[">=0", "livre"])
fq = para_forma_padrao(q)
print("Colunas:", fq.colunas)
print("c =", fq.c.tolist())
print("A =\n", fq.A)
print("b =", fq.b.tolist(), "(a 2ª linha foi multiplicada por -1)")

# %% [markdown]
# ## Verificação: a forma padrão tem o mesmo ótimo

# %%
original = resolver(q)
padrao = resolver(ProblemaLinear("min", fq.c, fq.A, ["="] * len(fq.b), fq.b))
x_rec = fq.recuperar(padrao.x)
print(f"Original: x = {original.x}, z = {original.valor:g}")
print(f"Forma padrão: f = {padrao.valor:g} -> z = {fq.valor_original(padrao.valor):g}, "
      f"x recuperado = {x_rec}")
assert np.isclose(original.valor, fq.valor_original(padrao.valor))
