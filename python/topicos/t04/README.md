# Exemplo OTL-T04 — Resolução gráfica

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-2-otimizacao-linear/t04-resolucao-grafica`](../../../aulas/parte-2-otimizacao-linear/t04-resolucao-grafica/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t04/exemplo.py
```

## Problema

Exemplo-guia: quantos inversores A e B produzir por dia para maximizar o lucro com montagem, teste e placas limitadas?

## Modelo

$\max 40x_1 + 30x_2$ s.a. $x_1+x_2\le40$, $2x_1+x_2\le60$, $x_2\le30$, $x\ge0$.

## Hipóteses

Lucro e consumo proporcionais; toda a produção é vendida.

## Dados

`inversores.json` (autoral). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
vértice (0.0, 0.0): z = 0
vértice (30.0, 0.0): z = 1200
vértice (20.0, 20.0): z = 1400
vértice (10.0, 30.0): z = 1300
vértice (0.0, 30.0): z = 900
Ótimo: x = (20.0, 20.0), z = 1400
montagem: usa 40 de 40 -> folga 0 (ativa)
teste: usa 60 de 60 -> folga 0 (ativa)
placa: usa 20 de 30 -> folga 10
Figura salva em regiao_factivel.png
```

## Interpretação

O ótimo está no vértice (20, 20); montagem e teste são recursos escassos e sobram 10 placas.

## Limitações

O método gráfico só se aplica a duas variáveis. O script salva `regiao_factivel.png` (não versionada). Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
