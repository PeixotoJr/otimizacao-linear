# OTL-T16 — Otimização em redes e simplex para redes

> **Livro-base:** Arenales et al. (2011), Seções 4.1–4.3 (pp. 289–368).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Noções de redes e grafos. Caminho mínimo (Dijkstra, Ford, Floyd), caminho máximo e caminho crítico, árvore geradora mínima, problemas de fluxo (custo mínimo, fluxo máximo). Método simplex para redes.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Formular problemas de caminho e de fluxo com conservação de fluxo.
- Calcular caminhos mínimos (Dijkstra e Ford) e o caminho crítico de um projeto.
- Construir a árvore geradora mínima.
- Resolver fluxo máximo e interpretar o corte mínimo.
- Executar uma iteração do simplex para redes com potenciais nodais.

## Pré-requisitos

- T02 (transporte), T05 a T07 e T10.

## Conceitos e equações principais

- Conservação: $\sum_j x_{ij} - \sum_k x_{ki} = b_i$.
- Fluxo máximo = capacidade do corte mínimo.
- Base do problema de fluxo = árvore geradora.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Rede conexa; para Dijkstra, comprimentos não negativos.

## Slides

Deck do capítulo: [`slides/cap04/cap04_otimizacao_redes.tex`](../../../slides/cap04/cap04_otimizacao_redes.tex) — páginas 7–22 do PDF compilado (seções Redes e grafos a Implementação).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t16/`](../../../python/topicos/t16/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`projeto_cpm`](../../../dados/didaticos/projeto_cpm.json)
- [`rede_dijkstra_6nos`](../../../dados/didaticos/rede_dijkstra_6nos.json)
- [`rede_fluxo_maximo`](../../../dados/didaticos/rede_fluxo_maximo.json)
- [`rede_ford_4nos`](../../../dados/didaticos/rede_ford_4nos.json)
- [`rede_kruskal_6nos`](../../../dados/didaticos/rede_kruskal_6nos.json)
- [`rede_simplex_4nos`](../../../dados/didaticos/rede_simplex_4nos.json)
- [`transporte_2x3`](../../../dados/didaticos/transporte_2x3.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 4.1 a 4.4 (caminhos), 4.5 e 4.6 (modelagem de redes), 4.7 a 4.13 (fluxos e aplicações).
- **Autorais:** [E07 — Dijkstra a partir do nó 3](../../../exercicios/nivel-03-resolucao-algoritmica/E07-dijkstra-no-3.md); [E08 — Ford-Fulkerson com outra ordem de caminhos](../../../exercicios/nivel-03-resolucao-algoritmica/E08-ford-fulkerson-outra-ordem.md); [E09 — Transporte como fluxo de custo mínimo (NetworkX)](../../../exercicios/nivel-04-aplicacao-computacional/E09-transporte-min-cost-flow.md)

## Laboratório

- [Caminho mínimo: Dijkstra × Ford](../../../laboratorios/modulos/caminho-minimo/index.html) — Rótulos permanentes (Dijkstra) e correção de rótulos com arcos negativos (Ford).
- [Fluxo máximo](../../../laboratorios/modulos/fluxo-maximo/index.html) — Ford-Fulkerson com rede residual, caminhos aumentantes e corte mínimo.
- Simplex para redes (`laboratorios/modulos/simplex-redes/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 4.1–4.3.
- Ahuja, Magnanti e Orlin (1993).
