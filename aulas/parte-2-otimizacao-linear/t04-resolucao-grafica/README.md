# OTL-T04 — Resolução gráfica e casos especiais

> **Livro-base:** Arenales et al. (2011), Seção 2.5 (pp. 54–66).
> **Situação:** slides, exemplo Python (script e notebook) e instâncias disponíveis; laboratório interativo disponível; notas de aula em desenvolvimento.

## Ementa

Região factível de problemas com duas variáveis, curvas de nível e gradiente, vértice ótimo. Ótimos múltiplos, problemas ilimitados, infactíveis e soluções degeneradas.

## Objetivos de aprendizagem

Ao final do tópico, o estudante deverá ser capaz de:

- Representar graficamente a região factível de um problema com duas variáveis.
- Determinar o vértice ótimo pelas curvas de nível.
- Identificar restrições ativas e folgas na solução ótima.
- Reconhecer ótimos múltiplos, problema ilimitado, infactível e vértice degenerado.

## Pré-requisitos

- T03.
- Retas e semiplanos no $\mathbb{R}^2$.

## Conceitos e equações principais

- Curva de nível: $c^Tx = z$; gradiente $\nabla f = c$.
- Se existe solução ótima, existe um vértice ótimo.
- Região factível: poliedro convexo (interseção de semiplanos).

Notação: ver [`docs/notacao.md`](../../../docs/notacao.md).

## Hipóteses do modelo

- Duas variáveis de decisão.

## Slides

Deck do capítulo: [`slides/cap02/cap02_otimizacao_linear.tex`](../../../slides/cap02/cap02_otimizacao_linear.tex) — páginas 20–23 do PDF compilado (Resolução gráfica).

Compilação: `bash scripts/compilar-beamer.sh`. O PDF não é versionado.

## Códigos Python

Exemplo do tópico: [`python/topicos/t04/`](../../../python/topicos/t04/README.md) — script `exemplo.py` e notebook `exemplo.ipynb` equivalentes, com a saída esperada conferida por teste.

## Instâncias utilizadas

- [`inversores`](../../../dados/didaticos/inversores.json)

Dicionário de dados: [`dados/README.md`](../../../dados/README.md).

## Exercícios

- **Livro (citados apenas pelo número):** Exercícios 2.18 e 2.19.
- **Autorais:** [E03 — Exemplo-guia com novo lucro do produto A](../../../exercicios/nivel-03-resolucao-algoritmica/E03-exemplo-guia-novo-lucro.md)

## Laboratório

- [Resolução gráfica](../../../laboratorios/modulos/resolucao-grafica/index.html) — Região factível, vetor gradiente, curva de nível deslizante, vértice ótimo e casos especiais.

Os laboratórios são abertos pelo portal ou servindo a raiz do repositório por HTTP (`python -m http.server`).

## Bibliografia

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. Seção 2.5.
