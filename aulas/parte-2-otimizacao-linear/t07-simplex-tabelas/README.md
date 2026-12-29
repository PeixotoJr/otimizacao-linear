# OTL-T07 — Método simplex em tabelas

> **Livro-base:** Arenales et al. (2011), Seção 2.7 (pp. 93–98).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Organização do método simplex em tabelas: linha de custos relativos, escolha do pivô e pivoteamento por eliminação de Gauss.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Montar a tabela simplex inicial.
- Escolher o pivô pela regra do menor custo relativo e pela razão mínima.
- Executar o pivoteamento e ler a solução e o valor da função objetivo em cada tabela.

## Pré-requisitos

- T05 e T06.
- Eliminação de Gauss.

## Conceitos e equações principais

- Tabela: $[\,B^{-1}A \mid B^{-1}b\,]$ com a linha de custos relativos $\hat{c}$.
- Pivoteamento: normalizar a linha do pivô e zerar o restante da coluna.

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Base inicial factível (ex.: folgas com $b\ge 0$).

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 30–32 do PDF compilado (Método simplex em tabelas).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t07/`](../../../python/topicos/t07/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Sem exercício específico identificado na Seção 2.12; aplicar às instâncias dos Exercícios 2.18 e 2.19.
- **Autorais:** em desenvolvimento.

## Laboratório

- [Simplex em tabelas](../../../laboratorios/modulos/simplex-tabelas/index.html) — Pivoteamento automático (Dantzig, Bland) ou escolhido pelo aluno, com frações exatas.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.7.
