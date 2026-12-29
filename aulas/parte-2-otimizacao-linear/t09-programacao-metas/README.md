# OTL-T09 — Programação de metas

> **Livro-base:** Arenales et al. (2011), Seção 2.9 (pp. 103–109).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório em desenvolvimento; notas de aula em desenvolvimento.

## Ementa

Problemas com múltiplos objetivos. Metas, variáveis de desvio e ponderação dos desvios indesejados.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Transformar objetivos conflitantes em metas com variáveis de desvio.
- Formular e resolver um modelo de programação de metas ponderado.
- Analisar como os pesos alteram a solução.

## Pré-requisitos

- T02 e T04.

## Conceitos e equações principais

- Meta: $g_k(x) + d_k^{-} - d_k^{+} = \text{meta}_k$, $d_k^{-}, d_k^{+} \ge 0$.
- Objetivo: minimizar a soma ponderada dos desvios indesejados.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Pesos refletem preferências do decisor.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 35–36 do PDF compilado (Programação de metas).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t09/`](../../../python/topicos/t09/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores_metas`](../../../dados/didaticos/inversores_metas.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Sem exercício específico identificado na Seção 2.12.
- **Autorais:** em desenvolvimento.

## Laboratório

- Programação de metas (`laboratorios/modulos/programacao-metas/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.9.
