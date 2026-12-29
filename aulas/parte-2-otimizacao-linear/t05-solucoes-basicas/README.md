# OTL-T05 — Soluções básicas e fundamentos do método simplex

> **Livro-base:** Arenales et al. (2011), Seções 2.6.1–2.6.2 (pp. 66–83).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Partição básica, solução básica, solução básica factível e degenerada. Correspondência entre soluções básicas factíveis e vértices. Vetor multiplicador simplex, custos relativos, estratégia simplex, direção simplex e tamanho do passo.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Calcular soluções básicas a partir de uma partição $A=[B\;N]$.
- Associar soluções básicas factíveis a vértices da região factível.
- Calcular o vetor multiplicador simplex e os custos relativos.
- Determinar a variável que entra e a que sai da base.

## Pré-requisitos

- T03 e T04.
- Matriz inversa e solução de sistemas lineares.

## Conceitos e equações principais

- $\hat{x}_B = B^{-1}b$, $\hat{x}_N = 0$.
- $\lambda^T = c_B^TB^{-1}$; $\hat{c}_{N_j} = c_{N_j} - \lambda^Ta_{N_j}$.
- $y = B^{-1}a_{N_k}$; $\hat{\varepsilon} = \min\{\hat{x}_{B_i}/y_i : y_i>0\}$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- $A$ ($m\times n$) com posto $m$.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 24–25 do PDF compilado (Método simplex: soluções básicas e vértices).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t05/`](../../../python/topicos/t05/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 2.20 a 2.23.
- **Autorais:** em desenvolvimento.

## Laboratório

- [Soluções básicas e vértices](../../../laboratorios/modulos/solucoes-basicas/index.html) — Enumeração das partições básicas e correspondência base ↔ vértice.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.6.1–2.6.2.
