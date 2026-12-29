# Gabarito E02 — Variação da capacidade no MRP

Enunciado: [`nivel-04-aplicacao-computacional/E02-mrp-variacao-capacidade.md`](../nivel-04-aplicacao-computacional/E02-mrp-variacao-capacidade.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E02` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
Capacidade (h/semana) | status | custo ótimo
   60 | Infeasible | -
   70 | Infeasible | -
   80 | Optimal | 5560
   90 | Optimal | 5100
  100 | Optimal | 5020
  120 | Optimal | 4140
```

## Comentários

**Interpretação.** Na semana 1 não há estoque inicial: é preciso produzir ao menos a demanda da semana 1 (40 unidades) do item 1 e as 40 unidades do componente que ele consome, ou seja, 80 h. Com 60 h ou 70 h isso é impossível e o modelo é infactível. Aumentar a capacidade só relaxa a restrição (1.4); a região factível cresce e o custo ótimo não pode aumentar. Com 120 h a capacidade deixa de ser ativa e o custo coincide com o do modelo sem capacidade (4140).

Observação: nos slides do Cap. 1, que usam os dados do livro, o exercício pede 60, 70 e 100 h; esses números só podem ser obtidos com o arquivo local `dados/livro/mrp_secao_1_3.json`.
