# Registro de alterações

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Versões organizadas por semestre letivo (`AAAA.S`) e, dentro dele, por fase do projeto.

## [Não lançado]

### Publicação (29/12/2026)

- Repositório público `PeixotoJr/otimizacao-linear` criado e enviado (commit inicial `22cd800`); GitHub Pages ativado. Portal: <https://peixotojr.github.io/otimizacao-linear/>.
- `site/config.json` aponta para o repositório; notebooks regenerados com a célula do Google Colab.
- Primeira execução real dos workflows: Python, LaTeX e Pages aprovados; laboratórios reprovados em 1 teste (largura de `sensibilidade` no Chromium do GitHub), **corrigido**: as tabelas do relatório agora ficam em contêiner rolável.
- README com a URL do portal e os selos dos workflows.

### Fase 5 — Validação (29/12/2026)

#### Verificado

- **Livro-base**, contra o PDF (edição eletrônica de 2011, ISBN 978-85-352-5193-7, © 2007 da edição impressa): título, autores e editora; numeração das seções dos Caps. 1 a 4; páginas dos 16 tópicos; existência e cobertura dos 77 exercícios citados (33 + 31 + 13, cada um num único tópico); amostra de 12 enunciados; subseções dos algoritmos; terminologia e notação. Relato em `docs/verificacao-bibliografica.md`.
- **Links**: internos (Markdown, portal, páginas dos laboratórios) e os 4 links externos dos documentos (existentes).
- **Arquivos**: codificação, finais de linha, arquivos vazios, nomes portáveis, tamanho, instâncias documentadas e usadas, exercícios listados.
- **Compilação, testes e workflows**: rodada final completa (ver `docs/entrega-final.md`).

#### Corrigido

- **Páginas do livro em 13 tópicos**: a regra antiga ("página anterior ao início da seção seguinte") cortava o fim das seções que terminam na mesma página em que começa a seguinte. Ex.: T08 passou de pp. 99–102 para pp. 99–103, incluindo o método do M-grande; T05 passou a incluir a abertura da Seção 2.6 (p. 66). Exemplo MRP: pp. 5–11 (antes 5–12). Singular/plural de "Seção/Seções" nos cabeçalhos.
- Laboratórios passam a citar a subseção conferida (3.9.1, 3.9.2, 4.2.1, 4.2.4, 4.3).
- `docs/notacao.md`: correspondência entre "preço-sombra"/"potencial nodal" e os termos do livro.

#### Adicionado

- `docs/livro-base-referencias.json` (seções, páginas e contagens; sem texto do livro) e `tests/validacao/test_bibliografia.py`.
- `tests/validacao/test_arquivos.py` (higiene e referências cruzadas).
- `docs/entrega-final.md`, `docs/manutencao.md`, `docs/verificacao-bibliografica.md`; histórico (CHANGELOG) e documentos novos publicados no portal.

### Fase 4 — Automação (29/12/2026)

#### Adicionado

- Quatro workflows do GitHub Actions em `.github/workflows/`:
  - `test-python.yml`: matriz Python 3.11 e 3.13; `ruff` com anotações; os 16 exemplos; os 16 notebooks com nbmake; pytest (exceto os testes `lento`, cobertos pelo nbmake e pelo workflow dos laboratórios) com relatório JUnit como artefato.
  - `build-beamer.yml`: TeX Live (9 pacotes levantados dos logs de compilação) e biber; compilação em modo estrito; PDFs como artefato `slides-pdf` e logs em caso de falha.
  - `test-laboratorios.yml`: arquivos essenciais e catálogo, ESLint, referências do Python atualizadas, núcleo JS × Python (`node:test`) e testes de interface no Chromium (Playwright).
  - `deploy-pages.yml`: compila os slides, gera o portal com o repositório real (`github.repository`), valida estrutura e links e publica no GitHub Pages a cada *push* na `main`.
- `.github/dependabot.yml` (ações, npm e pip; ignora versões *major* do PuLP).
- `scripts/compilar-beamer.sh --estrito`: falha com Overfull `\vbox`, citação indefinida ou erro do biber; anotações `::error`/`::warning` e tabela-resumo no GitHub Actions.
- `scripts/verificar_site.py`: valida o portal gerado (páginas obrigatórias, links locais, `lang`, título, `h1`, links externos só para o repositório informado).
- `scripts/construir_site.py --repositorio --ramo`; `scripts/gerar_notebooks.py` cria, quando `site/config.json` tiver o repositório, uma célula que só age no Google Colab (clona o repositório e instala o PuLP). O botão do Colab só aparece no portal nesse caso; o Binder usa o repositório completo (`runtime.txt` com Python 3.11).
- `docs/publicacao.md`: passos para criar o repositório, ativar o Pages e concluir a configuração.
- Etapa `actionlint` em `scripts/validar-projeto.sh` (quando instalado).

#### Corrigido

- `scripts/validar-projeto.sh`: a busca por PDFs do livro-base usava `find | grep -q` com `pipefail`, sujeito a falso negativo; agora usa substituição de comando. `cd` nos scripts passou a abortar em caso de falha (avisos do shellcheck).

#### Verificado

- `actionlint` (com shellcheck) e `yamllint` sem problemas.
- Simulação local de cada workflow em cópia limpa e ambiente novo: os quatro aprovados (Python 3.11 e 3.13: 16 exemplos, 16 notebooks, 415 testes; 4 decks sem Overfull `\vbox`; laboratórios: ESLint, 15 testes JS, 12 testes de interface; portal: 81 páginas, 0 problemas).
- **Não verificado** (sem acesso ao GitHub): execução real dos workflows, existência das versões das ações, GitHub Pages, Binder e Colab.

### Fase 3 — Portal e laboratórios (29/12/2026)

#### Adicionado

- **Portal** gerado por `scripts/construir_site.py` a partir dos README do repositório: 11 áreas (Início com o título e o subtítulo da disciplina, Plano de ensino, Conteúdo programático, Aulas, Códigos em Python, Dados, Laboratórios, Exercícios, Projetos, Avaliações, Referências), uma página por tópico (16) com quadro de recursos e navegação entre tópicos, páginas dos 16 exemplos, dos exercícios e dos documentos. Links relativos reescritos sem links quebrados; Colab, Binder e GitHub só aparecem quando `site/config.json` tiver o repositório real.
- **Núcleo de cálculo dos laboratórios** (`laboratorios/js/nucleo/`): frações exatas, simplex em tabelas e revisado (Dantzig e Bland), duas fases, dual simplex e nova restrição, sensibilidade, *branch-and-bound*, corte de Gomory, geometria 2D, Dijkstra, Ford, Kruskal e Ford-Fulkerson, com as mesmas regras de desempate do pacote Python.
- **10 laboratórios interativos** (de 18 previstos): resolução gráfica (T04), soluções básicas (T05), simplex revisado (T06), simplex em tabelas com pivô escolhido pelo aluno (T07), Fase I, degeneração e ciclagem (T08), sensibilidade (T11), dual simplex (T12), *branch-and-bound* (T15), caminho mínimo e fluxo máximo (T16). Todos com conceito, entrada de dados, passo a passo com velocidade e reinício, equações em KaTeX e relação com o curso.
- KaTeX 0.16.22 (MIT) embutido em `laboratorios/assets/vendor/katex/`, para funcionar sem acesso à internet.
- `laboratorios/modulos.json` (catálogo), `laboratorios/index.html`, `templates/laboratorios/modelo.html`, ESLint (`laboratorios/package.json`, `eslint.config.js`).
- Testes: núcleo JS × `laboratorios/testes/referencias.json` gerado pelo Python (exemplo-guia, Beale, 50 PLs aleatórios resolvidos pelo HiGHS, sensibilidade de 13 problemas, 17 árvores de *branch-and-bound* (slides, mochila e 15 aleatórias), redes); portal (links, 11 áreas, 16 tópicos, acessibilidade básica, contraste WCAG AA da paleta); navegador real opcional (Playwright) executando todas as páginas e cada laboratório até o fim.
- Dependência `markdown==3.11.5` (gerador do portal); extra opcional `navegador` (Playwright).

#### Alterado

- README dos tópicos: situação atualizada e seção "Laboratório" com links reais; README principal com acesso aos laboratórios e instruções do portal.
- `ruff` ignora `_site/`; E501 dispensado apenas em `scripts/construir_site.py` (modelos HTML).

#### Verificado

- A suíte completa passa em **Python 3.11** (versão mínima) com o `requirements.txt` fixado, além do 3.13.

### Fase 2 — Migração dos artefatos (28/12/2026)

#### Adicionado

- Decks Beamer dos Caps. 1 a 4 em `slides/capNN/` e template UNIFOR, preâmbulo, estilo de código, logos e `referencias_po.bib` em `slides/libs/`.
- Pacote `otimizacao` implementado: `dados`, `modelos`, `forma_padrao`, `grafico`, `simplex`, `dualidade`, `sensibilidade`, `dual_simplex`, `inteira`, `redes`.
- 16 exemplos executáveis (`python/topicos/tNN/exemplo.py`), com o código PuLP/NetworkX dos slides, notebook equivalente gerado por `scripts/gerar_notebooks.py` e README com problema, modelo, hipóteses, dados, saída esperada, interpretação e limitações.
- 20 instâncias autorais em `dados/didaticos/` (JSON), extraídas dos slides, com dicionário de dados em `dados/README.md`; inclui `mrp_didatico`, substituta autoral dos dados do livro no T01.
- 9 exercícios autorais (migrados das atividades "Prática" e "Computacional" dos slides) com gabaritos cujos números são gerados por `exercicios/gabaritos/calcular_gabaritos.py`.
- Testes: unitários com casos extremos; validação dos algoritmos contra HiGHS e NetworkX em instâncias aleatórias com sementes fixas; reprodutibilidade das saídas dos exemplos, dos números dos slides e dos gabaritos; sincronia e execução dos notebooks.

#### Alterado

- Decks: bibliografia unificada em `libs/referencias_po.bib`; sumário em duas colunas; ajustes de diagramação que eliminaram todos os *Overfull \vbox*. Conteúdo e números inalterados.
- READMEs dos tópicos e tabela de navegação do README principal passam a apontar para os decks, exemplos, instâncias e exercícios reais.
- `ruff`: linhas de até 99 caracteres; nomes no estilo da notação do livro (`N803`, `N806`) aceitos.

#### Decisões

- Os dados do exemplo MRP da Seção 1.3 permanecem no deck do Cap. 1, mas **não** entram no repositório: o exemplo do T01 usa `mrp_didatico` e só reproduz os números do deck se o aluno criar `dados/livro/mrp_secao_1_3.json` (ignorado pelo Git). O teste correspondente é pulado quando o arquivo não existe.

#### Corrigido

- `redes.potenciais` agora recusa conjuntos de arcos que não formam árvore geradora (antes podia devolver potenciais parciais).

### Fase 1 — Estruturação (28/12/2026)

#### Adicionado

- Arquitetura de pastas do repositório (aulas, slides, python, dados, laboratórios, exercícios, projetos, avaliações, templates, testes, scripts, site).
- 16 tópicos (`OTL-T01` a `OTL-T16`) em 4 partes, cada um com `README.md` contendo ementa, seções e páginas do livro, objetivos, pré-requisitos, equações, hipóteses, instâncias planejadas e exercícios do livro.
- Documentação: `README.md`, `docs/` (plano de ensino, objetivos, metodologia, notação, convenções de sinal, referências, FAQ).
- Governança: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `CITATION.cff`, modelos de *issue* e de *pull request*.
- Licenças: MIT para código; CC BY-NC-SA 4.0 para conteúdo autoral; exclusões explícitas (livro-base, marcas UNIFOR).
- Ambiente Python: `pyproject.toml` (pacote `otimizacao`, ruff, pytest) e `requirements.txt` com versões fixadas compatíveis com Python 3.11.
- Testes de validação da estrutura e dos links, e teste de reprodutibilidade das convenções de sinal.
- Scripts `validar-projeto.sh`, `executar-exemplos.sh` e `compilar-beamer.sh`.

#### Verificado

- Numeração e páginas das seções dos Capítulos 1 a 4 conferidas no sumário do livro-base; a tabela de tópicos do prompt foi mantida sem alterações.
- Terminologia da Seção 2.8 ajustada ao livro: "método das duas fases" e "método do M-grande".
- Regras anticiclagem (ex.: Bland) não constam do Capítulo 2 do livro; marcadas como conteúdo complementar.
