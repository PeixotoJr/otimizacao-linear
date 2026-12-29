# Verificação bibliográfica

Conferência das referências ao livro-base feita na Fase 5 (29/12/2026), contra o PDF da edição usada pelo professor. Nenhum trecho do livro foi copiado para o repositório; os resultados ficam em [`livro-base-referencias.json`](livro-base-referencias.json) (números de seção, páginas e contagens) e são protegidos por `tests/validacao/test_bibliografia.py`.

## Edição

| Item | Encontrado no livro |
|---|---|
| Título (capa) | *Pesquisa Operacional* — para cursos de engenharia |
| Autores | Marcos Arenales, Vinícius Armentano, Reinaldo Morabito, Horacio Yanasse |
| Ficha catalográfica | Rio de Janeiro: Elsevier: ABEPRO, **2011**, recurso eletrônico (Coleção ABEPRO-Campus), ISBN 978-85-352-5193-7 |
| *Copyright* | © 2007, Elsevier Editora Ltda. (edição impressa) |

A citação do repositório (Elsevier: ABEPRO, 2011) corresponde à edição eletrônica. Em outras tiragens, as páginas podem diferir.

## O que foi conferido

| Verificação | Método | Resultado |
|---|---|---|
| Divisão em Caps. 1 a 4 e numeração das seções | sumário do PDF | confere com os 16 tópicos; Caps. 5 a 7 fora da disciplina, como previsto |
| Páginas de cada tópico | início de cada seção no sumário e, nas páginas de transição, leitura do texto: a faixa termina na página em que a seção seguinte começa, se ela ainda contém texto da anterior; a abertura de uma seção (ex.: 2.6, p. 66) vai com sua primeira subseção | **13 de 16 faixas corrigidas**: a regra anterior ("página anterior ao início da seção seguinte") cortava o fim das seções. O caso mais relevante é o T08: o método do M-grande está na p. 103, fora da faixa antiga (pp. 99–102). A p. 14 está em branco, o que mantém o T01 em pp. 1–13 |
| Exemplo MRP (Seção 1.3) | início das Seções 1.3 e 1.4 | pp. 5–11 (antes: 5–12) |
| Exercícios citados pelo número | contagem de "Exercício N.M" nas Seções 2.12, 3.13 e 4.4 | 33 + 31 + 13 = 77 exercícios; todos atribuídos a exatamente um tópico; nenhum número inexistente |
| Tema dos exercícios atribuídos | leitura do início de 12 enunciados (2.18, 2.20, 2.24, 2.27, 2.31, 2.32, 3.25, 3.28, 3.31, 4.1, 4.5, 4.7) | coerente com o tópico atribuído |
| Subseções dos algoritmos | busca dos termos por página | *branch-and-bound* 3.9.1; Gomory 3.9.2; Dijkstra e Ford 4.2.1; Kruskal 4.2.3; fluxo máximo e corte mínimo 4.2.4; simplex para redes 4.3. Os laboratórios passaram a citar a subseção |
| Terminologia | contagem de ocorrências no texto | "factível" (320) e "infactível" (30) predominam sobre "viável" (6) e "inviável" (2); "partição básica", "vetor multiplicador simplex", "custo(s) relativo(s)", "direção simplex", "estratégia simplex", "método das duas fases" e "método do M-grande" aparecem como usados no repositório |
| Notação | definições do Cap. 2 | $\hat{c}_{N_j} = c_{N_j} - \lambda^T a_{N_j}$ (Definição 2.7), $y = B^{-1}a_{N_k}$ (Definição 2.9) e $\hat{\varepsilon} = \min\{\hat{x}_{B_i}/y_i\}$ conferem com [`notacao.md`](notacao.md) |

## Diferenças de terminologia registradas

- **Preço-sombra**: o livro não usa o termo. Na Seção 2.10.3, interpreta o componente $\lambda_i$ do vetor multiplicador simplex como o preço de uma unidade do recurso $i$. O repositório mantém "preço-sombra" (*shadow price*) por ser o termo consagrado, com a correspondência registrada em [`notacao.md`](notacao.md).
- **Potencial nodal**: na Seção 4.3, o livro fala em multiplicadores simplex dos nós. O repositório usa "potencial nodal", também com a correspondência registrada.
- **Regra de Bland e ciclagem**: não aparecem no Cap. 2 ("ciclagem" ocorre uma única vez, em outro contexto). O material sobre ciclagem e a regra de Bland (T07, T08, laboratório `fase-i-degeneracao`) é **complementar** ao livro.

## O que não foi conferido

- O conteúdo matemático dos slides e das notas, frase a frase, contra o texto do livro: os números dos slides são conferidos contra o código (`tests/reprodutibilidade/`), não contra o livro.
- Os enunciados dos 65 exercícios fora da amostra: as faixas foram atribuídas na Fase 1 pela leitura dos enunciados, e nesta fase só se confirmou a existência e a cobertura de todos os números.
- Figuras, tabelas e numeração de exemplos do livro: o repositório não os cita individualmente, exceto o exemplo da Seção 1.3.
- Outras tiragens ou edições.

## Como refazer

Com o PDF do livro fora do repositório (nunca o versione), extraia o texto com `pdftotext -layout`. O deslocamento entre a página impressa e a página do PDF nesta edição é de 18 páginas. Compare com `livro-base-referencias.json` e rode `pytest tests/validacao/test_bibliografia.py`.
