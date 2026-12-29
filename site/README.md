# Portal web

O portal é **gerado** a partir do conteúdo do repositório; não há páginas escritas à mão para os tópicos.

```bash
python scripts/construir_site.py          # gera _site/ (não versionado) e laboratorios/index.html
python -m http.server 8000 -d _site       # abra http://localhost:8000
```

| Arquivo | Papel |
|---|---|
| [`config.json`](config.json) | `repositorio` (ex.: `"usuario/otimizacao-linear"`): deixe `null` até publicar no GitHub. Quando preenchido, ativa links para o GitHub, o Google Colab e o Binder |
| `css/portal.css` | estilos do portal (complementa `laboratorios/css/base.css`, que tem a paleta UNIFOR) |
| `js/portal.js` | menu em telas estreitas e equações com KaTeX |
| `assets/` | símbolo e marca UNIFOR (uso institucional) recortados da marca RGB-01 |

## O que o gerador faz

- **Áreas** (11): Início, Plano de ensino, Conteúdo programático, Aulas, Códigos em Python, Instâncias e bases de dados, Laboratórios, Exercícios, Projetos, Avaliações e Referências.
- **Tópicos**: uma página por tópico (`aulas/tNN.html`) a partir de `aulas/**/tNN-*/README.md`, com um quadro de recursos: PDF do deck (se compilado), notebook e script para baixar, laboratório e, com `repositorio` configurado, Colab e Binder.
- **Cópias publicadas**: laboratórios, instâncias de `dados/didaticos/`, scripts e notebooks dos exemplos, PDFs dos slides (se existirem).
- **Links**: cada link relativo dos README é reescrito para a página ou o arquivo publicado. Se o destino não é publicado (ex.: um `.tex`), vira link para o GitHub quando `repositorio` está configurado; senão, o texto fica sem link. O portal não tem links quebrados (`tests/validacao/test_site.py`).

## Verificações

| Teste | O que confere |
|---|---|
| `tests/validacao/test_site.py` | 11 áreas e 16 tópicos; todo `href`/`src` local existe; nenhum link para GitHub/Colab/Binder sem repositório configurado; `lang`, título, um `h1`, `alt` e link para pular ao conteúdo em todas as páginas; contraste da paleta ≥ 4,5:1 (WCAG 2.1 AA) |
| `tests/validacao/test_navegador.py` | (opcional, Playwright) todas as páginas sem erro de JavaScript ou recurso ausente; cada laboratório executado até o fim |

Publicação no GitHub Pages: Fase 4. Ainda não há URL pública.
