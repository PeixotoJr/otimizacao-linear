# Slides

Decks Beamer no template institucional UNIFOR. **Um deck por capítulo é a fonte única** dos slides; o README de cada tópico em `aulas/` aponta para o deck e para as páginas correspondentes.

| Pasta | Conteúdo | Tópicos | Páginas | Situação |
|---|---|---|---|---|
| `cap01/` | Introdução à PO | OTL-T01 | 34 | migrado |
| `cap02/` | Otimização linear | OTL-T02 a OTL-T13 | 53 | migrado |
| `cap03/` | Otimização discreta | OTL-T14 e OTL-T15 | 39 | migrado |
| `cap04/` | Otimização em redes | OTL-T16 | 27 | migrado |
| `deck-sintese/` | 1 slide por tópico | todos | — | em desenvolvimento |
| `libs/` | `unifor_format.cls`, `preamble.tex`, `code_style.tex`, logos, `referencias_po.bib` | — | — | migrado |

Compilação: `bash scripts/compilar-beamer.sh` (requer `pdflatex` e `biber`; compila a partir de `slides/`, onde fica `libs/`). Os PDFs não são versionados.

## Ajustes feitos na migração (Fase 2)

- Bibliografia: os decks usavam `\bibliography{lib}` e um `.bib` local; agora todos usam `\addbibresource{libs/referencias_po.bib}`.
- Sumário em duas colunas explícitas (`\tableofcontents[sections=...]`), sem estouro vertical.
- Pequenos ajustes de diagramação (título do Cap. 1, fórmula e tabela do Cap. 3, bloco de código do Cap. 1). Resultado: **nenhum *Overfull \vbox*** nos quatro decks; restam apenas *Overfull \hbox* de até 3,6 pt, imperceptíveis.
- Conteúdo matemático e números inalterados. Os números são conferidos contra o código por `tests/reprodutibilidade/test_numeros_slides.py`.

## Dados do livro no Cap. 1

O exemplo MRP do Cap. 1 usa os dados da Seção 1.3 do livro-base. Eles não estão no repositório; ver [`dados/livro/README.md`](../dados/livro/README.md).

As marcas e o template UNIFOR são de uso institucional e não estão sob as licenças abertas do repositório.
