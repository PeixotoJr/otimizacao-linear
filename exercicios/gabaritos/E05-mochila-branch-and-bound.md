# Gabarito E05 — Mochila por *branch-and-bound*

Enunciado: [`nivel-03-resolucao-algoritmica/E05-mochila-branch-and-bound.md`](../nivel-03-resolucao-algoritmica/E05-mochila-branch-and-bound.md)

## Resultados calculados

Saída de `python exercicios/gabaritos/calcular_gabaritos.py E05` (conferida por `tests/reprodutibilidade/test_gabaritos.py`):

```text
P0 [raiz] x = (1, 1, 0.75, 0, 0), z = 59.25: ramifica em x3
P1 [x3 <= 0] x = (1, 1, 0, 0, 0.5), z = 58.5: ramifica em x5
P2 [x5 <= 0] x = (1, 1, 0, 1, 0), z = 57: inteira: nova incumbente
P3 [x5 >= 1] x = (0.571, 1, 0, 0, 1), z = 57: poda: limitante
P4 [x3 >= 1] x = (0.857, 1, 1, 0, 0), z = 59: ramifica em x1
P5 [x1 <= 0] x = (0, 1, 1, 0, 1), z = 56: poda: limitante
P6 [x1 >= 1] x = (1, 0.8, 1, 0, 0), z = 59: ramifica em x2
P7 [x2 <= 0] x = (1, 0, 1, 0, 0.667), z = 57: poda: limitante
P8 [x2 >= 1] x = -, z = -: poda: infactível
Ótimo: itens [1, 2, 4], valor 57, 9 nós
```

## Comentários

Cada linha é um nó, na ordem em que foi resolvido (identificação, restrição do ramo, solução da relaxação e decisão). Gerado por `otimizacao.inteira.branch_and_bound` com as restrições $x_j \le 1$ explícitas.

O ótimo coincide com o do PuLP (57, itens 1, 2 e 4). Os nós P3, P5 e P7 são podados por limitante porque sua relaxação não supera a incumbente (57); P8 é infactível (os itens 1, 2 e 3 juntos excedem a capacidade). Ordens de ramificação diferentes geram árvores diferentes com o mesmo ótimo.
