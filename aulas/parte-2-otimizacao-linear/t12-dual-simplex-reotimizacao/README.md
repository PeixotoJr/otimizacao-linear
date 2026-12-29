# OTL-T12 — Método dual simplex e reotimização

> **Livro-base:** Arenales et al. (2011), Seções 2.10.4–2.10.6 (pp. 129–146).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

O método dual simplex e seu algoritmo. Reotimização após a inclusão de novas restrições.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Explicar a diferença entre os métodos simplex e dual simplex.
- Executar iterações do dual simplex em tabela.
- Reotimizar uma solução após a inclusão de uma nova restrição.

## Pré-requisitos

- T07 e T10.

## Conceitos e equações principais

- Sai uma variável básica com $\hat{x}_{B_\ell} < 0$; entra a que atinge $\min\{\hat{c}_{N_j}/|\alpha_{\ell j}| : \alpha_{\ell j} < 0\}$.
- Mantém a factibilidade dual ($\hat{c} \ge 0$) e busca a factibilidade primal.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Base dual factível disponível.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 44–45 do PDF compilado (Dual simplex e reotimização).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t12/`](../../../python/topicos/t12/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 2.32 e 2.33.
- **Autorais:** em desenvolvimento.

## Laboratório

- [Dual simplex e reotimização](../../../laboratorios/modulos/dual-simplex/index.html) — Nova restrição na tabela ótima e reotimização pelo dual simplex.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.10.4–2.10.6.
