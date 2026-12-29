# OTL-T14 — Otimização linear inteira: modelagem e formulações

> **Livro-base:** Arenales et al. (2011), Seções 3.1–3.8 (pp. 163–238).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório em desenvolvimento; notas de aula em desenvolvimento.

## Ementa

Relaxação linear. Modelagem com variáveis binárias (implicações, restrições ativadas, disjunções, funções lineares por partes, relações lógicas, valores discretos). Problemas clássicos: mochila, corte, designação, cobertura, partição e empacotamento, caixeiro-viajante, carteiro chinês. Logística, produção, complexidade computacional e formulações alternativas.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Identificar quando a hipótese de fracionamento não vale.
- Modelar implicações lógicas, disjunções e custos fixos com variáveis binárias.
- Formular problemas clássicos de otimização discreta.
- Comparar formulações pela qualidade da relaxação linear.

## Pré-requisitos

- T02 a T04.

## Conceitos e equações principais

- Ligação contínua–binária: $x \le M\,y$.
- Restrição ativada: $g(x) \le b + M(1-y)$.
- Relaxação linear fornece limitante para o problema inteiro.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Linearidade, exceto pela integralidade de algumas variáveis.

## Slides

Deck do capítulo: [`slides/cap03/cap03_otimizacao_discreta.tex`](../../../slides/cap03/cap03_otimizacao_discreta.tex) — páginas 7–25 e 34 do PDF compilado (Relaxação, modelagem com binárias, problemas clássicos, logística, produção, formulações; mochila em PuLP).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t14/`](../../../python/topicos/t14/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`bb_2variaveis`](../../../dados/didaticos/bb_2variaveis.json)
- [`cobertura_ambulancias`](../../../dados/didaticos/cobertura_ambulancias.json)
- [`localizacao_3x5`](../../../dados/didaticos/localizacao_3x5.json)
- [`mochila_5itens`](../../../dados/didaticos/mochila_5itens.json)
- [`mrp_didatico`](../../../dados/didaticos/mrp_didatico.json)
- [`pcv_5cidades`](../../../dados/didaticos/pcv_5cidades.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 3.1 a 3.24 (modelagem) e 3.31 (formulações de localização).
- **Autorais:** [E06 — PCV com cortes de subrota iterativos](../../../exercicios/nivel-04-aplicacao-computacional/E06-pcv-cortes-subrota.md)

## Laboratório

- Relaxação e arredondamento (`laboratorios/modulos/relaxacao-arredondamento/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 3.1–3.8.
- Wolsey (1998).
