# Exemplo OTL-T06 — Algoritmo simplex revisado

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t06-simplex-revisado`](../../../aulas/parte-2-otimizacao-linear/t06-simplex-revisado/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t06/exemplo.py
```

## Problema

Resolver o exemplo-guia com o algoritmo simplex na forma matricial do livro.

## Modelo

Passos 1–6 da Seção 2.6.3 (regra de Dantzig).

## Hipóteses

Partição básica factível inicial (folgas).

## Dados

`inversores.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Iteração 0: base = ['x3', 'x4', 'x5'], x_B = [40.0, 60.0, 30.0], f = 0
  custos relativos = {'x1': -40.0, 'x2': -30.0}
  entra x1, y = [1.0, 2.0, 0.0], passo = 30, sai x4
Iteração 1: base = ['x3', 'x1', 'x5'], x_B = [10.0, 30.0, 30.0], f = -1200
  custos relativos = {'x2': -10.0, 'x4': 20.0}
  entra x2, y = [0.5, 0.5, 1.0], passo = 20, sai x3
Iteração 2: base = ['x2', 'x1', 'x5'], x_B = [20.0, 20.0, 10.0], f = -1400
  custos relativos = {'x3': 20.0, 'x4': 10.0}
Status: otimo | x = [20.0, 20.0, 0.0, 0.0, 10.0] | f = -1400.0
HiGHS: x = [20.0, 20.0], z = 1400
```

## Interpretação

Duas iterações levam de O a A e de A a B; o resultado coincide com o HiGHS.

## Limitações

Implementação didática em ponto flutuante; *solvers* usam fatorações atualizadas. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
