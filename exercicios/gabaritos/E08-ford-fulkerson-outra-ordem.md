# Gabarito E08 — Ford-Fulkerson com outra ordem de caminhos

Enunciado: [`nivel-03-resolucao-algoritmica/E08-ford-fulkerson-outra-ordem.md`](../nivel-03-resolucao-algoritmica/E08-ford-fulkerson-outra-ordem.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E08` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
aula: valor 15; aumentos s-a-c-t (+6); s-b-d-t (+6); s-a-d-c-t (+3)
  corte S = ['a', 'b', 'd', 's']
alternativa: valor 15; aumentos s-b-d-t (+6); s-a-c-t (+6); s-a-d-c-t (+3)
  corte S = ['a', 'b', 'd', 's']
busca em largura (automática): valor 15; aumentos s-a-c-t (+6); s-a-d-t (+4); s-b-d-t (+2); s-b-d-c-t (+3)
  corte S = ['a', 'b', 'd', 's']
```

## Comentários

As três ordens chegam ao mesmo valor (15) e ao mesmo corte mínimo $S=\{s,a,b,d\}$, cuja capacidade é $(a,c)+(d,c)+(d,t)=6+3+6=15$. A busca em largura usa quatro aumentos, um a mais que a ordem da aula.
