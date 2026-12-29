# Exemplo OTL-T08 — Método das duas fases

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t08-fase-i-grande-m`](../../../aulas/parte-2-otimizacao-linear/t08-fase-i-grande-m/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t08/exemplo.py
```

## Problema

Obter uma solução básica factível inicial quando não há base óbvia (restrições $\ge$).

## Modelo

Fase I: $\min \sum_i a_i$ s.a. $Ax + a = b$; Fase II a partir da base obtida.

## Hipóteses

$b\ge0$ (linhas negativas são multiplicadas por $-1$).

## Dados

`fase_i_exemplo.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Forma padrão: colunas ['x1', 'x2', 'e1', 'e2']
Tabelas da Fase I: 3; total de tabelas: 4
Status: otimo
x* = (8/5, 6/5) = [1.6, 1.2], f* = 14/5
x1 + x2 <= 2 e x1 + x2 >= 5: infactivel
HiGHS: x = [1.5999999999999999, 1.2], f = 2.8
```

## Interpretação

A Fase I termina com valor zero e a Fase II chega a $x^*=(8/5, 6/5)$, $f^*=14/5$; um par de restrições contraditórias é detectado como infactível.

## Limitações

Usa a regra de Bland para evitar ciclagem; o método do M-grande é a alternativa discutida no livro. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
