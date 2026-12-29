# Exemplo OTL-T11 — Análise de sensibilidade

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t11-sensibilidade`](../../../aulas/parte-2-otimizacao-linear/t11-sensibilidade/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t11/exemplo.py
```

## Problema

Até onde os recursos e os lucros podem variar sem mudar a base ótima?

## Modelo

$B^{-1}(b+\Delta) \ge 0$ para recursos; custos relativos $\ge 0$ para lucros.

## Hipóteses

Um parâmetro varia por vez.

## Dados

`inversores.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
Optimal 20.0 20.0 1400.0
montagem preco-sombra = 20.0 folga = -0.0
teste preco-sombra = 10.0 folga = -0.0
placa preco-sombra = -0.0 folga = 10.0
montagem: atual 40, faixa [30, 45], preço-sombra (lucro) = 20
teste: atual 60, faixa [50, 80], preço-sombra (lucro) = 10
placa: atual 30, faixa [20, inf], preço-sombra (lucro) = 0
lucro de x1 (inversor A): atual 40, faixa [30, 60]
lucro de x2 (inversor B): atual 30, faixa [20, 40]
```

## Interpretação

Cada hora de montagem vale R\$ 20 entre 30 e 45 h; cada hora de teste vale R\$ 10 entre 50 e 80 h; o lucro de A pode variar entre 30 e 60 sem mudar o plano.

## Limitações

Fora das faixas, a base muda e os preços-sombra deixam de valer. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
