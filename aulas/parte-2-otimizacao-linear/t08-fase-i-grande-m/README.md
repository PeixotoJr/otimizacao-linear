# OTL-T08 — Solução básica factível inicial: método das duas fases e M-grande

> **Livro-base:** Arenales et al. (2011), Seção 2.8 (pp. 99–103).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Determinação de uma solução básica factível inicial. Problema artificial, método das duas fases (Fase I e Fase II) e método do M-grande. Detecção de infactibilidade.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Formular o problema artificial com variáveis artificiais.
- Executar a Fase I e decidir entre Fase II e infactibilidade.
- Comparar o método das duas fases com o método do M-grande.

## Pré-requisitos

- T07.

## Conceitos e equações principais

- Fase I: minimizar $\sum_i y_i$ s.a. $Ax + y = b$, $x,y\ge 0$ ($b\ge 0$).
- Ótimo da Fase I $>0$ $\Rightarrow$ problema original infactível.
- M-grande: minimizar $c^Tx + M\sum_i y_i$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- $b \ge 0$ (multiplicar por $-1$ as linhas com $b_i<0$).

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 33–34 do PDF compilado (Fase I e considerações práticas).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t08/`](../../../python/topicos/t08/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`fase_i_exemplo`](../../../dados/didaticos/fase_i_exemplo.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Sem exercício específico identificado na Seção 2.12.
- **Autorais:** em desenvolvimento.

## Laboratório

- [Fase I, degeneração e ciclagem](../../../laboratorios/modulos/fase-i-degeneracao/index.html) — Variáveis artificiais, as duas fases e o exemplo de ciclagem com e sem a regra de Bland.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.8.
- Degeneração e ciclagem: o livro discute vértices degenerados na Seção 2.5; ciclagem e regras anticiclagem são conteúdo complementar.
