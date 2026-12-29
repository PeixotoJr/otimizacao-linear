# Exemplo OTL-T12 — Dual simplex e reotimização

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t12-dual-simplex-reotimizacao`](../../../aulas/parte-2-otimizacao-linear/t12-dual-simplex-reotimizacao/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t12/exemplo.py
```

## Problema

Um limite de fornecimento ($x_1\le15$) torna a solução atual infactível. Como reotimizar sem recomeçar?

## Modelo

Nova linha na tabela ótima com folga básica negativa; iterações do dual simplex.

## Hipóteses

Tabela ótima dual factível.

## Dados

`inversores.json` (restrição adicional). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
base       x1     x2     x3     x4     x5     x6      b
c_rel       0      0     20     10      0      0   1400
x2          0      1      2     -1      0      0     20
x1          1      0     -1      1      0      0     20
x5          0      0     -2      1      1      0     10
x6          0      0      1     -1      0      1     -5
A folga x6 é negativa: a solução atual viola a nova restrição.
sai x6, entra x4
base       x1     x2     x3     x4     x5     x6      b
c_rel       0      0     30      0      0     10   1350
x2          0      1      1      0      0     -1     25
x1          1      0      0      0      0      1     15
x5          0      0     -1      0      1      1      5
x4          0      0     -1      1      0     -1      5
Novo ótimo: x1 = 15, x2 = 25, z = 1350; a restrição custa 50 R$/dia
HiGHS: x = [15.0, 25.0], z = 1350
```

## Interpretação

Uma única iteração leva a $x^*=(15, 25)$ e $z^*=1350$: a restrição custa R\$ 50/dia.

## Limitações

Para várias restrições novas, repete-se o procedimento (base do *branch-and-bound*). Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
