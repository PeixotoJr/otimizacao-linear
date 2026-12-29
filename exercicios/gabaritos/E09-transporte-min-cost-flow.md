# Gabarito E09 — Transporte como fluxo de custo mínimo (NetworkX)

Enunciado: [`nivel-04-aplicacao-computacional/E09-transporte-min-cost-flow.md`](../nivel-04-aplicacao-computacional/E09-transporte-min-cost-flow.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E09` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
Custo (nx.min_cost_flow): 630
  F1: {'C1': 30, 'C3': 20}, sobra 0
  F2: {'C2': 40, 'C3': 30}, sobra 0
```

## Comentários

O custo coincide com o da formulação linear (630). Para ofertas maiores que a demanda, acrescenta-se um nó de folga com demanda igual ao excesso, ligado a todas as fábricas por arcos de custo zero. Nesta instância o excesso é zero, então o nó de folga não recebe fluxo. Os envios podem diferir dos do PuLP quando há ótimos alternativos; o custo, não.
