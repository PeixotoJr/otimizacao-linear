# Exemplo OTL-T13 — Teoria de jogos

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t13-teoria-jogos`](../../../aulas/parte-2-otimizacao-linear/t13-teoria-jogos/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t13/exemplo.py
```

## Problema

Qual estratégia mista garante o maior ganho esperado em um jogo de soma zero 2×3?

## Modelo

$\max v$ s.a. $\sum_i a_{ij}p_i \ge v\;\forall j$, $\sum_i p_i=1$, $p\ge0$.

## Hipóteses

Matriz de ganhos conhecida; jogadores racionais.

## Dados

`jogo_2x3.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Status: Optimal
Estratégia da linha: {'L1': 0.6, 'L2': 0.4}
Valor do jogo: 1.0
Estratégia da coluna: {'C1': 0.5, 'C2': 0.5, 'C3': 0.0}
Ganho esperado de cada linha contra q: [1.0, 1.0]
```

## Interpretação

A linha joga (0,6; 0,4) e garante valor 1; a coluna, pelas variáveis duais, joga (0,5; 0,5; 0) e nunca usa C3.

## Limitações

Apenas jogos de soma zero com dois jogadores. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
