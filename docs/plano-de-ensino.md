# Plano de ensino

| Item | Descrição |
|---|---|
| Disciplina | Otimização Linear |
| Instituição | Universidade de Fortaleza (UNIFOR) |
| Docente | Prof. Me. Júlio Peixoto (julio.peixoto@unifor.br) |
| Público | Graduação em Engenharia (Produção, Elétrica, Computação, Civil), Administração e áreas correlatas |
| Carga horária e período | Conforme o Projeto Pedagógico do Curso (PPC) |
| Livro-base | Arenales et al. (2011), *Pesquisa Operacional para Cursos de Engenharia*, Capítulos 1 a 4 |

## Ementa

Introdução à Pesquisa Operacional e ao processo de modelagem. Modelagem de problemas de otimização linear. Hipóteses de linearidade e forma padrão. Resolução gráfica. Soluções básicas e método simplex (revisado e em tabelas). Determinação de solução básica factível inicial. Programação de metas. Dualidade, análise de sensibilidade e método dual simplex. Otimização linear em teoria de jogos. Otimização linear inteira: modelagem com variáveis binárias, problemas clássicos, *branch-and-bound* e planos de corte. Otimização em redes: caminhos, árvores, fluxos e método simplex para redes. Resolução computacional em Python.

## Conteúdo programático

| Parte | Tópicos | Capítulo |
|---|---|---|
| 1 — Fundamentos | OTL-T01 | 1 |
| 2 — Otimização linear | OTL-T02 a OTL-T13 | 2 |
| 3 — Otimização inteira | OTL-T14 e OTL-T15 | 3 |
| 4 — Otimização em redes | OTL-T16 | 4 |

Descrição de cada tópico em [`aulas/README.md`](../aulas/README.md).

## Cronograma proposto

Proposta para um semestre de 20 semanas com um encontro semanal. Ajuste ao calendário acadêmico e à carga horária do PPC.

| Semana | Tópico | Atividade |
|---|---|---|
| 1 | OTL-T01 | Apresentação da disciplina; introdução à PO e modelagem |
| 2 | OTL-T02 | Modelagem: mistura, transporte, produção |
| 3 | OTL-T02 | Modelagem: corte, ajuste de curvas, problemas lineares por partes; laboratório de modelagem |
| 4 | OTL-T03, OTL-T04 | Forma padrão; resolução gráfica |
| 5 | OTL-T05 | Soluções básicas |
| 6 | OTL-T06 | Algoritmo simplex revisado |
| 7 | OTL-T07, OTL-T08 | Simplex em tabelas; duas fases e M-grande |
| 8 | — | **AV1** |
| 9 | OTL-T09 | Programação de metas |
| 10 | OTL-T10 | Dualidade |
| 11 | OTL-T11 | Análise de sensibilidade |
| 12 | OTL-T12, OTL-T13 | Dual simplex e reotimização; teoria de jogos |
| 13 | OTL-T14 | Modelagem inteira com variáveis binárias |
| 14 | OTL-T14 | Problemas clássicos e formulações alternativas |
| 15 | — | **AV2** |
| 16 | OTL-T15 | *Branch-and-bound* e cortes de Gomory |
| 17 | OTL-T16 | Caminhos mínimos, caminho crítico, árvore geradora mínima |
| 18 | OTL-T16 | Fluxos e simplex para redes |
| 19 | — | Apresentação do projeto integrador |
| 20 | — | **AV3** |

## Metodologia

Aulas expositivas dialogadas, resolução de problemas, laboratórios computacionais e projeto integrador. Detalhes em [`metodologia.md`](metodologia.md).

## Avaliação

Segue as normas acadêmicas da UNIFOR:

- frequência mínima de **75%** da carga horária;
- três avaliações (AV1, AV2, AV3), com média

$$\mu = \frac{\frac{AV1 + AV2}{2} + AV3}{2} = 0{,}25\,AV1 + 0{,}25\,AV2 + 0{,}50\,AV3.$$

Proposta de composição (a definir pelo docente a cada semestre):

| Avaliação | Conteúdo | Instrumentos |
|---|---|---|
| AV1 | OTL-T01 a OTL-T08 | listas, laboratório e prova |
| AV2 | OTL-T09 a OTL-T14 | listas, laboratório e prova |
| AV3 | Todo o conteúdo | projeto integrador e prova escrita |

Rubricas em `avaliacoes/rubricas/` (em desenvolvimento).

## Bibliografia

Ver [`referencias.md`](referencias.md).
