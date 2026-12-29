# E06 — PCV com cortes de subrota iterativos

| Campo | Valor |
|---|---|
| Tópico | [OTL-T14](../../aulas/parte-3-otimizacao-inteira/t14-modelagem-inteira/README.md) |
| Nível | 4 — aplicação computacional |
| Origem | Atividade proposta no slide "Roteiro de estudo" do Cap. 3 (material autoral) |
| Gabarito | [`gabaritos/E06-pcv-cortes-subrota.md`](../gabaritos/E06-pcv-cortes-subrota.md) |

**Objetivo de aprendizagem:** **Implementar** um procedimento de geração de restrições para o problema do caixeiro-viajante.

**Dados:** [`pcv_5cidades.json`](../../dados/didaticos/pcv_5cidades.json).

## Enunciado

1. Resolva a designação ($\sum_j x_{ij}=1$, $\sum_i x_{ij}=1$, $x$ binário) para as 5 cidades.
2. Enquanto houver subrotas, acrescente para a menor delas, com conjunto $S$, o corte $\sum_{i,j\in S} x_{ij} \le |S|-1$ e resolva de novo.
3. Registre custo e subrotas de cada iteração e a rota final.

## Entrega

Script e tabela de iterações.
