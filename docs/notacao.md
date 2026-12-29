# Notação

Notação adotada em todo o repositório, seguindo o livro-base (Arenales et al., 2011, Capítulo 2). Em caso de dúvida, prevalece o livro.

## Terminologia

| Usar | Evitar | Inglês |
|---|---|---|
| factível / infactível | viável / inviável | *feasible / infeasible* |
| região factível | conjunto viável | *feasible region* |
| solução básica factível | — | *basic feasible solution* |
| partição básica | — | *basis partition* |
| vetor multiplicador simplex | — | *simplex multipliers* |
| custo relativo | custo reduzido (aceito como sinônimo) | *reduced cost* |
| direção simplex | — | *simplex direction* |
| método das duas fases; método do M-grande | big-M (aceito entre parênteses) | *two-phase method; big-M method* |
| preço-sombra | — | *shadow price*; o livro não usa o termo: interpreta $\lambda_i$ como "o preço de uma unidade do recurso $i$" (Seção 2.10.3) |

## Forma padrão

$$
\begin{aligned}
\text{Minimizar}\quad & f(x) = c^T x\\
\text{sujeito a}\quad & Ax = b\\
& x \ge 0
\end{aligned}
$$

- $A \in \mathbb{R}^{m\times n}$: matriz dos coeficientes (posto $m$); $a_j$: $j$-ésima coluna de $A$.
- $b \in \mathbb{R}^m$: vetor de recursos; $c \in \mathbb{R}^n$: vetor de custos.
- Problemas de maximização são convertidos: maximizar $f(x)$ $\equiv$ minimizar $-f(x)$.

## Método simplex

| Símbolo | Significado | Código Python sugerido |
|---|---|---|
| $A = [B\;N]$ | partição básica | `B`, `N` (índices `base`, `nao_base`) |
| $x_B$, $x_N$ | variáveis básicas e não básicas | `x_B`, `x_N` |
| $\hat{x}_B = B^{-1}b$, $\hat{x}_N = 0$ | solução básica | `x_B` |
| $\lambda^T = c_B^T B^{-1}$ | vetor multiplicador simplex | `lam` |
| $\hat{c}_{N_j} = c_{N_j} - \lambda^T a_{N_j}$ | custo relativo | `c_rel` |
| $y = B^{-1} a_{N_k}$ | direção simplex | `y` |
| $\hat{\varepsilon} = \min\{\hat{x}_{B_i}/y_i : y_i > 0\}$ | tamanho do passo (razão mínima) | `passo` |
| $B_\ell$ | índice da variável que sai da base | `l` |
| $N_k$ | índice da variável que entra na base | `k` |

Teste de otimalidade: $\hat{c}_{N_j} \ge 0$ para todo $j$. Problema ilimitado: $y \le 0$.

## Dualidade

Para o primal na forma padrão:

$$
\begin{aligned}
\text{Maximizar}\quad & g(\lambda) = b^T \lambda\\
\text{sujeito a}\quad & A^T \lambda \le c, \qquad \lambda \text{ livre.}
\end{aligned}
$$

- Dualidade fraca: $g(\lambda) \le f(x)$; dualidade forte: $f(x^*) = g(\lambda^*)$.
- Folgas complementares: $x_j^*\,(c_j - a_j^T\lambda^*) = 0$.
- Para as convenções de sinal dos *solvers*, ver [`convencoes-de-sinal.md`](convencoes-de-sinal.md).

## Otimização inteira

| Símbolo | Significado |
|---|---|
| $\mathbb{Z}_+^n$ | vetores de inteiros não negativos |
| $y \in \{0,1\}$ | variável binária |
| $M$ | limitante superior válido (o menor possível) |
| $\bar{x}$, $\bar{z}$ | solução e valor da relaxação linear |
| $\underline{z}$ | valor da incumbente (maximização) |
| $f_{ij}$, $f_i$ | partes fracionárias na linha $i$ da tabela (corte de Gomory) |

## Redes

| Símbolo | Significado |
|---|---|
| $G = (N, E)$ | grafo com conjunto de nós $N$ e de arcos/arestas $E$ |
| $c_{ij}$, $u_{ij}$ | custo e capacidade do arco $(i,j)$ |
| $b_i$ | oferta ($b_i>0$), demanda ($b_i<0$) ou transbordo ($b_i=0$) |
| $x_{ij}$ | fluxo no arco $(i,j)$ |
| $d(i)$, $\mathrm{pred}(i)$ | rótulo de distância e predecessor (Dijkstra, Ford) |
| $u_i$ | potencial nodal (simplex para redes); no livro, "multiplicador simplex" do nó (Seção 4.3) |
| $\bar{c}_{ij} = c_{ij} - u_i + u_j$ | custo relativo do arco (convenção do curso) |

## Unidades

Toda variável e parâmetro deve ter unidade declarada (ex.: $x_1$ [unidades/dia], $c_j$ [R\$/kg], $b_i$ [h/semana]).
