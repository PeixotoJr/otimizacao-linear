# OTL-T11 — Análise de sensibilidade e preços-sombra

> **Livro-base:** Arenales et al. (2011), Seção 2.10.3 (pp. 124–129).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Análise de sensibilidade (pós-otimização): variação nos termos independentes e nos coeficientes de custo, faixa de validade da base ótima e preços-sombra.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Calcular a faixa de variação de $b_i$ que mantém a base ótima.
- Calcular a faixa de variação de $c_j$ que mantém a solução ótima.
- Interpretar preços-sombra e seus limites de validade.
- Ler preços-sombra e folgas nas saídas do PuLP e do SciPy (ver `docs/convencoes-de-sinal.md`).

## Pré-requisitos

- T10.

## Conceitos e equações principais

- Base continua ótima enquanto $B^{-1}(b+\Delta) \ge 0$.
- Variação do valor ótimo: $\Delta f = \lambda^T \Delta b$ (dentro da faixa).

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Variação de um parâmetro por vez.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 42–43 e 47–48 do PDF compilado (Sensibilidade; Implementação (PuLP)).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t11/`](../../../python/topicos/t11/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`corte_bobinas`](../../../dados/didaticos/corte_bobinas.json)
- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercício 2.31.
- **Autorais:** [E04 — Transporte e corte em PuLP: leitura de `pi` e `slack`](../../../exercicios/nivel-04-aplicacao-computacional/E04-pulp-transporte-corte-duais.md)

## Laboratório

- [Análise de sensibilidade](../../../laboratorios/modulos/sensibilidade/index.html) — Controles deslizantes para b e c, faixa de validade da base ótima e preços-sombra.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.10.3.
