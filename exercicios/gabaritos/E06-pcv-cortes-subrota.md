# Gabarito E06 — PCV com cortes de subrota iterativos

Enunciado: [`nivel-04-aplicacao-computacional/E06-pcv-cortes-subrota.md`](../nivel-04-aplicacao-computacional/E06-pcv-cortes-subrota.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E06` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
0 corte(s): custo 28, subrotas [[1, 5, 4], [2, 3]]
1 corte(s): custo 32, subrotas [[1, 2, 3], [4, 5]]
2 corte(s): custo 32, subrotas [[1, 3, 2, 5, 4]]
Rota ótima: 1-3-2-5-4-1
```

## Comentários

O limitante inferior sobe de 28 para 32 com o primeiro corte; o segundo corte não muda o custo mas elimina as subrotas restantes, e a solução passa a ser uma rota. A rota é a mesma dos slides do Cap. 3.
