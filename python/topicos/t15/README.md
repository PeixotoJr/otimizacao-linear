# Exemplo OTL-T15 — Branch-and-bound e corte de Gomory

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-3-otimizacao-inteira/t15-branch-and-bound-cortes`](../../../aulas/parte-3-otimizacao-inteira/t15-branch-and-bound-cortes/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t15/exemplo.py
```

## Problema

Resolver um problema inteiro com garantia de otimalidade sem enumerar todas as soluções.

## Modelo

Ramificação $x_j\le\lfloor\bar x_j\rfloor$ / $x_j\ge\lceil\bar x_j\rceil$; corte de Gomory $\sum_j f_{ij}x_j \ge f_i$.

## Hipóteses

Relaxações resolvidas exatamente (HiGHS).

## Dados

`bb_2variaveis.json`, `gomory_2variaveis.json` (autorais). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
P0: x = (3.75, 1.25), z = 23.75 -> ramifica em x1
P1 (pai P0, x1 <= 3): x = (3.0, 2.0), z = 23 -> inteira: nova incumbente
P2 (pai P0, x1 >= 4): x = (4.0, 0.8333), z = 23.33 -> ramifica em x2
P3 (pai P2, x2 <= 0): x = (4.5, 0.0), z = 22.5 -> poda: limitante
P4 (pai P2, x2 >= 1): x = —, z = — -> poda: infactível
Ótimo inteiro: x = [3.0, 2.0], z = 23; nós resolvidos: 5
HiGHS (MILP): 23.0
base       x1     x2     x3     x4      b
c_rel       0      0    1/4    1/4    3/2
x1          1      0    1/6   -1/6      1
x2          0      1    1/4    1/4    3/2
Corte: 1/4*x3 + 1/4*x4 >= 1/2
Nas variáveis originais: 0*x1 + 1*x2 <= 1
Relaxação com o corte: z = 1.0
```

## Interpretação

Cinco nós: P1 dá a incumbente (3,2) com $z=23$, P3 é podado por limitante e P4 por infactibilidade. O corte de Gomory equivale a $x_2\le1$.

## Limitações

Busca em profundidade simples; *solvers* combinam estratégias, cortes e heurísticas. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
