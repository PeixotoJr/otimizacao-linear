# Metodologia

## Progressão pedagógica

Cada tópico segue a sequência:

**Problema de decisão → Intuição → Formulação matemática → Variáveis, objetivo e restrições → Método de solução → Interpretação da solução → Sensibilidade → Aplicação.**

A Pesquisa Operacional é apresentada como abordagem científica para apoiar decisões, e não apenas como um conjunto de algoritmos.

## Integração dos materiais

| Etapa | Material |
|---|---|
| Teoria | Slides (`slides/`) e notas de aula (`aulas/.../notas-de-aula/`) |
| Modelo | Formulação nos slides e no README do tópico |
| Dados | Instâncias documentadas em `dados/` |
| Resolução | Exemplo `.py` e notebook `.ipynb` em `python/topicos/` |
| Experimentação | Laboratório interativo em `laboratorios/modulos/` |
| Fixação | Exercícios em 4 níveis em `exercicios/` |
| Avaliação | Listas, quizzes, provas-modelo e projetos |

## Estratégias de ensino

- **Aulas expositivas dialogadas**, com um foco por slide e exemplos resolvidos passo a passo.
- **Exemplo-guia**: o problema de produção de inversores atravessa resolução gráfica, simplex, dualidade e sensibilidade, para que o aluno compare métodos sobre o mesmo problema.
- **Resolução à mão e com *software***: o aluno executa iterações à mão e confirma o resultado com um *solver*; divergências são discutidas.
- **Laboratórios interativos**: manipulação de parâmetros para observar a geometria e o comportamento dos algoritmos.
- **Aprendizagem baseada em problemas**: projetos com dados de contextos de engenharia e gestão.

## Níveis dos exercícios

| Nível | Pasta | Foco |
|---|---|---|
| 1 | `nivel-01-compreensao` | conceitos e definições |
| 2 | `nivel-02-modelagem` | formulação de modelos |
| 3 | `nivel-03-resolucao-algoritmica` | execução de algoritmos à mão |
| 4 | `nivel-04-aplicacao-computacional` | resolução e análise com Python |

## Reprodutibilidade

Todo número apresentado em slides, notas e gabaritos é gerado por código versionado e verificado por testes automatizados (`tests/reprodutibilidade/`).
