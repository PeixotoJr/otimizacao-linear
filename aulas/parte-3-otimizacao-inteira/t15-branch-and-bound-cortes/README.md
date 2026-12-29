# OTL-T15 — Branch-and-bound, planos de corte e outros métodos

> **Livro-base:** Arenales et al. (2011), Seções 3.9–3.11 (pp. 239–273).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Métodos de enumeração implícita e de planos de corte: *branch-and-bound*, algoritmo de planos de corte de Gomory, *branch-and-cut*. Pré-processamento. Outros métodos (relaxação lagrangiana, heurísticas e metaheurísticas).

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Resolver um problema inteiro por *branch-and-bound*, aplicando as três regras de poda.
- Derivar um corte de Gomory a partir de uma tabela simplex ótima.
- Explicar o papel do pré-processamento e da força da formulação.
- Diferenciar métodos exatos e heurísticos.

## Pré-requisitos

- T07, T12 e T14.

## Conceitos e equações principais

- Ramificação: $x_j \le \lfloor \bar{x}_j \rfloor$ ou $x_j \ge \lceil \bar{x}_j \rceil$.
- Corte de Gomory: $\sum_{j\in N} f_{ij}x_j \ge f_i$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Relaxações lineares resolvidas de forma exata.

## Slides

Deck do capítulo: [`slides/cap03/cap03_otimizacao_discreta.tex`](../../../slides/cap03/cap03_otimizacao_discreta.tex) — páginas 26–33 do PDF compilado (Branch-and-bound e cortes; pré-processamento).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t15/`](../../../python/topicos/t15/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`bb_2variaveis`](../../../dados/didaticos/bb_2variaveis.json)
- [`gomory_2variaveis`](../../../dados/didaticos/gomory_2variaveis.json)
- [`mochila_5itens`](../../../dados/didaticos/mochila_5itens.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 3.25 a 3.27 (*branch-and-bound*) e 3.28 a 3.30 (envoltória convexa e desigualdades válidas).
- **Autorais:** [E05 — Mochila por *branch-and-bound*](../../../exercicios/nivel-03-resolucao-algoritmica/E05-mochila-branch-and-bound.md)

## Laboratório

- [Branch-and-bound](../../../laboratorios/modulos/branch-and-bound/index.html) — Árvore de enumeração com podas por infactibilidade, limitante e integralidade, e as regiões de cada nó.
- Cortes de Gomory (`laboratorios/modulos/cortes-gomory/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 3.9–3.11.
- Wolsey (1998).
