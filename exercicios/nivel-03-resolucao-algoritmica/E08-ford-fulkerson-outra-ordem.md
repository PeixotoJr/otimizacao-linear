# E08 — Ford-Fulkerson com outra ordem de caminhos

| Campo | Valor |
|---|---|
| Tópico | [OTL-T16](../../aulas/parte-4-redes/t16-otimizacao-redes/README.md) |
| Nível | 3 — resolução algorítmica |
| Origem | Atividade proposta no slide "Roteiro de estudo" do Cap. 4 (material autoral) |
| Gabarito | [`gabaritos/E08-ford-fulkerson-outra-ordem.md`](../gabaritos/E08-ford-fulkerson-outra-ordem.md) |

**Objetivo de aprendizagem:** **Executar** Ford-Fulkerson e **verificar** que o valor do fluxo máximo não depende da ordem dos caminhos aumentantes.

**Dados:** [`rede_fluxo_maximo.json`](../../dados/didaticos/rede_fluxo_maximo.json).

## Enunciado

1. Resolva o fluxo máximo de $s$ a $t$ começando pelo caminho $s$–$b$–$d$–$t$.
2. Resolva de novo com busca em largura (caminhos com menos arcos primeiro).
3. Compare os valores finais e o corte mínimo obtido.

## Entrega

Sequência de caminhos aumentantes, valor e corte mínimo.
