# Exemplo OTL-T05 — Soluções básicas

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t05-solucoes-basicas`](../../../aulas/parte-2-otimizacao-linear/t05-solucoes-basicas/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t05/exemplo.py
```

## Problema

Relacionar as soluções básicas da forma padrão com os vértices da região factível.

## Modelo

Partição $A=[B\;N]$; $\hat{x}_B = B^{-1}b$; quantidades do simplex: $\lambda$, $\hat{c}_N$, $y$ e $\hat{\varepsilon}$.

## Hipóteses

$A$ com posto completo.

## Dados

`inversores.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
base {x1,x2,x3}: x = [15.0, 30.0, -5.0, 0.0, 0.0]  f = -1500  (infactível)
base {x1,x2,x4}: x = [10.0, 30.0, 0.0, 10.0, 0.0]  f = -1300  (factível)
base {x1,x2,x5}: x = [20.0, 20.0, 0.0, 0.0, 10.0]  f = -1400  (factível)
base {x1,x3,x5}: x = [30.0, 0.0, 10.0, 0.0, 30.0]  f = -1200  (factível)
base {x1,x4,x5}: x = [40.0, 0.0, 0.0, -20.0, 30.0]  f = -1600  (infactível)
base {x2,x3,x4}: x = [0.0, 30.0, 10.0, 30.0, 0.0]  f = -900  (factível)
base {x2,x3,x5}: x = [0.0, 60.0, -20.0, 0.0, -30.0]  f = -1800  (infactível)
base {x2,x4,x5}: x = [0.0, 40.0, 0.0, 20.0, -10.0]  f = -1200  (infactível)
base {x3,x4,x5}: x = [0.0, 0.0, 40.0, 60.0, 30.0]  f = 0  (factível)
9 partições não singulares; 5 factíveis (vértices)
x_B = [40.0, 60.0, 30.0]
lambda = [0.0, 0.0, 0.0]
custos relativos = {'x1': -40.0, 'x2': -30.0}
entra: x1 | y = [1.0, 2.0, 0.0]
razões: {'x3': 40.0, 'x4': 30.0}
sai: x4 | passo = 30.0
```

## Interpretação

Das 10 combinações de 3 colunas, 9 são partições não singulares e 5 são factíveis — os 5 vértices.

## Limitações

Enumerar bases cresce combinatoriamente; o simplex visita só algumas. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
