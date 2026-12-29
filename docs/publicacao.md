# Publicação no GitHub e no GitHub Pages

Este guia registra como o repositório foi publicado e serve de roteiro para publicar uma cópia (outra conta, outro semestre).

> **Situação:** publicado em 29/12/2026 em [`PeixotoJr/otimizacao-linear`](https://github.com/PeixotoJr/otimizacao-linear) (público), com o GitHub Pages ativado (*Source: GitHub Actions*). Portal: <https://peixotojr.github.io/otimizacao-linear/>. `site/config.json` já aponta para o repositório e os notebooks têm a célula do Colab (passo 5 concluído).

Onde aparece `<dono>`, use o usuário ou a organização reais.

## 1. Antes do primeiro *commit*

```bash
bash scripts/validar-projeto.sh          # estilo, workflows, livro-base fora, testes
git init -b main
git status --ignored                      # confira o que será ignorado
```

Confira que **não** entram no Git: PDFs do livro-base (o script de validação falha se houver), `dados/livro/*.json`, `_site/`, `.venv/`, `laboratorios/node_modules/` e PDFs compilados dos slides. Tudo isso já está no `.gitignore`.

## 2. Criar o repositório

Verifique antes se já existe um repositório com o mesmo propósito na conta (para não duplicar). Depois, com o [GitHub CLI](https://cli.github.com/) autenticado (`gh auth login`):

```bash
git add .
git commit -m "Material da disciplina Otimização Linear (Fases 1 a 4)"
gh repo create <dono>/otimizacao-linear --public --source . --push \
  --description "Material didático, slides, códigos em Python, instâncias e laboratórios interativos da disciplina Otimização Linear, baseada em Arenales et al., Pesquisa Operacional para Cursos de Engenharia (2011)."
```

Use `--private` em vez de `--public` se a publicação aberta ainda não estiver autorizada (ver [LICENSE-CONTEUDO.md](../LICENSE-CONTEUDO.md)). O GitHub Pages em repositório privado depende do plano da conta.

## 3. Ativar o GitHub Pages

Em **Settings › Pages › Build and deployment**, escolha **Source: GitHub Actions**. Isso é feito uma vez, pela interface; o token padrão dos workflows não tem permissão para ativar o Pages.

## 4. Primeira execução dos workflows

O *push* da branch `main` dispara os quatro workflows (aba **Actions**):

| Workflow | Arquivo | O que faz |
|---|---|---|
| Validação Python | `test-python.yml` | Python 3.11 e 3.13: `ruff`, os 16 exemplos, os 16 notebooks (nbmake) e o pytest (unitários, algoritmos, reprodutibilidade, validação) |
| Compilação LaTeX | `build-beamer.yml` | TeX Live + biber; compila os decks em modo estrito (falha com erro, Overfull `\vbox` ou citação indefinida); PDFs como artefato `slides-pdf` |
| Validação dos laboratórios | `test-laboratorios.yml` | arquivos essenciais, ESLint, referências do Python atualizadas, núcleo JS × Python (`node:test`) e testes de interface no Chromium (todas as páginas, cada laboratório até o fim, tela de celular) |
| Publicação do portal | `deploy-pages.yml` | compila os slides, gera o portal com o repositório real, valida estrutura e links e publica no Pages |

A URL do portal aparece no job **publicar** (ambiente `github-pages`). Normalmente é `https://<dono>.github.io/otimizacao-linear/`, mas use a que o GitHub mostrar.

Se algum workflow falhar, o resumo do job e as anotações indicam o arquivo; os logs do LaTeX vão para o artefato `slides-logs`.

## 5. Depois da primeira publicação

1. Em [`site/config.json`](../site/config.json), preencha `"repositorio": "<dono>/otimizacao-linear"`.
2. Regenere os notebooks: `python scripts/gerar_notebooks.py`. Cada notebook ganha uma célula que, **só no Google Colab**, clona o repositório e instala o PuLP fixado; isso habilita o botão "abrir no Google Colab" do portal. (O Binder funciona desde a primeira publicação, porque monta o repositório inteiro; ele usa `requirements.txt` e `runtime.txt`.)
3. Atualize o README com a URL real do portal e, se quiser, os selos dos workflows:

   ```markdown
   [![Validação Python](https://github.com/<dono>/otimizacao-linear/actions/workflows/test-python.yml/badge.svg)](https://github.com/<dono>/otimizacao-linear/actions/workflows/test-python.yml)
   ```

4. *Commit* e *push*: os workflows rodam de novo e o portal é republicado.

## 6. Recomendações de configuração

- **Branch protegida** (`Settings › Branches`): exigir *pull request* e os *status checks* `Python 3.11`, `Python 3.13`, `compilar` e `laboratorios` antes do *merge* na `main`.
- **Dependabot** (`.github/dependabot.yml`): propõe mensalmente atualizações de ações, npm e pip. Atualizações *major* do PuLP são ignoradas porque a API mudou nas versões 3.x/4.x. Ao aceitar uma atualização de dependência Python, atualize `requirements.txt` e registre no CHANGELOG.
- **Versões das ações**: os workflows usam `actions/checkout@v5`, `setup-python@v6`, `setup-node@v5`, `upload-artifact@v4`, `configure-pages@v5`, `upload-pages-artifact@v4` e `deploy-pages@v4`. Elas não puderam ser conferidas no GitHub durante a preparação (sem acesso); na primeira execução, se alguma versão não existir ou estiver obsoleta, o Dependabot ou o próprio log do Actions apontará a correção.

## Como os workflows foram verificados sem GitHub

- `actionlint` (com `shellcheck`) e `yamllint` sobre `.github/`.
- Simulação local de cada workflow: os blocos `run:` foram executados numa cópia limpa (só arquivos não ignorados pelo Git), com ambiente virtual novo criado a partir do `requirements.txt` em Python 3.11 e 3.13 e as variáveis `GITHUB_ACTIONS` e `GITHUB_STEP_SUMMARY` definidas. Os pacotes `apt` listados foram conferidos com `dpkg -s` e o Chromium do Playwright foi substituído por um Chrome local.
- Não foram verificados: a execução real no GitHub Actions, o download do Chromium pelo Playwright, a instalação via `apt` num runner novo, o GitHub Pages, o Binder e o Colab.
