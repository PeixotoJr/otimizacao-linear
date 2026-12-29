# OTL-T03 — Hipóteses de linearidade, conceitos básicos e forma padrão

> **Livro-base:** Arenales et al. (2011), Seções 2.3–2.4 (pp. 49–54).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório em desenvolvimento; notas de aula em desenvolvimento.

## Ementa

Hipóteses de aditividade, proporcionalidade e fracionamento. Problema de otimização linear, solução factível e solução ótima. Transformação de problemas para a forma padrão.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Explicar as hipóteses de aditividade, proporcionalidade e fracionamento e identificar quando falham.
- Definir solução factível, região factível e solução ótima.
- Converter qualquer problema linear para a forma padrão (máx → mín, folgas, excessos, variáveis livres).

## Pré-requisitos

- T02.
- Sistemas lineares $Ax=b$.

## Conceitos e equações principais

- Forma padrão: minimizar $f(x)=c^Tx$ s.a. $Ax=b$, $x\ge 0$.
- Folga: $a_i^Tx \le b_i \Rightarrow a_i^Tx + x_k = b_i$, $x_k\ge 0$.
- Excesso: $a_i^Tx \ge b_i \Rightarrow a_i^Tx - x_k = b_i$, $x_k\ge 0$.
- Variável livre: $x_j = x_j^{+} - x_j^{-}$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Aditividade.
- Proporcionalidade.
- Fracionamento (divisibilidade).

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 17–19 do PDF compilado (Hipóteses de linearidade; Conceitos básicos).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t03/`](../../../python/topicos/t03/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Sem exercício específico identificado na Seção 2.12; a forma padrão é exigida nos Exercícios 2.18 a 2.26.
- **Autorais:** em desenvolvimento.

## Laboratório

- Forma padrão (`laboratorios/modulos/forma-padrao/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.3–2.4.
