# %% [markdown]
# # OTL-T04 — Resolução gráfica
#
# Exemplo-guia: $\max 40x_1 + 30x_2$ s.a. montagem $x_1 + x_2 \le 40$,
# teste $2x_1 + x_2 \le 60$, placas $x_2 \le 30$, $x \ge 0$ (Seção 2.5).

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from otimizacao.dados import carregar  # noqa: E402
from otimizacao.grafico import desenhar, otimo_por_vertices, vertices  # noqa: E402

dados = carregar("inversores")
c = dados["c"]
A = [r["coef"] for r in dados["restricoes"]]
b = [r["rhs"] for r in dados["restricoes"]]
nomes = [r["nome"] for r in dados["restricoes"]]

# %% [markdown]
# ## Vértices e valor da função objetivo em cada um

# %%
for v in vertices(A, b):
    print(f"vértice {tuple(float(t) for t in v)}: z = {c[0] * v[0] + c[1] * v[1]:g}")
x_otimo, z_otimo = otimo_por_vertices(c, A, b)
print(f"Ótimo: x = {tuple(float(t) for t in x_otimo)}, z = {z_otimo:g}")

# %% [markdown]
# ## Restrições ativas e folgas no ótimo

# %%
for nome, linha, rhs in zip(nomes, A, b, strict=True):
    uso = linha[0] * x_otimo[0] + linha[1] * x_otimo[1]
    print(f"{nome}: usa {uso:g} de {rhs} -> folga {rhs - uso:g}"
          + (" (ativa)" if abs(rhs - uso) < 1e-9 else ""))

# %% [markdown]
# ## Gráfico com curvas de nível

# %%
ax = desenhar(c, A, b, nomes, niveis=(600, 1200, 1400))
ax.set_title("Exemplo-guia: região factível e curvas de nível")
saida = AQUI / "regiao_factivel.png"
plt.savefig(saida, dpi=120, bbox_inches="tight")
print(f"Figura salva em {saida.name}")

# %% [markdown]
# ## Interpretação
#
# Produzir 20 inversores A e 20 B por dia rende R\$ 1400; montagem e teste ficam
# esgotados e sobram 10 placas. Se existe solução ótima, existe um vértice ótimo.
