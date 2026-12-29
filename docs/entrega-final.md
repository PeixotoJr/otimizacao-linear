# Entrega final do repositório

Relatório da Fase 5 (validação), em 29/12/2026, com os 11 itens da entrega prevista no plano do projeto. Todos os números abaixo vêm de verificações executadas nesta data. O que **não** pôde ser verificado está dito explicitamente.

## 1. Árvore de diretórios

Entre parênteses, a quantidade de arquivos versionados (sem contar `.gitkeep`). Total: 335 arquivos.

```
otimizacao-linear/
├── README.md, LICENSE, LICENSE-CONTEUDO.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md,
│   CHANGELOG.md, CITATION.cff, pyproject.toml, requirements.txt, runtime.txt, .gitignore
├── .github/            (11)  workflows/ (4), ISSUE_TEMPLATE/ (5), PR template, dependabot
├── aulas/              (17)  README + 16 tópicos em 4 partes
├── slides/             (15)  cap01–cap04 (decks .tex), libs/ (template UNIFOR, bib), deck-sintese/ (vazia)
├── python/             (60)  otimizacao/ (pacote, 11 módulos), topicos/t01–t16 (script, notebook, README)
├── dados/              (22)  didaticos/ (20 instâncias JSON), livro/ (só README), publicos/ (vazia)
├── exercicios/         (20)  9 exercícios em 3 níveis, gabaritos/ (9 + calculadora)
├── laboratorios/       (70)  js/nucleo, js/ui, modulos/ (10 prontos), css, assets (KaTeX), testes
├── site/                (6)  config, CSS, JS e marca do portal (páginas geradas em _site/)
├── docs/               (13)  plano, objetivos, metodologia, notação, sinais, referências, FAQ,
│                             publicação, manutenção, verificação bibliográfica, esta entrega
├── scripts/             (7)  compilar-beamer, executar-exemplos, validar-projeto, construir_site,
│                             verificar_site, gerar_notebooks, gerar_referencias_labs
├── tests/              (20)  unitarios, algoritmos, reprodutibilidade, notebooks, laboratorios, validacao
├── templates/           (2)  laboratorios/modelo.html (beamer, notebook e exercícios: vazias)
├── projetos/            (1)  3 pastas vazias
└── avaliacoes/          (1)  4 pastas vazias
```

## 2. Componentes

| Componente | O que é | Como se usa |
|---|---|---|
| Tópicos (`aulas/`) | README por tópico com ementa, seções e páginas do livro, objetivos, equações, slides, códigos, instâncias, exercícios e laboratório | leitura; página gerada no portal |
| Slides (`slides/`) | 4 decks Beamer no template UNIFOR (153 páginas) | `bash scripts/compilar-beamer.sh` |
| Pacote `otimizacao` | forma padrão, resolução gráfica, simplex (revisado, tabelas, duas fases, Bland), dualidade, sensibilidade, dual simplex, *branch-and-bound*, Gomory, redes | `pip install -e .` |
| Exemplos (`python/topicos/`) | 16 scripts e notebooks equivalentes, com saída esperada documentada | `python python/topicos/t04/exemplo.py` |
| Instâncias (`dados/didaticos/`) | 20 instâncias autorais com dicionário e solução de referência | `otimizacao.dados.carregar(nome)` |
| Exercícios | 9 autorais com gabarito calculado; os 77 do livro, citados pelo número | `exercicios/README.md` |
| Laboratórios | 10 módulos interativos sobre um núcleo de cálculo em JavaScript validado contra o Python | `python -m http.server` e `laboratorios/index.html` |
| Portal | 86 páginas geradas dos README (11 áreas, 16 tópicos) | `python scripts/construir_site.py` |
| Automação | 4 workflows do GitHub Actions e Dependabot | ver [publicacao.md](publicacao.md) |

## 3. Tópicos implementados

**16 de 16** tópicos com README completo, slides (Caps. 1 a 4), exemplo Python (script e notebook) com saída verificada e instâncias. Laboratórios: **10 de 18** módulos previstos. Notas de aula: 0 de 16 (pendente).

## 4. Arquivos e artefatos produzidos

| Artefato | Quantidade |
|---|---|
| Decks Beamer | 4 (34 + 53 + 39 + 27 páginas) |
| Módulos Python do pacote | 11 (incluindo `__init__.py` e `modelos.py`) |
| Exemplos (script + notebook + README) | 16 |
| Instâncias didáticas | 20 |
| Exercícios autorais com gabarito | 9 |
| Laboratórios prontos | 10 |
| Páginas do portal | 86 |
| Workflows | 4 |
| Documentos em `docs/` | 13 (incluindo o JSON de referências do livro) |
| Testes pytest | 459, em 6 categorias (abaixo); 15 testes JavaScript |

## 5. Testes Python, algoritmos didáticos e reprodutibilidade

Execução de 29/12/2026, Python 3.13, com Chrome para os testes de navegador e os dados locais do livro presentes: **459 aprovados, 0 falhas**. Numa cópia limpa (sem os dados do livro), o teste do MRP é pulado, como previsto. Em Python 3.11 e 3.13, numa cópia limpa com o `requirements.txt` fixado, o workflow Python aprova 429 testes rápidos, os 16 exemplos e os 16 notebooks (seção 7).

| Categoria | Testes | O que garante |
|---|---|---|
| `unitarios` | 66 | cada módulo, inclusive infactível, ilimitado, ótimos múltiplos, degeneração, ciclagem (Beale, com e sem Bland), posto incompleto, redundância, variáveis livres, $b<0$, dados ausentes |
| `algoritmos` | 140 | simplex, duas fases, *branch-and-bound* e algoritmos em redes iguais a HiGHS e NetworkX em instâncias aleatórias com semente fixa |
| `reprodutibilidade` | 56 | saída dos 16 exemplos = README; números dos slides = código; gabaritos = calculadora; convenções de sinal |
| `notebooks` | 35 | sincronia com os scripts, execução completa, célula do Colab |
| `laboratorios` | 3 | núcleo JS × referências do Python; ESLint |
| `validacao` | 159 | estrutura, links, metadados, portal, acessibilidade e contraste, navegador real (todas as páginas, cada laboratório até o fim, tela de celular), higiene de arquivos, coerência com o livro-base |

## 6. Compilação LaTeX

`bash scripts/compilar-beamer.sh --estrito`: **4 decks, 0 erros, 0 Overfull `\vbox`, 0 citações indefinidas**. Restam 6 Overfull `\hbox` de até 3,6 pt, imperceptíveis, reportados como aviso.

## 7. GitHub Actions

Primeira execução real, no *push* do commit inicial (`22cd800`, 29/12/2026):

| Workflow | Resultado |
|---|---|
| `test-python.yml` | aprovado (Python 3.11 e 3.13) |
| `build-beamer.yml` | aprovado (4 decks, modo estrito; PDFs como artefato) |
| `deploy-pages.yml` | aprovado (portal construído, validado e publicado) |
| `test-laboratorios.yml` | **reprovado em 1 de 12 testes de interface**: no Chromium do GitHub, com fontes mais largas que as do ambiente local, a página do laboratório de sensibilidade ficava com 410 px a 390 px de tela (tabelas do relatório sem contêiner rolável). Corrigido no commit seguinte; agora todas as páginas cabem até em 340 px |

Antes da publicação, os workflows também foram validados com `actionlint`, `shellcheck` e `yamllint` e simulados localmente em cópia limpa. O Dependabot abriu, na primeira execução, 5 *pull requests* atualizando ações (`checkout` 5→7, `upload-artifact` 4→7, `configure-pages` 5→6, `upload-pages-artifact` 4→5, `deploy-pages` 4→5), que aguardam revisão.

## 8. GitHub Pages

**Publicado** em <https://peixotojr.github.io/otimizacao-linear/> (repositório público `PeixotoJr/otimizacao-linear`). A URL foi informada pelo próprio job de implantação. Conferido após a publicação: página inicial (título, subtítulo e as 11 áreas) e página do T08 (faixa do livro corrigida, PDF do deck, notebook, Colab, Binder e laboratório). Antes da publicação, o portal foi verificado localmente (86 páginas, 0 problemas de links ou estrutura).

## 9. Instruções de atualização

Como acrescentar um tópico, slides, um exercício, uma instância ou um laboratório e como atualizar dependências e versões: [manutencao.md](manutencao.md).

## 10. Pendências

| Pendência | Situação |
|---|---|
| Revisar os 5 *pull requests* do Dependabot (atualização das ações) | abertos em 29/12/2026 |
| Testar o Binder e o Colab a partir do portal publicado | não verificados (a primeira montagem do Binder demora) |
| Notas de aula dos 16 tópicos | não iniciadas (pastas `aulas/*/t*/notas-de-aula/` vazias) |
| 8 laboratórios | construtor de modelos, forma padrão, metas, dualidade, jogos, relaxação e arredondamento, cortes de Gomory, simplex para redes (o cálculo de Gomory já está no núcleo) |
| Deck-síntese (1 slide por tópico) | não iniciado |
| Projetos (`OTL-P01` a `P03`), avaliações, exercícios de nível 1 | não iniciados |
| Modelos de Beamer, notebook e exercício em `templates/` | não iniciados |
| Dados públicos (`dados/publicos/`) | nenhum incluído |
| Decisão sobre o MRP do Cap. 1 | o deck usa os dados do livro; o repositório usa a instância autoral `mrp_didatico`. Manter assim ou trocar os números do deck |
| Termos de licença do material | `LICENSE-CONTEUDO.md` propõe CC BY-NC-SA 4.0; confirmar com a instituição antes de tornar público |

## 11. Limitações da verificação bibliográfica

Detalhes em [verificacao-bibliografica.md](verificacao-bibliografica.md). Resumo:

- **Conferido contra o PDF** (edição eletrônica de 2011, © 2007): numeração das seções dos Caps. 1 a 4; páginas dos 16 tópicos (13 faixas corrigidas nesta fase, como a do T08, que deixava de fora o método do M-grande na p. 103) e do exemplo MRP; existência e cobertura dos 77 exercícios citados; amostra de 12 enunciados; subseções de cada algoritmo; terminologia e notação ($\hat{c}$, $y$, $\hat{\varepsilon}$).
- **Diferenças registradas**: "preço-sombra" e "potencial nodal" não são termos do livro (correspondências em [notacao.md](notacao.md)); regra de Bland e ciclagem são complementares ao livro.
- **Não conferido**: o texto dos slides frase a frase contra o livro; os 65 enunciados fora da amostra; figuras, tabelas e numeração de exemplos; outras tiragens.
