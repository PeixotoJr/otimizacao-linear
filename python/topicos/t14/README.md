# Exemplo OTL-T14 — Otimização inteira: modelagem

- **Script:** [`exemplo.py`](exemplo.py) · **Notebook:** [`exemplo.ipynb`](exemplo.ipynb) (gerado do script por `scripts/gerar_notebooks.py`)
- **Tópico:** [`aulas/parte-3-otimizacao-inteira/t14-modelagem-inteira`](../../../aulas/parte-3-otimizacao-inteira/t14-modelagem-inteira/README.md)

Executar (na raiz do repositório):

```bash
python python/topicos/t14/exemplo.py
```

## Problema

Decisões indivisíveis: escolher itens, abrir bases, sequenciar visitas e localizar facilidades.

## Modelo

Mochila 0-1, cobertura de conjuntos, caixeiro-viajante (designação + cortes de subrota) e localização (formulações fraca e forte).

## Hipóteses

Linearidade exceto pela integralidade.

## Dados

`mochila_5itens.json`, `cobertura_ambulancias.json`, `pcv_5cidades.json`, `localizacao_3x5.json` (autorais). Dicionário em [`dados/README.md`](../../../dados/README.md).

## Saída esperada

Gerada pela execução do script; o teste `tests/reprodutibilidade/test_saidas_exemplos.py` verifica que continua igual.

```text
57.0 [1, 2, 4]
Relaxação linear: 59.25, x = [1.0, 1.0, 0.75, 0.0, 0.0]
Cobertura: abrir ['B', 'C', 'E'] custo = 8.0
Custos de todas as coberturas com 3 bases: [8, 10, 10, 11, 11]
custo 28: subrotas [[1, 5, 4], [2, 3]]
custo 32: subrotas [[1, 2, 3], [4, 5]]
custo 32: subrotas [[1, 3, 2, 5, 4]]
Rota ótima: 1-3-2-5-4-1
Formulação fraca: relaxação = 33.8, inteiro = 47.0
Formulação forte: relaxação = 47.0, inteiro = 47.0
```

## Interpretação

Mochila: 57 (relaxação 59,25). Cobertura: B, C e E com custo 8. PCV: dois cortes de subrota levam à rota 1-3-2-5-4-1 (32 km). Localização: a formulação forte tem relaxação igual ao ótimo inteiro (47) e a fraca, 33,8.

## Limitações

Problemas NP-difíceis: tempo cresce rapidamente com o tamanho. Toda solução vale apenas para os dados e as hipóteses do modelo; antes de decidir, valide-a com o sistema real.
