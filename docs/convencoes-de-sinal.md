# Convenções de sinal: livro × PuLP × SciPy

O sinal das variáveis duais e dos custos relativos depende de três escolhas: **maximização ou minimização**, **tipo de restrição** ($\le$, $=$, $\ge$) e **convenção do *software***. Esta página mostra as diferenças com o exemplo-guia do curso.

> Os valores abaixo foram obtidos executando o código e são verificados automaticamente por [`tests/reprodutibilidade/test_convencoes_sinal.py`](../tests/reprodutibilidade/test_convencoes_sinal.py) (PuLP 2.9.0 com CBC; SciPy 1.17.1 com HiGHS).

## Exemplo-guia (exemplo didático)

Produção diária de dois modelos de inversores, $x_1$ e $x_2$ [unidades/dia]:

$$
\begin{aligned}
\text{Maximizar}\quad & z = 40x_1 + 30x_2 && \text{[R\$/dia]}\\
\text{sujeito a}\quad & x_1 + x_2 \le 40 && \text{(montagem, h/dia)}\\
& 2x_1 + x_2 \le 60 && \text{(teste, h/dia)}\\
& x_2 \le 30 && \text{(placa especial, un./dia)}\\
& x_1, x_2 \ge 0.
\end{aligned}
$$

Solução ótima: $x^* = (20, 20)$, $z^* = 1400$; montagem e teste ativas; folga de 10 placas.

## Comparação

| Fonte | Forma do problema | Montagem | Teste | Placa |
|---|---|---|---|---|
| Interpretação econômica (preço-sombra $y_i$) | máximo, $\le$ | **20** | **10** | **0** |
| PuLP `constraint.pi` | máximo, $\le$ | 20,0 | 10,0 | −0,0 |
| PuLP `constraint.pi` | mínimo ($-40x_1-30x_2$), $\le$ | −20,0 | −10,0 | 0,0 |
| SciPy `res.ineqlin.marginals` | mínimo, `A_ub x <= b_ub` | −20,0 | −10,0 | −0,0 |
| Livro: $\lambda$ (forma padrão, mínimo, com folgas) | mínimo, $=$ | −20 | −10 | 0 |
| SciPy `res.eqlin.marginals` | mínimo, forma padrão `A_eq` | −20,0 | −10,0 | −0,0 |

Custos relativos das folgas na tabela ótima (forma padrão de minimização): $\hat{c}_3 = 20$, $\hat{c}_4 = 10$, $\hat{c}_5 = 0$. O SciPy os informa em `res.lower.marginals` quando o problema é escrito na forma padrão.

## Regras práticas

1. **Livro e SciPy (minimização):** a variável dual é $\partial f^*/\partial b_i$. Em um problema de lucro convertido para minimização, recursos escassos têm dual **negativo** (mais recurso diminui $f = -z$).
2. **PuLP:** `pi` é a derivada do valor ótimo da função objetivo **na forma em que você escreveu o problema**. Em maximização, recurso escasso tem `pi` **positivo**.
3. **Preço-sombra para o gestor:** quanto o lucro (ou custo) melhora por unidade adicional de recurso. Reporte com sinal e unidade (ex.: "+R\$ 20 por hora adicional de montagem, válido entre 30 e 45 h").
4. **Folga de variável dual nula (`-0.0`):** é zero; o sinal negativo é artefato de ponto flutuante.
5. **Custo relativo:** no livro, $\hat{c}_{N_j} = c_{N_j} - \lambda^T a_{N_j}$; na otimalidade de um problema de minimização, $\hat{c}_{N_j} \ge 0$.
6. Na dúvida, confira com uma pequena perturbação: aumente $b_i$ em uma unidade, resolva de novo e compare a variação do valor ótimo.
