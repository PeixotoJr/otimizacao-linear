# OTL-T10 — Dualidade: relaxação lagrangiana e relações primal-dual

> **Livro-base:** Arenales et al. (2011), Seções 2.10.1–2.10.2 (pp. 109–124).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório em desenvolvimento; notas de aula em desenvolvimento.

## Ementa

Relaxação lagrangiana e o problema dual. Regras de construção do dual. Dualidade fraca e forte, folgas complementares e interpretação econômica das variáveis duais.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Derivar o problema dual a partir da relaxação lagrangiana.
- Construir o dual de qualquer problema linear pelas regras de correspondência.
- Verificar a otimalidade por dualidade forte e folgas complementares.
- Interpretar variáveis duais como valores marginais dos recursos.

## Pré-requisitos

- T05 e T06.

## Conceitos e equações principais

- Dual: maximizar $g(\lambda) = b^T\lambda$ s.a. $A^T\lambda \le c$.
- Dualidade fraca: $g(\lambda) \le f(x)$; forte: $f(x^*) = g(\lambda^*)$.
- Folgas complementares: $x_j^*\,(c_j - a_j^T\lambda^*) = 0$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Primal na forma padrão (ou regras de correspondência para outras formas).

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 37–41 do PDF compilado (Dualidade: construção do dual, relações primais-duais, folgas).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t10/`](../../../python/topicos/t10/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 2.27 a 2.30.
- **Autorais:** em desenvolvimento.

## Laboratório

- Dualidade (`laboratorios/modulos/dualidade/`) — em desenvolvimento.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.10.1–2.10.2.
