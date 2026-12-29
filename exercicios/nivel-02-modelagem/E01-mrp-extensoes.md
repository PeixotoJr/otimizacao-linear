# E01 — Extensões do modelo MRP com capacidade

| Campo | Valor |
|---|---|
| Tópico | [OTL-T01](../../aulas/parte-1-fundamentos/t01-introducao-modelagem/README.md) |
| Nível | 2 — modelagem |
| Origem | Atividade proposta no slide "Roteiro de estudo" do Cap. 1 (material autoral) |
| Gabarito | [`gabaritos/E01-mrp-extensoes.md`](../gabaritos/E01-mrp-extensoes.md) |

**Objetivo de aprendizagem:** **Formular** variações de um modelo de planejamento da produção, identificando novas variáveis, restrições e termos da função objetivo.

**Dados:** Modelo do T01 ([`python/topicos/t01/`](../../python/topicos/t01/)); instância autoral [`mrp_didatico.json`](../../dados/didaticos/mrp_didatico.json).

## Enunciado

Partindo do modelo do T01 (itens 1 e 2, horizonte de 4 semanas, capacidade semanal em horas):

1. Reescreva o modelo para **3 itens e 6 semanas**, com o item 1 usando uma unidade do item 2 e uma do item 3 (estrutura de produto de dois níveis). Use índices e conjuntos, não números.
2. Inclua **horas extras**: cada hora extra custa $o$ por hora e há um limite semanal de $\bar O$ horas.
3. Permita **atraso de demanda** (*backlog*) do item final, com penalidade $p$ por unidade e semana de atraso; todo atraso deve ser zerado ao fim do horizonte.

Para cada item, indique o que muda em variáveis, restrições e função objetivo.

## Entrega

Formulação matemática com definição de conjuntos, parâmetros e variáveis.
