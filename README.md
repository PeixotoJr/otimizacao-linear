# Otimização Linear

[![Validação Python](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/test-python.yml/badge.svg)](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/test-python.yml)
[![Compilação LaTeX](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/build-beamer.yml/badge.svg)](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/build-beamer.yml)
[![Validação dos laboratórios](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/test-laboratorios.yml/badge.svg)](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/test-laboratorios.yml)
[![Publicação do portal](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/PeixotoJr/otimizacao-linear/actions/workflows/deploy-pages.yml)

**Portal da disciplina:** <https://peixotojr.github.io/otimizacao-linear/>

**Universidade de Fortaleza (UNIFOR)** · Prof. Me. Júlio Peixoto · julio.peixoto@unifor.br

> *Da decisão ao modelo: aprendendo a formular, resolver e interpretar problemas de otimização.*

Material didático, slides, códigos em Python, instâncias e laboratórios interativos da disciplina **Otimização Linear**, baseada em ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia* (Elsevier: ABEPRO, 2011).

> **Situação do projeto:** Fases 1 (estruturação), 2 (migração dos artefatos), 3 (portal e laboratórios), 4 (automação) e 5 (validação) concluídas: slides dos Caps. 1 a 4, pacote `otimizacao`, um exemplo executável por tópico, instâncias didáticas, exercícios com gabarito verificado, portal gerado a partir do repositório e 10 de 18 laboratórios interativos. Repositório publicado em `PeixotoJr/otimizacao-linear`, com os quatro workflows do GitHub Actions em execução e o portal em <https://peixotojr.github.io/otimizacao-linear/>. Relatório final, pendências e limitações em [docs/entrega-final.md](docs/entrega-final.md).

## Descrição

O repositório é uma plataforma de apoio ao ensino e à aprendizagem de otimização linear (*Linear Programming*) para cursos de Engenharia e Gestão. Ele integra:

**problema → modelo → geometria → algoritmo → resolução em Python → dualidade e sensibilidade → simulação → interpretação → exercícios → avaliação.**

## Objetivos

Ao final da disciplina, o estudante deverá ser capaz de:

1. **Formular** problemas reais de engenharia e gestão como modelos de otimização linear, inteira e em redes.
2. **Resolver** problemas pelo método gráfico, pelo método simplex e por *solvers* profissionais.
3. **Construir** o problema dual e **interpretar** preços-sombra e análises de sensibilidade.
4. **Aplicar** *branch-and-bound* e planos de corte a problemas inteiros.
5. **Resolver** problemas de caminhos, árvores e fluxos em redes.
6. **Avaliar** criticamente as hipóteses e limitações de cada modelo.

Detalhes em [`docs/objetivos-aprendizagem.md`](docs/objetivos-aprendizagem.md).

## Conteúdo programático

16 tópicos em 4 partes, seguindo os Capítulos 1 a 4 do livro-base. Os Capítulos 5 a 7 (programação dinâmica e filas) não fazem parte desta disciplina.

| Tópico | Conteúdo | Seções | Slides | Python | Laboratório |
|---|---|---|---|---|---|
| **Parte 1** | **Fundamentos de PO e modelagem** | | | | |
| OTL-T01 | [Introdução à PO e modelagem](aulas/parte-1-fundamentos/t01-introducao-modelagem/README.md) | 1.1–1.4 | [Cap. 1](slides/cap01/cap01_introducao_po.tex) | [t01](python/topicos/t01/README.md) | — |
| **Parte 2** | **Otimização linear** | | | | |
| OTL-T02 | [Modelagem: aplicações](aulas/parte-2-otimizacao-linear/t02-modelagem-aplicacoes/README.md) | 2.1–2.2 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t02](python/topicos/t02/README.md) | em desenvolvimento |
| OTL-T03 | [Hipóteses e forma padrão](aulas/parte-2-otimizacao-linear/t03-hipoteses-forma-padrao/README.md) | 2.3–2.4 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t03](python/topicos/t03/README.md) | em desenvolvimento |
| OTL-T04 | [Resolução gráfica](aulas/parte-2-otimizacao-linear/t04-resolucao-grafica/README.md) | 2.5 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t04](python/topicos/t04/README.md) | [Resolução gráfica](laboratorios/modulos/resolucao-grafica/index.html) |
| OTL-T05 | [Soluções básicas](aulas/parte-2-otimizacao-linear/t05-solucoes-basicas/README.md) | 2.6.1–2.6.2 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t05](python/topicos/t05/README.md) | [Soluções básicas e vértices](laboratorios/modulos/solucoes-basicas/index.html) |
| OTL-T06 | [Simplex revisado](aulas/parte-2-otimizacao-linear/t06-simplex-revisado/README.md) | 2.6.3–2.6.5 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t06](python/topicos/t06/README.md) | [Simplex revisado](laboratorios/modulos/simplex-revisado/index.html) |
| OTL-T07 | [Simplex em tabelas](aulas/parte-2-otimizacao-linear/t07-simplex-tabelas/README.md) | 2.7 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t07](python/topicos/t07/README.md) | [Simplex em tabelas](laboratorios/modulos/simplex-tabelas/index.html) |
| OTL-T08 | [Duas fases e M-grande](aulas/parte-2-otimizacao-linear/t08-fase-i-grande-m/README.md) | 2.8 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t08](python/topicos/t08/README.md) | [Fase I, degeneração e ciclagem](laboratorios/modulos/fase-i-degeneracao/index.html) |
| OTL-T09 | [Programação de metas](aulas/parte-2-otimizacao-linear/t09-programacao-metas/README.md) | 2.9 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t09](python/topicos/t09/README.md) | em desenvolvimento |
| OTL-T10 | [Dualidade](aulas/parte-2-otimizacao-linear/t10-dualidade/README.md) | 2.10.1–2.10.2 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t10](python/topicos/t10/README.md) | em desenvolvimento |
| OTL-T11 | [Análise de sensibilidade](aulas/parte-2-otimizacao-linear/t11-sensibilidade/README.md) | 2.10.3 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t11](python/topicos/t11/README.md) | [Análise de sensibilidade](laboratorios/modulos/sensibilidade/index.html) |
| OTL-T12 | [Dual simplex e reotimização](aulas/parte-2-otimizacao-linear/t12-dual-simplex-reotimizacao/README.md) | 2.10.4–2.10.6 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t12](python/topicos/t12/README.md) | [Dual simplex e reotimização](laboratorios/modulos/dual-simplex/index.html) |
| OTL-T13 | [Teoria de jogos](aulas/parte-2-otimizacao-linear/t13-teoria-jogos/README.md) | 2.11 | [Cap. 2](slides/cap02/cap02_otimizacao_linear.tex) | [t13](python/topicos/t13/README.md) | em desenvolvimento |
| **Parte 3** | **Otimização linear inteira** | | | | |
| OTL-T14 | [Modelagem inteira](aulas/parte-3-otimizacao-inteira/t14-modelagem-inteira/README.md) | 3.1–3.8 | [Cap. 3](slides/cap03/cap03_otimizacao_discreta.tex) | [t14](python/topicos/t14/README.md) | em desenvolvimento |
| OTL-T15 | [*Branch-and-bound* e cortes](aulas/parte-3-otimizacao-inteira/t15-branch-and-bound-cortes/README.md) | 3.9–3.11 | [Cap. 3](slides/cap03/cap03_otimizacao_discreta.tex) | [t15](python/topicos/t15/README.md) | [Branch-and-bound](laboratorios/modulos/branch-and-bound/index.html) (+1 em desenvolvimento) |
| **Parte 4** | **Otimização em redes** | | | | |
| OTL-T16 | [Otimização em redes](aulas/parte-4-redes/t16-otimizacao-redes/README.md) | 4.1–4.3 | [Cap. 4](slides/cap04/cap04_otimizacao_redes.tex) | [t16](python/topicos/t16/README.md) | [Caminho mínimo: Dijkstra × Ford](laboratorios/modulos/caminho-minimo/index.html); [Fluxo máximo](laboratorios/modulos/fluxo-maximo/index.html) (+1 em desenvolvimento) |

## Tecnologias

- **Python 3.11+**: NumPy, SciPy (`linprog`/HiGHS), PuLP 2.9 (CBC), pandas, Matplotlib, NetworkX; Jupyter.
- **LaTeX/Beamer** com o template institucional UNIFOR, PGFPlots, TikZ e algorithm2e.
- **Web**: HTML5, CSS3, JavaScript, SVG e Canvas; KaTeX para equações.
- **Qualidade**: ruff, pytest, nbmake; GitHub Actions e GitHub Pages.

## Organização do repositório

```
otimizacao-linear/
├── aulas/          # 16 tópicos: README, slides, notas de aula e exercícios por tópico
├── slides/         # decks Beamer por capítulo (fonte única) e template UNIFOR
├── python/         # pacote otimizacao, exemplos por tópico e notebooks
├── dados/          # instâncias didáticas e dados públicos documentados
├── laboratorios/   # laboratórios interativos (HTML/JS)
├── exercicios/     # exercícios em 4 níveis e gabaritos
├── projetos/       # projetos práticos e projeto integrador
├── avaliacoes/     # listas, quizzes, provas-modelo e rubricas
├── templates/      # modelos para slides, notebooks, exercícios e laboratórios
├── tests/          # testes unitários, de algoritmos, reprodutibilidade e validação
├── scripts/        # automação local (executar, compilar, validar)
├── docs/           # plano de ensino, notação, convenções e referências
└── site/           # portal web (GitHub Pages)
```

## Instalação do ambiente Python

Com `venv`:

```bash
git clone <URL-do-repositório>
cd otimizacao-linear
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

Com `conda`:

```bash
conda create -n otimizacao-linear python=3.11
conda activate otimizacao-linear
pip install -r requirements.txt
pip install -e .
```

Verifique a instalação:

```bash
ruff check .
pytest
bash scripts/validar-projeto.sh
```

## Executar os exemplos

Cada tópico tem um exemplo executável (script e notebook equivalentes), com a saída esperada documentada no README do exemplo:

```bash
python python/topicos/t04/exemplo.py     # exemplo de um tópico
bash scripts/executar-exemplos.sh        # todos os exemplos
```

## Compilar os slides

Requer TeX Live com `pdflatex`, `biber`, `beamerposter`, `biblatex`, `algorithm2e`, `pgfplots` e `babel-portuguese`:

```bash
bash scripts/compilar-beamer.sh              # todos os decks em slides/
bash scripts/compilar-beamer.sh slides/cap02 # um deck
```

Os PDFs não são versionados. Situação de cada deck em [`slides/README.md`](slides/README.md).

## Laboratórios interativos

10 de 18 laboratórios prontos, com execução passo a passo, controle de velocidade e cálculos reais no navegador (núcleo em `laboratorios/js/nucleo/`, validado contra o pacote Python, o HiGHS e o NetworkX). Lista completa em [`laboratorios/README.md`](laboratorios/README.md).

Para abrir a partir do repositório (os módulos JavaScript não carregam com `file://`):

```bash
python -m http.server 8000      # na raiz do repositório
# abra http://localhost:8000/laboratorios/index.html
```

## Portal

O portal da disciplina é gerado a partir dos README e documentos do repositório:

```bash
python scripts/construir_site.py          # gera _site/ (não versionado)
python -m http.server 8000 -d _site       # abra http://localhost:8000
```

O workflow `deploy-pages.yml` publica o portal no GitHub Pages a cada atualização da branch `main`. Portal publicado em <https://peixotojr.github.io/otimizacao-linear/> (desde 29/12/2026). Detalhes da publicação e da configuração em [docs/publicacao.md](docs/publicacao.md).

## Integração contínua

| Workflow | O que verifica |
|---|---|
| [`test-python.yml`](.github/workflows/test-python.yml) | Python 3.11 e 3.13: `ruff`, os 16 exemplos, os 16 notebooks (nbmake), testes unitários, de algoritmos e de reprodutibilidade |
| [`build-beamer.yml`](.github/workflows/build-beamer.yml) | compilação dos decks (pdflatex + biber) em modo estrito; PDFs como artefato |
| [`test-laboratorios.yml`](.github/workflows/test-laboratorios.yml) | ESLint, núcleo JS × referências do Python, testes de interface no Chromium |
| [`deploy-pages.yml`](.github/workflows/deploy-pages.yml) | gera, valida e publica o portal |

Os workflows também foram validados com `actionlint` e executados localmente em ambiente limpo antes da publicação.

## Documentação

- [Plano de ensino](docs/plano-de-ensino.md)
- [Objetivos de aprendizagem](docs/objetivos-aprendizagem.md)
- [Metodologia](docs/metodologia.md)
- [Notação](docs/notacao.md)
- [Convenções de sinal: livro × PuLP × SciPy](docs/convencoes-de-sinal.md)
- [Referências](docs/referencias.md)
- [Perguntas frequentes](docs/faq.md)
- [Publicação no GitHub e no GitHub Pages](docs/publicacao.md)
- [Manutenção: como acrescentar tópicos, exercícios, instâncias e laboratórios](docs/manutencao.md)
- [Verificação bibliográfica](docs/verificacao-bibliografica.md)
- [Entrega final (Fase 5)](docs/entrega-final.md)

## Como contribuir

Leia o [guia de contribuição](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md). Use os modelos de *issue* para relatar erros, sugerir melhorias, pedir exercícios ou instâncias e reportar problemas nos laboratórios.

## Referências

- ARENALES, M.; ARMENTANO, V.; MORABITO, R.; YANASSE, H. *Pesquisa Operacional para Cursos de Engenharia*. Rio de Janeiro: Elsevier: ABEPRO, 2011. (**livro-base**)
- HILLIER, F. S.; LIEBERMAN, G. J. *Introdução à Pesquisa Operacional*. 9. ed. Porto Alegre: AMGH, 2013.
- TAHA, H. A. *Pesquisa Operacional*. 8. ed. São Paulo: Pearson Prentice Hall, 2008.

Lista completa em [`docs/referencias.md`](docs/referencias.md).

## Licença e direitos

- **Código:** [MIT](LICENSE).
- **Conteúdo autoral** (notas, slides, exercícios): CC BY-NC-SA 4.0.
- **Livro-base e marcas UNIFOR:** não licenciados por este repositório.

Detalhes em [LICENSE-CONTEUDO.md](LICENSE-CONTEUDO.md). Para citar, veja [CITATION.cff](CITATION.cff).
