# OTL-T06 — Algoritmo simplex (revisado) e implementação

> **Livro-base:** Arenales et al. (2011), Seções 2.6.3–2.6.5 (pp. 84–93).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

O algoritmo simplex (Fase II). Exemplos numéricos e interpretações geométricas. Considerações sobre implementações: solução de sistemas com a matriz básica e atualização da base.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Executar iterações do método simplex na forma matricial.
- Interpretar geometricamente cada iteração como movimento entre vértices adjacentes.
- Identificar o critério de parada por otimalidade e por problema ilimitado.
- Explicar por que *solvers* não calculam $B^{-1}$ explicitamente.

## Pré-requisitos

- T05.

## Conceitos e equações principais

- Teste de otimalidade: $\hat{c}_{N_j} \ge 0$ para todo $j$.
- Ilimitado: $y \le 0$ para a variável que entra.
- Sistemas: $Bx_B=b$, $B^T\lambda=c_B$, $By=a_{N_k}$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Partição básica factível inicial disponível.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 26–29 do PDF compilado (Método simplex: custos relativos, direção simplex, algoritmo).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t06/`](../../../python/topicos/t06/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 2.24 a 2.26.
- **Autorais:** em desenvolvimento.

## Laboratório

- [Simplex revisado](../../../laboratorios/modulos/simplex-revisado/index.html) — x̂_B, λ, custos relativos, direção simplex e passo em cada iteração, com o caminho sobre a região.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.6.3–2.6.5.
- Regras anticiclagem (ex.: regra de Bland) — conteúdo complementar, não tratado nesta seção do livro.
