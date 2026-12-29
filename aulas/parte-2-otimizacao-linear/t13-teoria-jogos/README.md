# OTL-T13 — Otimização linear em teoria de jogos

> **Livro-base:** Arenales et al. (2011), Seção 2.11 (pp. 146–150).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório em desenvolvimento; notas de aula em desenvolvimento.

## Ementa

Jogos de soma zero entre dois jogadores, estratégias mistas e valor do jogo. Formulação como problema de otimização linear e relação com a dualidade.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Formular o problema de cada jogador como um problema de otimização linear.
- Calcular estratégias mistas ótimas e o valor do jogo.
- Relacionar os problemas dos dois jogadores pela dualidade.

## Pré-requisitos

- T10.

## Conceitos e equações principais

- Jogador linha: maximizar $v$ s.a. $\sum_i a_{ij}p_i \ge v\;\forall j$, $\sum_i p_i = 1$, $p\ge 0$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Jogo de soma zero, matriz de ganhos conhecida.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 46 do PDF compilado (Jogos).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t13/`](../../../python/topicos/t13/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`jogo_2x3`](../../../dados/didaticos/jogo_2x3.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Sem exercício específico identificado na Seção 2.12.
- **Autorais:** em desenvolvimento.

## Laboratório

- Jogos de soma zero (`laboratorios/modulos/jogos-soma-zero/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.11.
