# Exemplo OTL-T02 — Modelagem: mistura, transporte e corte

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t02-modelagem-aplicacoes`](../../../aulas/parte-2-otimizacao-linear/t02-modelagem-aplicacoes/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t02/exemplo.py
```

## Problema

Três decisões típicas: compor uma ração de custo mínimo, distribuir produtos de fábricas a centros e cortar bobinas-mestre com o menor consumo de aço.

## Modelo

Mistura: $\min \sum_j c_jx_j$ s.a. $\sum_j x_j = 1$, proteína $\ge 20\%$, fibra $\le 5\%$. Transporte: $\min \sum c_{ij}x_{ij}$ s.a. ofertas e demandas. Corte: $\min \sum_j x_j$ s.a. $\sum_j r_{ij}x_j \ge d_i$ ($r_{ij}$: toneladas do item $i$ por tonelada cortada no padrão $j$).

## Hipóteses

Linearidade (aditividade, proporcionalidade, fracionamento); dados determinísticos.

## Dados

`mistura_racao.json`, `transporte_2x3.json`, `corte_bobinas.json` (autorais). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Mistura: Optimal custo = R$ 0.957/kg
  milho: 0.496 kg/kg
  soja: 0.258 kg/kg
  farelo: 0.246 kg/kg
  folgas: {'total': -0.0, 'proteina': -0.0, 'fibra': -0.0}
Transporte: Optimal custo = R$ 630
  fluxos > 0: {('F1', 'C1'): 30.0, ('F1', 'C3'): 20.0, ('F2', 'C2'): 40.0, ('F2', 'C3'): 30.0}
Corte: Optimal total cortado = 214.81 t
  padrões: {'P1': 0.0, 'P2': 200.0, 'P3': 14.81}
  solução intuitiva (P1 para A, P3 para B) = 248.1 t; economia = 33.3 t
```

## Interpretação

Na mistura, proteína e fibra ficam nos limites. No transporte, C3 recebe de ambas as fábricas. No corte, combinar padrões economiza cerca de 33 t frente à solução intuitiva.

## Limitações

A solução do corte é contínua; bobinas inteiras exigem otimização inteira (T14). Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
