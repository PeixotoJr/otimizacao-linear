# E05 — Mochila por *branch-and-bound*

| Campo | Valor |
|---|---|
| Tópico | [OTL-T15](../../aulas/parte-3-otimizacao-inteira/t15-branch-and-bound-cortes/README.md) |
| Nível | 3 — resolução algorítmica |
| Origem | Atividade proposta no slide "Roteiro de estudo" do Cap. 3 (material autoral) |
| Gabarito | [`gabaritos/E05-mochila-branch-and-bound.md`](../gabaritos/E05-mochila-branch-and-bound.md) |

**Objetivo de aprendizagem:** **Executar** o método *branch-and-bound* à mão, registrando ramificações, limitantes e podas.

**Dados:** [`mochila_5itens.json`](../../dados/didaticos/mochila_5itens.json).

## Enunciado

Resolva a mochila binária de 5 itens do Cap. 3 por *branch-and-bound*, usando a relaxação linear em cada nó. Regras: busca em profundidade, ramo $x_j \le 0$ primeiro, ramificar na variável fracionária.

1. Desenhe a árvore com $x$ e $z$ de cada nó e o motivo de cada poda.
2. Compare o ótimo com o obtido pelo PuLP no T14.

## Entrega

Árvore de enumeração e conclusão.
