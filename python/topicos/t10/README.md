# Exemplo OTL-T10 — Dualidade

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t10-dualidade`](../../../aulas/parte-2-otimizacao-linear/t10-dualidade/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t10/exemplo.py
```

## Problema

Construir e resolver o dual do exemplo-guia e verificar as relações primais-duais.

## Modelo

Primal $\max c^Tx$, $Ax\le b$, $x\ge0$ ↔ dual $\min b^Ty$, $A^Ty\ge c$, $y\ge0$.

## Hipóteses

—

## Dados

`inversores.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Dual: min [40.0, 60.0, 30.0] . y
  dual_x1: [1.0, 2.0, 0.0] . y >= 40
  dual_x2: [1.0, 1.0, 1.0] . y >= 30
  sinais das variáveis duais: {'y_montagem': '>=0', 'y_teste': '>=0', 'y_placa': '>=0'}
Primal: x* = [20.0, 20.0], z* = 1400
Dual:   y* = [20.0, 10.0, 0.0], w* = 1400
Duais do primal (derivada de z* em relação a b): [20.0, 10.0, 0.0]
y_i * folga_i = [0.0, 0.0, 0.0]
x_j * folga_dual_j = [0.0, 0.0]
Satisfeitas: True
```

## Interpretação

$z^* = w^* = 1400$; $y^*=(20, 10, 0)$ são os valores marginais de montagem, teste e placas; folgas complementares satisfeitas.

## Limitações

Os sinais dos duais dependem da forma do problema (ver `docs/convencoes-de-sinal.md`). Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
