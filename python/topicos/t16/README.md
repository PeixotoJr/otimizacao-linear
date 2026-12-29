# Exemplo OTL-T16 — Otimização em redes

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-4-redes/t16-otimizacao-redes`](../../../aulas/parte-4-redes/t16-otimizacao-redes/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t16/exemplo.py
```

## Problema

Caminhos, prazos de projeto, árvores de conexão e fluxos em redes de engenharia.

## Modelo

Dijkstra, Ford, CPM, Kruskal, Ford-Fulkerson e simplex para redes ($\bar c_{ij} = c_{ij} - u_i + u_j$).

## Hipóteses

Dijkstra exige comprimentos não negativos; simplex para redes sem capacidades.

## Dados

`rede_dijkstra_6nos.json`, `rede_ford_4nos.json`, `projeto_cpm.json`, `rede_kruskal_6nos.json`, `rede_fluxo_maximo.json`, `rede_simplex_4nos.json` (autorais). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
It. 1: permanente 1 (d = 0); temporários {2: (4, 1), 3: (2, 1), 4: (inf, None), 5: (inf, None), 6: (inf, None)}
It. 2: permanente 3 (d = 2); temporários {2: (3, 3), 4: (10, 3), 5: (12, 3), 6: (inf, None)}
It. 3: permanente 2 (d = 3); temporários {4: (8, 2), 5: (12, 3), 6: (inf, None)}
It. 4: permanente 4 (d = 8); temporários {5: (10, 4), 6: (14, 4)}
It. 5: permanente 5 (d = 10); temporários {6: (13, 5)}
It. 6: permanente 6 (d = 13); temporários {}
Caminho 1->6: [1, 3, 2, 4, 5, 6] comprimento 13
13 [1, 3, 2, 4, 5, 6]
15
15
Ford: {1: 0, 2: 2, 3: 5, 4: 5}
Dijkstra: Dijkstra exige comprimentos não negativos; use ford()
A {'ES': 0, 'EF': 3, 'LS': 0, 'LF': 3, 'folga': 0}
B {'ES': 0, 'EF': 4, 'LS': 1, 'LF': 5, 'folga': 1}
C {'ES': 3, 'EF': 5, 'LS': 3, 'LF': 5, 'folga': 0}
D {'ES': 3, 'EF': 8, 'LS': 4, 'LF': 9, 'folga': 1}
E {'ES': 5, 'EF': 9, 'LS': 5, 'LF': 9, 'folga': 0}
F {'ES': 9, 'EF': 12, 'LS': 9, 'LF': 12, 'folga': 0}
Duração: 12 | crítico: A-C-E-F
(2, 4, 2) aceita
(1, 3, 3) aceita
(2, 3, 4) aceita
(4, 5, 4) aceita
(3, 4, 5) rejeitada (ciclo)
(5, 6, 5) aceita
Custo total: 18.0
Aumentos: [(['s', 'a', 'c', 't'], 6), (['s', 'b', 'd', 't'], 6), (['s', 'a', 'd', 'c', 't'], 3)]
Fluxo máximo: 15 | corte S = ['a', 'b', 'd', 's']
It. 0: árvore [(1, 3), (2, 3), (3, 4)], custo 24, u = {1: 0.0, 3: -4.0, 2: -3.0, 4: -6.0}, custos relativos = {(1, 2): -1.0, (2, 4): 2.0}, entra (1, 2), theta = 4.0, sai (1, 3)
It. 1: árvore [(2, 3), (3, 4), (1, 2)], custo 20, u = {1: 0.0, 2: -2.0, 3: -3.0, 4: -5.0}, custos relativos = {(1, 3): 1.0, (2, 4): 2.0}, entra None, theta = None, sai None
Custo ótimo: 20.0
NetworkX min_cost_flow: 20
```

## Interpretação

Caminho mínimo 1-3-2-4-5-6 (13); projeto de 12 semanas com caminho crítico A-C-E-F; árvore de custo 18; fluxo máximo 15 = corte mínimo; custo mínimo 20 em duas iterações do simplex para redes.

## Limitações

Implementações didáticas; o NetworkX valida os resultados. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
