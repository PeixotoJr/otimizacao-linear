# Laboratórios interativos

Laboratórios em HTML, CSS e JavaScript puro (sem dependências em tempo de execução). Os cálculos são feitos de verdade no navegador por um núcleo compartilhado, validado contra o pacote Python `otimizacao`, o HiGHS (SciPy) e o NetworkX.

Cada laboratório tem: explicação do conceito, entrada de dados, execução passo a passo com controle de velocidade e reinício (atalhos: → avança, ← volta, Home reinicia), explicação do resultado, equações (KaTeX) e a relação com o tópico, o notebook Python e a seção do livro.

## Como abrir

Os módulos JavaScript não carregam com `file://`. Sirva a raiz do repositório por HTTP:

```bash
python -m http.server 8000
# abra http://localhost:8000/laboratorios/index.html
```

ou gere o portal (`python scripts/construir_site.py`), que inclui os laboratórios.

## Módulos

| Módulo | Tópico | Conteúdo | Situação |
|---|---|---|---|
| [`resolucao-grafica`](modulos/resolucao-grafica/index.html) | T04 | região factível, gradiente e curva de nível arrastáveis, restrições arrastáveis, ótimos múltiplos, ilimitado, infactível | pronto |
| [`solucoes-basicas`](modulos/solucoes-basicas/index.html) | T05 | enumeração das partições básicas e correspondência base ↔ vértice | pronto |
| [`simplex-revisado`](modulos/simplex-revisado/index.html) | T06 | $\hat{x}_B$, $\lambda$, $\hat{c}_N$, $y$, $\hat{\varepsilon}$ por iteração, caminho sobre a região | pronto |
| [`simplex-tabelas`](modulos/simplex-tabelas/index.html) | T07 | pivoteamento automático (Dantzig, Bland) ou escolhido pelo aluno, com validação da escolha | pronto |
| [`fase-i-degeneracao`](modulos/fase-i-degeneracao/index.html) | T08 | duas fases (≥, =, $b<0$, infactível) e ciclagem no exemplo de Beale, com e sem Bland | pronto |
| [`sensibilidade`](modulos/sensibilidade/index.html) | T11 | controles deslizantes para $b$ e $c$, preços-sombra, faixas de validade, troca de base | pronto |
| [`dual-simplex`](modulos/dual-simplex/index.html) | T12 | nova restrição na tabela ótima e reotimização | pronto |
| [`branch-and-bound`](modulos/branch-and-bound/index.html) | T15 | árvore com podas por infactibilidade, limitante e integralidade; região de cada nó | pronto |
| [`caminho-minimo`](modulos/caminho-minimo/index.html) | T16 | Dijkstra (rótulos permanentes) × Ford (correção de rótulos, arcos negativos) | pronto |
| [`fluxo-maximo`](modulos/fluxo-maximo/index.html) | T16 | Ford-Fulkerson, rede residual, ordem dos caminhos e corte mínimo | pronto |
| `construtor-modelos` | T02 | montar e resolver mistura, transporte, corte | em desenvolvimento |
| `forma-padrao` | T03 | folgas, excessos, variáveis livres | em desenvolvimento |
| `programacao-metas` | T09 | pesos e desvios | em desenvolvimento |
| `dualidade` | T10 | primal e dual lado a lado | em desenvolvimento |
| `jogos-soma-zero` | T13 | estratégias mistas | em desenvolvimento |
| `relaxacao-arredondamento` | T14 | relaxação × solução inteira | em desenvolvimento |
| `cortes-gomory` | T15 | corte sobre a região factível (o cálculo do corte já está no núcleo) | em desenvolvimento |
| `simplex-redes` | T16 | árvore geradora e potenciais | em desenvolvimento |

O catálogo oficial é [`modulos.json`](modulos.json): o índice [`index.html`](index.html), o portal e os testes são gerados ou conferidos a partir dele.

## Organização

| Pasta | Conteúdo |
|---|---|
| `js/nucleo/` | cálculo: `fracao.js` (racionais exatos, BigInt), `simplex.js` (tabelas, revisado, duas fases, dual simplex), `pl.js` (forma padrão), `sensibilidade.js`, `inteira.js` (*branch-and-bound*, Gomory), `geometria.js` (2D), `grafos.js` (Dijkstra, Ford, Kruskal, Ford-Fulkerson) |
| `js/ui/` | interface: reprodutor passo a passo, tabela simplex, desenho SVG, leitura de dados, KaTeX |
| `modulos/<id>/` | `index.html` e `lab.js` de cada laboratório |
| `css/` | `base.css` (paleta UNIFOR, compartilhada com o portal) e `lab.css` |
| `assets/vendor/katex/` | KaTeX 0.16.22 (licença MIT), embutido para funcionar sem acesso à internet |
| `testes/` | testes do núcleo (`node:test`) e `referencias.json` gerado em Python |

As instâncias dos laboratórios de redes são lidas de [`dados/didaticos/`](../dados/README.md), a mesma fonte usada pelos códigos Python.

## Validação

```bash
python scripts/gerar_referencias_labs.py     # regenera testes/referencias.json a partir do Python
cd laboratorios && npm ci && npm test        # núcleo JS × referências (node:test)
npm run lint                                 # ESLint
```

`referencias.json` contém, gerados pelo pacote Python: as tabelas simplex (Dantzig e Bland) e o simplex revisado do exemplo-guia, as soluções básicas, o dual simplex com $x_1 \le 15$, o exemplo de ciclagem de Beale, as duas fases, 50 PLs aleatórios resolvidos pelo HiGHS (ótimos, infactíveis e ilimitados), as faixas de sensibilidade de 13 problemas, a árvore de *branch-and-bound* dos slides, a mochila e 15 PLIs aleatórios, o corte de Gomory, Dijkstra, Ford, Kruskal e Ford-Fulkerson. Os testes pytest `tests/laboratorios/` executam tudo isso, e `tests/validacao/test_navegador.py` executa cada laboratório até o fim num navegador real (opcional: requer Playwright).

## Como acrescentar um laboratório

1. Implemente o cálculo em `js/nucleo/` (se ainda não existir) e acrescente casos a `scripts/gerar_referencias_labs.py` e a `testes/nucleo.test.js`.
2. Copie [`templates/laboratorios/modelo.html`](../templates/laboratorios/modelo.html) para `modulos/<id>/index.html` e escreva `modulos/<id>/lab.js` usando `js/ui/reprodutor.js`.
3. Em `modulos.json`, mude a situação do módulo para `"pronto"`.
4. Rode `python scripts/construir_site.py` (atualiza `index.html` e o portal) e `pytest tests/validacao tests/laboratorios`.
