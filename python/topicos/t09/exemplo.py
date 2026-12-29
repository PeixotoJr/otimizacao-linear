# %% [markdown]
# # OTL-T09 — Programação de metas
#
# Metas sobre o exemplo-guia: lucro $\ge$ R\$ 1500/dia e montagem $\le$ 40 h
# (excesso = horas extras ao custo $w$ R\$/h). Teste e placas são rígidas
# (Seção 2.9).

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

d = carregar("inversores_metas")


def resolver_metas(w: float) -> dict:
    """Minimiza falta de lucro + w * horas extras."""
    m = pulp.LpProblem("metas", pulp.LpMinimize)
    x = [pulp.LpVariable(f"x{j + 1}", lowBound=0) for j in range(2)]
    d1m, d1p, d2m, d2p = (pulp.LpVariable(n, lowBound=0) for n in ("d1m", "d1p", "d2m", "d2p"))
    m += d1m + w * d2p
    m += pulp.lpSum(d["lucro"][j] * x[j] for j in range(2)) + d1m - d1p == d["meta_lucro"]
    m += pulp.lpSum(d["montagem"]["coef"][j] * x[j] for j in range(2)) + d2m - d2p \
        == d["montagem"]["meta"]
    for r in d["rigidas"]:
        m += pulp.lpSum(r["coef"][j] * x[j] for j in range(2)) <= r["rhs"], r["nome"]
    m.solve(pulp.PULP_CBC_CMD(msg=0))
    lucro = sum(d["lucro"][j] * x[j].varValue for j in range(2))
    return {"status": pulp.LpStatus[m.status], "x1": x[0].varValue, "x2": x[1].varValue,
            "horas_extras": d2p.varValue, "falta_lucro": d1m.varValue, "lucro": lucro}


# %% [markdown]
# ## Efeito do custo da hora extra

# %%
for w in d["custos_hora_extra"]:
    r = resolver_metas(w)
    print(f"w = R$ {w}/h: x = ({r['x1']:g}, {r['x2']:g}), horas extras = "
          f"{r['horas_extras']:g} h, falta de lucro = {r['falta_lucro']:g}, "
          f"lucro = {r['lucro']:g}")

# %% [markdown]
# ## Interpretação
#
# O limiar é o preço-sombra da montagem (R\$ 20/h, ver T11): abaixo dele compensa
# pagar horas extras para atingir a meta de lucro.
