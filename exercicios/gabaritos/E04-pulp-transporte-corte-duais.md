# Gabarito E04 — Transporte e corte em PuLP: leitura de `pi` e `slack`

Enunciado: [`nivel-04-aplicacao-computacional/E04-pulp-transporte-corte-duais.md`](../nivel-04-aplicacao-computacional/E04-pulp-transporte-corte-duais.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E04` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
Transporte: custo 630
  oferta_F1: pi = 0, slack = 0
  oferta_F2: pi = -2, slack = 0
  demanda_C1: pi = 4, slack = 0
  demanda_C2: pi = 5, slack = 0
  demanda_C3: pi = 9, slack = 0
Corte: total 214.81 t; P1 = 0.00, P2 = 200.00, P3 = 14.81
  demanda_A: pi = 0.7407, slack = 0
  demanda_B: pi = 1.2346, slack = 0
```

## Comentários

**Interpretação.** Em PuLP (minimização), `pi` é a derivada do custo ótimo em relação ao lado direito. Uma unidade a mais de oferta em F2 reduz o custo em 2 (F2 é mais barata e está esgotada); F1 tem `pi = 0` porque mudar sua oferta não altera o custo nesta base. Uma unidade a mais de demanda em C3 custa 9. Todas as folgas são zero: ofertas e demandas estão exatamente atendidas (oferta total = demanda total = 120).

No corte, `pi` é o acréscimo de toneladas cortadas por tonelada adicional demandada de cada sub-bobina. Ver [convenções de sinal](../../docs/convencoes-de-sinal.md).
