# Gabarito E03 — Exemplo-guia com novo lucro do produto A

Enunciado: [`nivel-03-resolucao-algoritmica/E03-exemplo-guia-novo-lucro.md`](../nivel-03-resolucao-algoritmica/E03-exemplo-guia-novo-lucro.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E03` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
lucro de A = 40: x* = (20, 20), z* = 1400
lucro de A = 70: x* = (30, 0), z* = 2100
(20, 20) permanece ótimo para 30 <= c1 <= 60; acima de 60 o ótimo passa a (30, 0)
```

## Comentários

**Raciocínio.** As curvas de nível $c_1x_1 + 30x_2 = z$ giram com $c_1$. O vértice (20, 20) é ótimo enquanto a inclinação da objetivo fica entre as das restrições ativas (montagem, razão 1, e teste, razão 2): $1 \le c_1/30 \le 2$. Com $c_1 = 70$ a razão é 7/3 > 2 e o ótimo passa ao vértice (30, 0), onde só a restrição de teste é ativa.

O intervalo coincide com a análise de sensibilidade do T11 (faixa de $c_1$).
