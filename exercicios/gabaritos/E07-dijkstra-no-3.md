# Gabarito E07 — Dijkstra a partir do nó 3

Enunciado: [`nivel-03-resolucao-algoritmica/E07-dijkstra-no-3.md`](../nivel-03-resolucao-algoritmica/E07-dijkstra-no-3.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E07` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
Ordem de rotulação permanente: [3, 2, 4, 5, 6]
  nó 1: d = inf, caminho inalcançável
  nó 2: d = 1, caminho [3, 2]
  nó 3: d = 0, caminho [3]
  nó 4: d = 6, caminho [3, 2, 4]
  nó 5: d = 8, caminho [3, 2, 4, 5]
  nó 6: d = 11, caminho [3, 2, 4, 5, 6]
```

## Comentários

O nó 1 é inalcançável a partir do nó 3: a rede é orientada e nenhum arco chega ao nó 1. Os demais caminhos são subcaminhos do caminho mínimo de 1 a 6 visto em aula (princípio da otimalidade).
