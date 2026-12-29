# Exemplo OTL-T03 — Forma padrão

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t03-hipoteses-forma-padrao`](../../../aulas/parte-2-otimizacao-linear/t03-hipoteses-forma-padrao/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t03/exemplo.py
```

## Problema

Escrever qualquer problema linear na forma padrão exigida pela teoria e pelo método simplex.

## Modelo

Forma padrão: $\min c^Tx$ s.a. $Ax=b$, $x\ge0$; transformações: máx → mín, folgas, excessos, variáveis livres ($x = x^+ - x^-$) e linhas com $b_i<0$.

## Hipóteses

Nenhuma além da linearidade.

## Dados

`inversores.json` (autoral) e um problema definido no próprio código. Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Colunas: ['x1', 'x2', 'f1', 'f2', 'f3']
c = [-40.0, -30.0, 0.0, 0.0, 0.0]
A =
 [[1. 1. 1. 0. 0.]
 [2. 1. 0. 1. 0.]
 [0. 1. 0. 0. 1.]]
b = [40.0, 60.0, 30.0]
Colunas: ['x1', 'x2+', 'x2-', 'e1', 'f3']
c = [-2.0, 1.0, -1.0, 0.0, 0.0]
A =
 [[ 1.  1. -1. -1.  0.]
 [-1.  1. -1.  0.  0.]
 [ 1.  0.  0.  0.  1.]]
b = [2.0, 1.0, 3.0] (a 2ª linha foi multiplicada por -1)
Original: x = [3. 4.], z = 2
Forma padrão: f = -2 -> z = 2, x recuperado = [3. 4.]
```

## Interpretação

A forma padrão tem o mesmo ótimo do problema original; a solução original é recuperada pelas relações de substituição.

## Limitações

Variáveis livres duplicam colunas; *solvers* tratam limites diretamente. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
