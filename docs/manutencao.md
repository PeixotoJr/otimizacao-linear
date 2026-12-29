# Manutenção do repositório

Guia de atualização. Regra geral: **todo número que aparece em slide, README, gabarito ou laboratório vem da execução do código** e é conferido por um teste. Depois de qualquer mudança, rode:

```bash
bash scripts/validar-projeto.sh                 # ruff, actionlint, livro-base fora, pytest
python scripts/construir_site.py                 # portal + laboratorios/index.html
python scripts/verificar_site.py                 # links e estrutura do portal
```

## Acrescentar ou alterar um tópico

Os 16 tópicos (`OTL-T01` a `OTL-T16`) seguem as seções do livro-base. Para um novo tópico (ex.: `OTL-T17`):

1. Crie `aulas/<parte>/t17-<nome>/README.md` com as seções obrigatórias (ementa, livro-base, objetivos, pré-requisitos, conceitos e equações, hipóteses, slides, códigos, instâncias, exercícios, laboratório, bibliografia). Use um README existente como modelo. A linha do livro-base segue o padrão `**Livro-base:** Arenales et al. (2011), Seção X.Y (pp. A–B).`
2. Acrescente a faixa de páginas em `docs/livro-base-referencias.json` (`faixas_dos_topicos`), **conferida no livro** (ver [verificacao-bibliografica.md](verificacao-bibliografica.md)); `tests/validacao/test_bibliografia.py` compara os dois.
3. Crie `python/topicos/t17/exemplo.py` com células `# %%` e o cabeçalho padrão (variável `AQUI` e `sys.path`); rode `python scripts/gerar_notebooks.py`.
4. Gere o README do exemplo com a saída real do script no bloco "Saída esperada" (conferido por `tests/reprodutibilidade/test_saidas_exemplos.py`).
5. Atualize a tabela de navegação do `README.md`, `aulas/README.md`, `docs/objetivos-aprendizagem.md` e, se o portal precisar, `PARTES` em `scripts/construir_site.py`. Os testes de estrutura esperam 16 tópicos: atualize `tests/validacao/test_estrutura.py`, `test_site.py` e `scripts/verificar_site.py` junto.

## Acrescentar slides

1. Edite ou crie o deck em `slides/capNN/` usando `slides/libs/` (template UNIFOR). Um deck por capítulo é a fonte única.
2. `bash scripts/compilar-beamer.sh --estrito`: zero Overfull `\vbox` e nenhuma citação indefinida.
3. Todo número calculado que entrar num slide precisa de um caso em `tests/reprodutibilidade/test_numeros_slides.py` com o trecho literal do `.tex` e o cálculo.
4. Atualize as páginas do deck citadas no README do tópico (seção "Slides").

## Acrescentar um exercício

1. Escolha o nível (`nivel-01` a `nivel-04`) e crie `exercicios/<nivel>/ENN-<nome>.md` (enunciado autoral; exercícios do livro **só pelo número**).
2. Se o gabarito tem números, implemente o cálculo em `exercicios/gabaritos/calcular_gabaritos.py` (função `eNN` e entrada em `EXERCICIOS`).
3. Crie `exercicios/gabaritos/ENN-<nome>.md` com a saída de `python exercicios/gabaritos/calcular_gabaritos.py ENN` no bloco `text`.
4. Liste-o em `exercicios/README.md` e no README do tópico (linha "Autorais").
5. `pytest tests/reprodutibilidade/test_gabaritos.py tests/validacao/test_arquivos.py`.

## Acrescentar uma instância de dados

1. Crie `dados/didaticos/<nome>.json` com `descricao`, `origem` (autoral ou fonte pública com data de coleta e licença), `topicos` e `unidades`. Dados do livro **não** entram (ver `dados/livro/README.md`).
2. Acrescente a linha no dicionário de `dados/README.md` com a solução de referência obtida pelo código e o teste que a confere.
3. Use a instância por `otimizacao.dados.carregar("<nome>")` (Python) ou `carregarInstancia("<nome>")` (laboratórios de redes). `tests/validacao/test_arquivos.py` falha se a instância não estiver documentada ou não for usada.

## Acrescentar um laboratório

1. Cálculo novo vai para `laboratorios/js/nucleo/`, com casos em `scripts/gerar_referencias_labs.py` (valores do Python, HiGHS ou NetworkX) e em `laboratorios/testes/nucleo.test.js`. Rode `python scripts/gerar_referencias_labs.py`.
2. Copie `templates/laboratorios/modelo.html` para `laboratorios/modulos/<id>/index.html` e escreva `lab.js` com `js/ui/reprodutor.js` (passo a passo, velocidade, reinício).
3. Em `laboratorios/modulos.json`, mude a situação para `"pronto"` e cite a subseção conferida do livro.
4. `python scripts/construir_site.py`, `cd laboratorios && npm test && npm run lint` e `pytest tests/validacao` (com `OTL_CHROME` ou Playwright para o teste no navegador).

## Atualizar dependências

- Python: altere `requirements.txt` (versões fixadas) e `pyproject.toml` (faixas); rode a suíte em 3.11 e 3.13. Não migre o PuLP para 3.x/4.x sem revisar todos os exemplos (API diferente).
- Laboratórios: `npm update --prefix laboratorios` e confira `npm test`/`npm run lint`. O KaTeX embutido (`laboratorios/assets/vendor/katex/`) é atualizado à mão, a partir do pacote npm, mantendo `LICENSE` e `VERSAO.txt`.
- Ações do GitHub: o Dependabot propõe atualizações mensais.

## Versões e semestres

Registre cada mudança relevante no [CHANGELOG](../CHANGELOG.md). Ao fechar um semestre letivo, crie a seção `AAAA.S` (ex.: `2027.1`), uma *tag* Git correspondente e atualize a versão em `CITATION.cff` (`version` e `date-released`), `pyproject.toml` e `python/otimizacao/__init__.py`.
