# %% [markdown]
# # OTL-T01 — Modelagem de planejamento da produção (MRP com capacidade)
#
# **Problema:** uma fábrica monta um item final (1) a partir de um componente (2).
# Quanto produzir de cada item em cada semana para minimizar custos de preparação,
# produção e estoque, respeitando 80 h semanais de capacidade?
#
# **Dados:** se existir `dados/livro/mrp_secao_1_3.json` (dados da Seção 1.3 de
# Arenales et al., 2011, digitados pelo aluno a partir do seu exemplar), eles são
# usados e o resultado coincide com os slides do Capítulo 1. Caso contrário, usa-se
# a instância autoral `dados/didaticos/mrp_didatico.json`, com a mesma estrutura.

# %%
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
try:
    import otimizacao  # noqa: F401
except ImportError:  # permite executar sem "pip install -e ."
    sys.path.insert(0, str(AQUI.parents[1]))

import pulp
from otimizacao.dados import carregar, carregar_livro

# %% [markdown]
# ## Leitura dos dados

# %%
try:
    dados = carregar_livro("mrp_secao_1_3")
    print("Dados: Seção 1.3 do livro-base (arquivo local do aluno).")
except FileNotFoundError:
    dados = carregar("mrp_didatico")
    print("Dados: instância autoral mrp_didatico (dados do livro não encontrados).")

T = list(range(1, dados["semanas"] + 1))
ITENS = [1, 2]
demanda = {t: dados["demanda_item1"][t - 1] for t in T}
h = {i: dados["custo_estoque"][str(i)] for i in ITENS}
S = {i: dados["custo_setup"][str(i)] for i in ITENS}
c = {i: dados["custo_unitario"][str(i)] for i in ITENS}
a = {i: dados["horas_por_unidade"][str(i)] for i in ITENS}
capacidade = dados["capacidade_horas"]

# %% [markdown]
# ## Modelo (1.1)–(1.5) com custo fixo linearizado por variáveis binárias


# %%
def resolver_mrp(cap: float | None) -> tuple[str, float, dict, dict]:
    """Resolve o MRP; ``cap=None`` ignora a capacidade (lógica da Fase I do MRP)."""
    m = pulp.LpProblem("MRP", pulp.LpMinimize)
    x = pulp.LpVariable.dicts("x", (ITENS, T), lowBound=0)
    estoque = pulp.LpVariable.dicts("I", (ITENS, T), lowBound=0)
    y = pulp.LpVariable.dicts("y", (ITENS, T), cat="Binary")
    limite = cap if cap is not None else sum(demanda.values())
    m += pulp.lpSum(S[i] * y[i][t] + c[i] * x[i][t] + h[i] * estoque[i][t]
                    for i in ITENS for t in T)
    for t in T:
        e1 = estoque[1][t - 1] if t > 1 else 0
        e2 = estoque[2][t - 1] if t > 1 else 0
        m += estoque[1][t] == e1 + x[1][t] - demanda[t]          # (1.2)
        m += estoque[2][t] == e2 + x[2][t] - x[1][t]             # (1.3)
        if cap is not None:
            m += a[1] * x[1][t] + a[2] * x[2][t] <= cap           # (1.4)
        for i in ITENS:
            m += x[i][t] <= limite * y[i][t]                      # liga o setup
    m.solve(pulp.PULP_CBC_CMD(msg=0))
    prod = {(i, t): x[i][t].varValue for i in ITENS for t in T}
    est = {(i, t): estoque[i][t].varValue for i in ITENS for t in T}
    return pulp.LpStatus[m.status], pulp.value(m.objective), prod, est


# %% [markdown]
# ## Plano lote a lote (produzir a demanda de cada semana)

# %%
lote_a_lote = sum(S[i] for i in ITENS) * len(T) + sum(
    c[i] * demanda[t] for i in ITENS for t in T)
horas_lal = [a[1] * demanda[t] + a[2] * demanda[t] for t in T]
print(f"Lote a lote: custo = {lote_a_lote:.0f}; horas por semana = {horas_lal}")

# %% [markdown]
# ## Sem capacidade (o que a Fase I do MRP faria) e com capacidade

# %%
status_sc, custo_sc, prod_sc, _ = resolver_mrp(None)
horas_sc = [a[1] * prod_sc[1, t] + a[2] * prod_sc[2, t] for t in T]
print(f"Sem capacidade: {status_sc}, custo = {custo_sc:.0f}, horas = {horas_sc}")

status, custo, prod, est = resolver_mrp(capacidade)
print(f"Com capacidade: {status}, custo = {custo:.0f}")
for i in ITENS:
    print(f"  x{i}t = {[prod[i, t] for t in T]}   I{i}t = {[est[i, t] for t in T]}")
horas = [a[1] * prod[1, t] + a[2] * prod[2, t] for t in T]
print(f"  horas usadas = {horas}")
print(f"Economia frente ao lote a lote: {lote_a_lote - custo:.0f} "
      f"({100 * (lote_a_lote - custo) / lote_a_lote:.1f}%)")

# %% [markdown]
# ## Interpretação
#
# - O plano sem capacidade é mais barato no papel, mas viola as 80 h semanais.
# - No plano ótimo com capacidade, a capacidade da semana 2 fica ativa e o
#   **componente** (estoque mais barato) é antecipado.
# - **Limitações:** demanda determinística, um único recurso, sem tempo de
#   preparação; a solução depende desses dados e hipóteses.
