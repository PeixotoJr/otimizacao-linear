# Instâncias e bases de dados

| Pasta | Conteúdo | Direitos |
|---|---|---|
| `didaticos/` | instâncias criadas para o curso (JSON) | CC BY-NC-SA 4.0 |
| `livro/` | **somente referências** aos dados do livro-base; arquivos locais do aluno são ignorados pelo Git | não distribuídos |
| `publicos/` | dados públicos (ANP, ONS, IBGE etc.) | licença da fonte (nenhum ainda) |

## Leitura

```python
from otimizacao.dados import carregar, listar
listar()                      # nomes disponíveis em dados/didaticos/
d = carregar("inversores")    # dicionário com descricao, origem, topicos, unidades e dados
```

Cada arquivo tem os campos `descricao`, `origem`, `topicos` e, quando há grandezas físicas ou monetárias, `unidades`. Os modelos lineares gerais (ex.: `inversores`, `fase_i_exemplo`, `bb_2variaveis`) seguem o formato lido por `ProblemaLinear.de_dict`: `sentido`, `variaveis`, `c` e uma lista de `restricoes` com `nome`, `coef`, `tipo` (`<=`, `>=`, `=`) e `rhs`.

## Dicionário de dados

Todas as instâncias foram extraídas dos slides na Fase 2 e são autorais (criadas para o curso). A solução de referência é a obtida pelo código; o teste indicado a reconfere a cada execução.

| Instância | Tópicos | Descrição | Unidades | Solução de referência | Teste |
|---|---|---|---|---|---|
| `inversores` | T03–T07, T10–T12 | exemplo-guia: 2 inversores, montagem, teste e placas; inclui `restricao_adicional` $x_1 \le 15$ | un./dia, R\$/dia, h/dia | $x^*=(20,20)$, $z^*=1400$, duais $(20,10,0)$; com $x_1\le 15$: $(15,25)$, $z=1350$ | `test_numeros_slides.py` |
| `mistura_racao` | T02 | ração de custo mínimo, 3 ingredientes, proteína mínima e fibra máxima | R\$/kg, kg/kg | custo 0,957 R\$/kg, $x \approx (0{,}496;\,0{,}258;\,0{,}246)$ | `test_numeros_slides.py` |
| `transporte_2x3` | T02, T16 | transporte balanceado, 2 fábricas e 3 centros | t, R\$/t | custo 630 | `test_numeros_slides.py`, `test_gabaritos.py` |
| `corte_bobinas` | T02, T11 | 3 padrões de corte de bobinas de 1 m | m, t | 214,81 t (P2 = 200, P3 = 14,81) | `test_numeros_slides.py` |
| `inversores_metas` | T09 | metas de lucro (≥ 1500) e de montagem com hora extra a $w$ R\$/h | R\$/dia, h | $w=15$: $(15,30)$, 5 h extras; $w=50$: $(20,20)$, falta 100 | `test_numeros_slides.py` |
| `fase_i_exemplo` | T08 | minimização com restrições $\ge$ para as duas fases | — | $x^*=(8/5,\,6/5)$, $f^*=14/5$ | `test_saidas_exemplos.py` |
| `jogo_2x3` | T13 | jogo de soma zero 2×3 | — | $p^*=(0{,}6;\,0{,}4)$, $v^*=1$, $q^*=(0{,}5;\,0{,}5;\,0)$ | `test_numeros_slides.py` |
| `mochila_5itens` | T14, T15 | mochila 0-1, 5 itens, capacidade 15 | kg, u.m. | 57 (itens 1, 2, 4); relaxação 59,25 | `test_numeros_slides.py`, `test_gabaritos.py` |
| `cobertura_ambulancias` | T14 | 5 bases candidatas, 6 bairros | — | bases B, C, E, custo 8 | `test_numeros_slides.py` |
| `pcv_5cidades` | T14 | caixeiro-viajante simétrico | km | rota 1-3-2-5-4-1, 32 km | `test_numeros_slides.py`, `test_gabaritos.py` |
| `localizacao_3x5` | T14 | localização não capacitada, 3 locais, 5 clientes | — | relaxação fraca 33,8; forte 47; inteira 47 | `test_numeros_slides.py` |
| `mrp_didatico` | T01, T14 | MRP com 2 itens, 4 semanas, capacidade 90 h (mesma estrutura da Seção 1.3, dados autorais) | un., R\$, h | lote a lote 6240; sem capacidade 4140; com capacidade 5100 | `test_saidas_exemplos.py`, `test_gabaritos.py` |
| `bb_2variaveis` | T14, T15 | inteiro com 2 variáveis para *branch-and-bound* | — | $x^*=(3,2)$, $z^*=23$, 5 nós; relaxação 23,75 | `test_numeros_slides.py` |
| `gomory_2variaveis` | T15 | inteiro com 2 variáveis para corte de Gomory | — | corte $x_2 \le 1$ | `test_saidas_exemplos.py` |
| `rede_dijkstra_6nos` | T16 | rede orientada, 6 nós | — | caminho 1-3-2-4-5-6, comprimento 13 | `test_numeros_slides.py`, `test_gabaritos.py` |
| `rede_ford_4nos` | T16 | rede com arco negativo (Dijkstra falha, Ford acerta) | — | $d = \{1:0,\,2:2,\,3:5,\,4:5\}$ | `test_saidas_exemplos.py` |
| `projeto_cpm` | T16 | projeto com 6 atividades | semanas | duração 12, caminho crítico A-C-E-F | `test_saidas_exemplos.py` |
| `rede_kruskal_6nos` | T16 | grafo não orientado, 6 nós | — | árvore geradora mínima de custo 18 | `test_numeros_slides.py` |
| `rede_fluxo_maximo` | T16 | fluxo máximo de $s$ a $t$; inclui a ordem de caminhos da aula | — | fluxo 15, corte $S=\{s,a,b,d\}$ | `test_numeros_slides.py`, `test_gabaritos.py` |
| `rede_simplex_4nos` | T16 | fluxo de custo mínimo para o simplex para redes, com árvore inicial | — | custo inicial 24, ótimo 20 | `test_numeros_slides.py` |

Os testes estão em `tests/reprodutibilidade/`. Formato: JSON UTF-8; para tabelas simples, CSV com cabeçalho em português e unidades no nome da coluna (ex.: `custo_rs_por_t`), separador vírgula e decimal ponto.

## Dados do livro-base

Ver [`livro/README.md`](livro/README.md). O único caso é o exemplo MRP da Seção 1.3, que o deck do Cap. 1 usa; o repositório traz a instância autoral `mrp_didatico` em seu lugar.
