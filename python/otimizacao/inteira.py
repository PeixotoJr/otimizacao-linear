"""Otimização inteira didática (Seções 3.2 e 3.9 do livro-base).

- ``branch_and_bound``: enumeração implícita com relaxações lineares resolvidas
  pelo HiGHS, registrando cada nó da árvore e o motivo de poda;
- ``corte_gomory``: corte de Gomory a partir de uma linha de tabela simplex ótima.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction

import numpy as np

from .modelos import ProblemaLinear, resolver

TOL = 1e-6


@dataclass
class No:
    """Nó da árvore de *branch-and-bound*."""

    id: int
    pai: int | None
    ramo: str                       # ex.: "x1 <= 3"
    status: str                     # "otimo" ou "infactivel" (relaxação)
    x: np.ndarray | None
    z: float | None
    decisao: str = ""               # "ramifica", "poda: infactível", ...


@dataclass
class ResultadoBB:
    """Resultado do *branch-and-bound*."""

    status: str
    x: np.ndarray | None
    z: float | None
    nos: list[No] = field(default_factory=list)


def _fracionaria(x, inteiras) -> int | None:
    for j, (v, inteira) in enumerate(zip(x, inteiras, strict=True)):
        if inteira and abs(v - round(v)) > TOL:
            return j
    return None


def branch_and_bound(p: ProblemaLinear, max_nos: int = 10_000) -> ResultadoBB:
    """Resolve ``p`` por *branch-and-bound* em profundidade (ramo ``<=`` primeiro).

    Ramifica na primeira variável inteira com valor fracionário. Os nós são
    numerados na ordem de criação. Testes de poda: relaxação infactível, limitante
    não melhor que a incumbente, solução inteira.
    """
    inteiras = p.inteiras if any(p.inteiras) else [True] * p.n
    maximizar = p.sentido == "max"
    melhor = (lambda a, b: a > b + TOL) if maximizar else (lambda a, b: a < b - TOL)
    incumbente_x, incumbente_z = None, None
    nos: list[No] = []
    pilha = [(None, "raiz", p)]
    while pilha:
        if len(nos) >= max_nos:
            raise RuntimeError(f"limite de {max_nos} nós atingido")
        pai, ramo, sub = pilha.pop()
        res = resolver(sub, relaxar=True)
        x = None if res.x is None else res.x + 0.0
        no = No(len(nos), pai, ramo, res.status, x, res.valor)
        nos.append(no)
        if res.status != "otimo":
            no.decisao = "poda: infactível" if res.status == "infactivel" else res.status
            continue
        if incumbente_z is not None and not melhor(res.valor, incumbente_z):
            no.decisao = "poda: limitante"
            continue
        j = _fracionaria(res.x, inteiras)
        if j is None:
            no.decisao = "inteira: nova incumbente"
            incumbente_x, incumbente_z = np.round(res.x, 9) + 0.0, res.valor
            continue
        no.decisao = f"ramifica em {p.variaveis[j]}"
        e = np.zeros(p.n)
        e[j] = 1
        piso, teto = math.floor(res.x[j]), math.ceil(res.x[j])
        esquerda = sub.com_restricao(e, "<=", piso, f"{p.variaveis[j]}<={piso}")
        direita = sub.com_restricao(e, ">=", teto, f"{p.variaveis[j]}>={teto}")
        pilha.append((no.id, f"{p.variaveis[j]} >= {teto}", direita))
        pilha.append((no.id, f"{p.variaveis[j]} <= {piso}", esquerda))
    if incumbente_z is None:
        return ResultadoBB("infactivel", None, None, nos)
    return ResultadoBB("otimo", incumbente_x, incumbente_z, nos)


def corte_gomory(linha, nao_basicas) -> tuple[list[Fraction], Fraction]:
    """Gera o corte de Gomory ``sum_j f_j x_j >= f_0`` de uma linha de tabela.

    Parâmetros
    ----------
    linha : coeficientes da linha (``B^{-1} A``) seguidos do termo ``B^{-1} b``.
    nao_basicas : índices das variáveis não básicas.

    Retorna
    -------
    (coeficientes ``f_j`` para todas as colunas, ``f_0``), com ``f_j = 0`` nas básicas.

    Exceções
    --------
    ValueError
        Se o termo independente da linha já for inteiro.
    """
    linha = [Fraction(v) for v in linha]
    f0 = linha[-1] - math.floor(linha[-1])
    if f0 == 0:
        raise ValueError("a linha tem termo independente inteiro; não gera corte")
    coef = [Fraction(0)] * (len(linha) - 1)
    for j in nao_basicas:
        coef[j] = linha[j] - math.floor(linha[j])
    return coef, f0


def corte_nas_variaveis_originais(coef, f0, A, b, folgas) -> tuple[np.ndarray, float]:
    """Reescreve um corte ``sum f_j x_j >= f0`` eliminando as variáveis de folga.

    Para cada restrição ``a_i^T x + s_i = b_i`` (folga na coluna ``folgas[i]``),
    substitui ``s_i = b_i - a_i^T x``. Retorna ``(g, h)`` com o corte na forma
    ``g^T x <= h`` nas variáveis originais.
    """
    A = np.asarray(A, dtype=float)
    n = A.shape[1]
    g = np.array([float(coef[j]) for j in range(n)])
    rhs = float(f0)
    for i, col in enumerate(folgas):
        fs = float(coef[col])
        g -= fs * A[i]
        rhs -= fs * float(b[i])
    return -g + 0.0, -rhs + 0.0
