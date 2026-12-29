# Exercícios

| Nível | Pasta | Foco |
|---|---|---|
| 1 | `nivel-01-compreensao/` | conceitos e definições (em desenvolvimento) |
| 2 | `nivel-02-modelagem/` | formulação de modelos |
| 3 | `nivel-03-resolucao-algoritmica/` | execução de algoritmos à mão |
| 4 | `nivel-04-aplicacao-computacional/` | resolução e análise com Python |
| — | `gabaritos/` | soluções; os números vêm de `gabaritos/calcular_gabaritos.py` |

## Exercícios disponíveis

Migrados das atividades "Prática" e "Computacional" dos slides dos Caps. 1 a 4 (material autoral, com instâncias de `dados/didaticos/`).

| Exercício | Título | Tópico | Nível | Gabarito |
|---|---|---|---|---|
| [E01](nivel-02-modelagem/E01-mrp-extensoes.md) | Extensões do modelo MRP com capacidade | OTL-T01 | 2 | [gabarito](gabaritos/E01-mrp-extensoes.md) |
| [E02](nivel-04-aplicacao-computacional/E02-mrp-variacao-capacidade.md) | Variação da capacidade no MRP | OTL-T01 | 4 | [gabarito](gabaritos/E02-mrp-variacao-capacidade.md) |
| [E03](nivel-03-resolucao-algoritmica/E03-exemplo-guia-novo-lucro.md) | Exemplo-guia com novo lucro do produto A | OTL-T04 | 3 | [gabarito](gabaritos/E03-exemplo-guia-novo-lucro.md) |
| [E04](nivel-04-aplicacao-computacional/E04-pulp-transporte-corte-duais.md) | Transporte e corte em PuLP: leitura de `pi` e `slack` | OTL-T11 | 4 | [gabarito](gabaritos/E04-pulp-transporte-corte-duais.md) |
| [E05](nivel-03-resolucao-algoritmica/E05-mochila-branch-and-bound.md) | Mochila por *branch-and-bound* | OTL-T15 | 3 | [gabarito](gabaritos/E05-mochila-branch-and-bound.md) |
| [E06](nivel-04-aplicacao-computacional/E06-pcv-cortes-subrota.md) | PCV com cortes de subrota iterativos | OTL-T14 | 4 | [gabarito](gabaritos/E06-pcv-cortes-subrota.md) |
| [E07](nivel-03-resolucao-algoritmica/E07-dijkstra-no-3.md) | Dijkstra a partir do nó 3 | OTL-T16 | 3 | [gabarito](gabaritos/E07-dijkstra-no-3.md) |
| [E08](nivel-03-resolucao-algoritmica/E08-ford-fulkerson-outra-ordem.md) | Ford-Fulkerson com outra ordem de caminhos | OTL-T16 | 3 | [gabarito](gabaritos/E08-ford-fulkerson-outra-ordem.md) |
| [E09](nivel-04-aplicacao-computacional/E09-transporte-min-cost-flow.md) | Transporte como fluxo de custo mínimo (NetworkX) | OTL-T16 | 4 | [gabarito](gabaritos/E09-transporte-min-cost-flow.md) |

## Exercícios do livro-base

Os exercícios das Seções 2.12, 3.13 e 4.4 de Arenales et al. (2011) **não são transcritos**: cada README de tópico em [`aulas/`](../aulas/README.md) indica apenas os números recomendados.

## Como os gabaritos são verificados

```bash
python exercicios/gabaritos/calcular_gabaritos.py        # recalcula todos
pytest tests/reprodutibilidade/test_gabaritos.py         # compara com os arquivos .md
```

Para alterar um exercício, altere `calcular_gabaritos.py` e atualize o bloco correspondente no gabarito. O modelo de exercício (`templates/exercicios/`) está em desenvolvimento.
