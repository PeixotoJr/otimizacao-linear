# Como contribuir

Contribuições de estudantes, monitores e colaboradores são bem-vindas: correções de erros conceituais ou de cálculo, novos exercícios, instâncias, notebooks e melhorias nos laboratórios.

## Antes de começar

1. Leia o [Código de Conduta](CODE_OF_CONDUCT.md) e os [direitos sobre o conteúdo](LICENSE-CONTEUDO.md).
2. Procure uma *issue* existente ou abra uma nova usando os modelos disponíveis.
3. Faça um *fork*, crie um *branch* descritivo (`corrige-t11-faixa-sensibilidade`, `novo-exercicio-t02-mistura`) e abra um *pull request* para `main`.

## Ambiente

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .                 # instala o pacote otimizacao em modo editável
ruff check .                     # estilo
pytest                           # testes
```

## Padrões de código

- Python 3.11 ou superior; PEP 8 verificado com `ruff` (configuração em `pyproject.toml`, linhas de até 99 caracteres).
- **Notebooks são gerados a partir dos scripts.** Edite `python/topicos/tNN/exemplo.py` (células `# %%` e `# %% [markdown]`) e rode `python scripts/gerar_notebooks.py`; o teste `tests/notebooks/` falha se o notebook estiver desatualizado. Não edite o `.ipynb` diretamente nem versione saídas de células.
- Ao mudar a saída de um exemplo, atualize o bloco "Saída esperada" do `README.md` do exemplo (conferido por `tests/reprodutibilidade/test_saidas_exemplos.py`).
- Nomes de variáveis e docstrings em **português**, coerentes com o problema (`lucro`, `demanda`, `capacidade`).
- Notação matemática do livro nos nomes quando fizer sentido (`B`, `N`, `x_B`, `lam`, `c_rel`); o `ruff` está configurado para aceitar maiúsculas em variáveis locais.
- Sementes fixas em toda geração aleatória: `rng = np.random.default_rng(semente)`.
- Nenhum caminho absoluto: leia dados de `dados/` por caminhos relativos ou por `otimizacao.dados`.
- Verifique sempre o *status* da solução (ótimo, infactível, ilimitado) antes de imprimir resultados.
- PuLP fixado em 2.9.x com a API clássica (`LpProblem`, `LpVariable`, `lpSum`).

## Padrões de notação

Siga [`docs/notacao.md`](docs/notacao.md) e a terminologia do livro-base: **factível/infactível**, partição básica, vetor multiplicador simplex ($\lambda$), custo relativo ($\hat{c}_{N_j}$), direção simplex ($y$). Ao ler variáveis duais em *solvers*, consulte [`docs/convencoes-de-sinal.md`](docs/convencoes-de-sinal.md).

## Números em slides e notas

**Todo número de solução apresentado em slide, nota ou exercício resolvido deve sair da execução de código versionado** e estar coberto por um teste em `tests/reprodutibilidade/`. Não digite resultados à mão. Números dos slides: `test_numeros_slides.py`; gabaritos: `test_gabaritos.py` (a partir de `exercicios/gabaritos/calcular_gabaritos.py`).

## Documentação de instâncias

Cada instância em `dados/didaticos/` deve ter, no `dados/README.md`:

- nome do arquivo e tópico(s) que a usam;
- descrição do problema e unidades de cada coluna;
- origem (criada para o curso, gerada com semente X, ou fonte pública com data de coleta e licença);
- solução de referência e o teste que a verifica.

Dados do livro-base **não** são versionados (ver `dados/livro/README.md`).

## Exercícios

- Indique tópico (`OTL-Tnn`), nível (1 a 4) e objetivo de aprendizagem.
- Exercícios do livro são citados apenas pelo número; não transcreva enunciados.
- Gabaritos ficam em `exercicios/gabaritos/`.

## Laboratórios e portal

- **Laboratórios** (`laboratorios/`): JavaScript moderno (módulos ES), sem dependências em tempo de execução, verificado com ESLint (`cd laboratorios && npm ci && npm run lint`). Todo cálculo fica em `js/nucleo/` e precisa de teste contra valores gerados em Python: acrescente o caso em `scripts/gerar_referencias_labs.py`, regenere `laboratorios/testes/referencias.json` e compare em `laboratorios/testes/nucleo.test.js`. Nunca escreva à mão um número de referência.
- Novo laboratório: parta de `templates/laboratorios/modelo.html` e mude a situação em `laboratorios/modulos.json` para `"pronto"` (o teste exige `index.html` e `lab.js`).
- Instâncias dos laboratórios vêm de `dados/didaticos/` (mesma fonte do Python), não de cópias dentro do JavaScript.
- **Portal**: não edite HTML em `_site/`; ele é gerado por `python scripts/construir_site.py` a partir dos README. Para mudar uma página de tópico, edite o README do tópico. Rode `pytest tests/validacao` antes do *pull request*.
- Acessibilidade: textos alternativos em imagens, `title` em figuras SVG, controles acessíveis por teclado e contraste mínimo de 4,5:1 (as cores da paleta estão em `laboratorios/css/base.css`).

## Integração contínua

Todo *pull request* roda os workflows de `.github/workflows/` (ver [docs/publicacao.md](docs/publicacao.md)). Antes de abrir o PR, rode localmente `bash scripts/validar-projeto.sh`; ele inclui o `actionlint` se estiver instalado (`pip install actionlint-py shellcheck-py`). Mudanças em `slides/` também precisam passar por `bash scripts/compilar-beamer.sh --estrito` (sem Overfull `\vbox` e sem citação indefinida).

## Mensagens de *commit*

Use o imperativo e indique o tópico: `T11: corrige faixa de validade de b2`, `dados: adiciona instância transporte_3x4`.

## Pull requests

Preencha o modelo: alterações, testes executados, tópicos afetados e confirmação de que os números dos slides foram regenerados a partir do código.
