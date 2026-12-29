# E09 — Transporte como fluxo de custo mínimo (NetworkX)

| Campo | Valor |
|---|---|
| Tópico | [OTL-T16](../../aulas/parte-4-redes/t16-otimizacao-redes/README.md) |
| Nível | 4 — aplicação computacional |
| Origem | Atividade proposta no slide "Roteiro de estudo" do Cap. 4 (material autoral) |
| Gabarito | [`gabaritos/E09-transporte-min-cost-flow.md`](../gabaritos/E09-transporte-min-cost-flow.md) |

**Objetivo de aprendizagem:** **Modelar** o problema de transporte como fluxo de custo mínimo e **comparar** com a formulação linear.

**Dados:** [`transporte_2x3.json`](../../dados/didaticos/transporte_2x3.json).

## Enunciado

Modele o transporte do Cap. 2 como rede (fábricas com oferta, clientes com demanda) e resolva com `nx.min_cost_flow`. Compare custo e envios com a solução PuLP do E04. Como tratar uma oferta total maior que a demanda?

## Entrega

Script e comparação.
