# Gabarito E01 — Extensões do modelo MRP com capacidade

Enunciado: [`nivel-02-modelagem/E01-mrp-extensoes.md`](../nivel-02-modelagem/E01-mrp-extensoes.md)

## Comentários

Notação: itens $i \in I$, semanas $t \in T$; $r_{ij}$ = unidades do item $i$ por unidade do item $j$; $d_t$ = demanda do item final (1).

**1. Três itens, seis semanas.** $I=\{1,2,3\}$, $T=\{1,\dots,6\}$; $r_{21}=r_{31}=1$. O balanço do item final não muda; para cada componente $i\in\{2,3\}$:
$$I_{it} = I_{i,t-1} + x_{it} - r_{i1}\,x_{1t}.$$
A capacidade passa a $\sum_{i\in I} a_i x_{it} \le C$ e a ligação de *setup* $x_{it} \le M y_{it}$ vale para os três itens.

**2. Horas extras.** Nova variável $O_t \ge 0$; a capacidade vira $\sum_i a_i x_{it} \le C + O_t$, com $O_t \le \bar O$; a função objetivo ganha $\sum_t o\,O_t$.

**3. Atraso.** Nova variável $B_t \ge 0$ (demanda acumulada não atendida). O balanço do item final passa a
$$I_{1t} - B_t = I_{1,t-1} - B_{t-1} + x_{1t} - d_t,$$
com $B_{|T|} = 0$; a função objetivo ganha $\sum_t p\,B_t$.

Não há números neste gabarito: o exercício é de formulação. Para testar a formulação, implemente-a em PuLP sobre a instância autoral e compare com o modelo original fazendo $\bar O = 0$ e $p$ muito grande (devem coincidir).
