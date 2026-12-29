# Exemplo OTL-T01 — Modelagem de planejamento da produção (MRP com capacidade)

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-1-fundamentos/t01-introducao-modelagem`](../../../aulas/parte-1-fundamentos/t01-introducao-modelagem/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t01/exemplo.py
```

## Problema

Uma fábrica monta um item final a partir de um componente. Quanto produzir de cada item em cada semana para minimizar os custos de preparação (*setup*), produção e estoque, respeitando a capacidade semanal?

## Modelo

$\min \sum_i\sum_t (S_i y_{it} + c_i x_{it} + h_i I_{it})$ s.a. balanço do item final $I_{1t} = I_{1,t-1} + x_{1t} - d_{1t}$, balanço do componente $I_{2t} = I_{2,t-1} + x_{2t} - x_{1t}$, capacidade $\sum_i a_i x_{it} \le C$, ligação $x_{it} \le M y_{it}$, $x, I \ge 0$, $y \in \{0,1\}$.

## Hipóteses

Demanda conhecida e atendida sem atraso; tempos determinísticos; um único recurso; sem tempo de preparação.

## Dados

`dados/didaticos/mrp_didatico.json` (autoral). Se o aluno criar `dados/livro/mrp_secao_1_3.json` com os dados da Seção 1.3 do livro, o exemplo os usa e reproduz os slides do Cap. 1 (custo ótimo 5700, lote a lote 7200, sem capacidade 4825). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Dados: instância autoral mrp_didatico (dados do livro não encontrados).
Lote a lote: custo = 6240; horas por semana = [80, 40, 70, 50]
Sem capacidade: Optimal, custo = 4140, horas = [120.0, 0.0, 120.0, 0.0]
Com capacidade: Optimal, custo = 5100
  x1t = [40.0, 20.0, 60.0, 0.0]   I1t = [0.0, 0.0, 25.0, 0.0]
  x2t = [50.0, 70.0, 0.0, 0.0]   I2t = [10.0, 60.0, 0.0, 0.0]
  horas usadas = [90.0, 90.0, 60.0, 0.0]
Economia frente ao lote a lote: 1140 (18.3%)
```

## Interpretação

Ignorar a capacidade (lógica da Fase I do MRP) produz um plano barato e infactível. Com capacidade, o ótimo antecipa o **componente**, cujo estoque é mais barato, e a capacidade fica ativa nas semanas 1 e 2.

## Limitações

Solução válida apenas para os dados e hipóteses adotados; demandas incertas exigiriam estoques de segurança ou modelos estocásticos. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
