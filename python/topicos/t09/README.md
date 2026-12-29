# Exemplo OTL-T09 — Programação de metas

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t09-programacao-metas`](../../../aulas/parte-2-otimizacao-linear/t09-programacao-metas/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t09/exemplo.py
```

## Problema

Conciliar a meta de lucro com o limite de horas de montagem, permitindo horas extras pagas.

## Modelo

$\min d_1^- + w\,d_2^+$ s.a. $40x_1+30x_2+d_1^--d_1^+=1500$, $x_1+x_2+d_2^--d_2^+=40$, teste e placas rígidas.

## Hipóteses

O peso $w$ é o custo da hora extra (R\$/h).

## Dados

`inversores_metas.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
w = R$ 15/h: x = (15, 30), horas extras = 5 h, falta de lucro = 0, lucro = 1500
w = R$ 50/h: x = (20, 20), horas extras = 0 h, falta de lucro = 100, lucro = 1400
```

## Interpretação

Com $w=15$ compensa fazer 5 h extras; com $w=50$ aceita-se ficar R\$ 100 abaixo da meta. O limiar é o preço-sombra da montagem (R\$ 20/h).

## Limitações

Pesos refletem preferências; mudá-los muda a solução. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
