# OTL-T02 — Modelagem: aplicações da otimização linear

> **Livro-base:** Arenales et al. (2011), Seções 2.1–2.2 (pp. 15–49).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório em desenvolvimento; notas de aula em desenvolvimento.

## Ementa

Modelagem de problemas de mistura; transporte, transbordo e designação; planejamento da produção; programação de projetos; gestão financeira (fluxo de caixa); meio ambiente; corte e empacotamento; ajuste de curvas; controle ótimo de sistemas lineares; problemas lineares por partes.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Identificar variáveis de decisão, parâmetros, objetivo e restrições em problemas de engenharia e gestão.
- Formular modelos lineares de mistura, transporte, produção multiperíodo e corte.
- Linearizar valores absolutos e funções lineares por partes convexas.
- Interpretar a solução de um modelo resolvido em *solver*.

## Pré-requisitos

- T01.
- Álgebra linear básica (vetores, matrizes).

## Conceitos e equações principais

- Mistura: $\min \sum_j c_j x_j$ s.a. $\sum_j x_j = 1$, $b_i^{\min} \le \sum_j a_{ij}x_j \le b_i^{\max}$.
- Transporte: $\min \sum_{i,j} c_{ij}x_{ij}$ s.a. $\sum_j x_{ij} = a_i$, $\sum_i x_{ij} = b_j$, $x\ge 0$.
- Corte: $\min \sum_j x_j$ s.a. $\sum_j a_{ij}x_j \ge d_i$ (padrões de corte $j$).
- Valor absoluto: $e = e^{+} - e^{-}$, $|e| = e^{+} + e^{-}$ no ótimo.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Hipóteses de linearidade (ver T03).
- Dados determinísticos.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 7–16 do PDF compilado (Aplicações e modelagem).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t02/`](../../../python/topicos/t02/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`corte_bobinas`](../../../dados/didaticos/corte_bobinas.json)
- [`mistura_racao`](../../../dados/didaticos/mistura_racao.json)
- [`transporte_2x3`](../../../dados/didaticos/transporte_2x3.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 2.1 a 2.17 (modelagem).
- **Autorais:** em desenvolvimento.

## Laboratório

- Construtor de modelos (`laboratorios/modulos/construtor-modelos/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.1–2.2.
- Taha (2008), cap. 2.
