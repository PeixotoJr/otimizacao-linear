# OTL-T01 — Introdução à PO e ao processo de modelagem

> **Livro-base:** Arenales et al. (2011), Seções 1.1–1.4 (pp. 1–13).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; sem laboratório previsto; notas de aula em desenvolvimento.

## Ementa

Origens e definição de Pesquisa Operacional. Modelos matemáticos e o ciclo formulação–dedução–interpretação–avaliação. Fases de um estudo de PO. Exemplo de modelagem de planejamento da produção (MRP) com estoques e capacidade.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Identificar as origens e o escopo da Pesquisa Operacional.
- Descrever o ciclo de modelagem e as fases de um estudo de PO.
- Diferenciar decisões, restrições e objetivos em um problema real.
- Formular um modelo de planejamento da produção com estoques e capacidade.
- Comparar solução factível e solução ótima, método exato e método heurístico.

## Pré-requisitos

- Funções de várias variáveis, somatórios e índices.
- Sistemas de equações e inequações lineares.

## Conceitos e equações principais

- Ciclo: problema real → modelo → conclusões do modelo → decisões.
- Balanço de estoque: $I_{it} = I_{i,t-1} + x_{it} - d_{it}$.
- Capacidade: $\sum_i a_i x_{it} \le C_t$.
- Custo fixo de preparação: $K_{it}(x_{it}) = S_i + c_i x_{it}$ se $x_{it}>0$; $0$ se $x_{it}=0$.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Demanda conhecida e atendida sem atraso.
- Tempos de produção determinísticos; um único recurso limitado.

## Slides

Deck do capítulo: [`slides/cap01/cap01_introducao_po.tex`](../../../slides/cap01/cap01_introducao_po.tex) — páginas 1–34 do PDF compilado (todas as seções).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t01/`](../../../python/topicos/t01/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`mrp_didatico`](../../../dados/didaticos/mrp_didatico.json) — instância autoral com a estrutura do exemplo da Seção 1.3, usada por padrão.
- `mrp_secao_1_3` — dados do livro, **não distribuídos**; usados apenas se o aluno criar o arquivo local descrito em [`dados/livro/`](../../../dados/livro/README.md). Os números do deck do Cap. 1 correspondem a esses dados.

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** O Capítulo 1 não possui seção de exercícios.
- **Autorais:** [E01 — Extensões do modelo MRP com capacidade](../../../exercicios/nivel-02-modelagem/E01-mrp-extensoes.md); [E02 — Variação da capacidade no MRP](../../../exercicios/nivel-04-aplicacao-computacional/E02-mrp-variacao-capacidade.md)

## Laboratório

Sem laboratório previsto para este tópico.

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 1.1–1.4.
- Hillier e Lieberman (2013), cap. 1–2.
