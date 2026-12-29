# E04 — Transporte e corte em PuLP: leitura de `pi` e `slack`

| Campo | Valor |
|---|---|
| Tópico | [OTL-T11](../../aulas/parte-2-otimizacao-linear/t11-sensibilidade/README.md) |
| Nível | 4 — aplicação computacional |
| Origem | Atividade proposta no slide "Roteiro de estudo" do Cap. 2 (material autoral) |
| Gabarito | [`gabaritos/E04-pulp-transporte-corte-duais.md`](../gabaritos/E04-pulp-transporte-corte-duais.md) |

**Objetivo de aprendizagem:** **Implementar** modelos lineares em PuLP e **interpretar** preços-sombra e folgas das restrições.

**Dados:** [`transporte_2x3.json`](../../dados/didaticos/transporte_2x3.json) e [`corte_bobinas.json`](../../dados/didaticos/corte_bobinas.json).

## Enunciado

1. Implemente em PuLP o problema de transporte (ofertas com `<=`, demandas com `>=`) e o de corte de bobinas (minimizar toneladas cortadas).
2. Para cada restrição, imprima `pi` e `slack`.
3. Interprete: quanto varia o custo do transporte se a fábrica F2 tiver uma unidade a mais de oferta? E se o cliente C3 pedir uma unidade a mais?

## Entrega

Script e interpretação dos preços-sombra.
