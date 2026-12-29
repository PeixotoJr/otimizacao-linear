# Exemplo OTL-T07 — Método simplex em tabelas

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t07-simplex-tabelas`](../../../aulas/parte-2-otimizacao-linear/t07-simplex-tabelas/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t07/exemplo.py
```

## Problema

Reproduzir as tabelas simplex dos slides com aritmética exata.

## Modelo

Tabela $[B^{-1}A \mid B^{-1}b]$ com linha de custos relativos e $-f$.

## Hipóteses

Base inicial de folgas.

## Dados

`inversores.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Iteração 0
base       x1     x2     x3     x4     x5      b
c_rel     -40    -30      0      0      0      0
x3          1      1      1      0      0     40
x4          2      1      0      1      0     60
x5          0      1      0      0      1     30
-> entra x1, sai x4

Iteração 1
base       x1     x2     x3     x4     x5      b
c_rel       0    -10      0     20      0   1200
x3          0    1/2      1   -1/2      0     10
x1          1    1/2      0    1/2      0     30
x5          0      1      0      0      1     30
-> entra x2, sai x3

Iteração 2
base       x1     x2     x3     x4     x5      b
c_rel       0      0     20     10      0   1400
x2          0      1      2     -1      0     20
x1          1      0     -1      1      0     20
x5          0      0     -2      1      1     10

Ótimo: x = ['20', '20', '0', '0', '10'], f = -1400, z = 1400
```

## Interpretação

Os custos relativos das folgas na tabela ótima (20 e 10) são os preços-sombra.

## Limitações

Frações exatas são lentas para problemas grandes; servem ao aprendizado. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
