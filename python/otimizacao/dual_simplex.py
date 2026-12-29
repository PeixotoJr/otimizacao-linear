"""Método dual simplex e reotimização (Seções 2.10.4 a 2.10.6 do livro-base).

Trabalha sobre ``Tabela`` (frações exatas) do módulo ``simplex``. A tabela deve
ser **dual factível** (todos os custos relativos ``>= 0``).
"""

from __future__ import annotations

from fractions import Fraction

from .simplex import ErroSimplex, ResultadoSimplex, Tabela, _fr, _pivotear


def dual_simplex(tabela: Tabela, max_iter: int = 500) -> ResultadoSimplex:
    """Aplica o dual simplex a partir de uma tabela dual factível.

    Em cada iteração: sai uma básica com valor negativo (a mais negativa); entra a
    não básica com coeficiente negativo nessa linha que minimiza
    ``c_rel_j / |alpha_lj|``. Se nenhuma linha negativa tiver coeficiente
    negativo, o problema primal é infactível.
    """
    if any(v < 0 for v in tabela.c_rel):
        raise ValueError("a tabela não é dual factível (há custo relativo negativo)")
    base = list(tabela.base)
    linhas = [list(r) for r in tabela.linhas]
    c_rel = list(tabela.c_rel)
    menos_f = tabela.menos_f
    tabelas: list[Tabela] = []
    for _ in range(max_iter):
        t = Tabela(list(base), [list(r) for r in linhas], list(c_rel), menos_f)
        tabelas.append(t)
        negativas = [i for i in range(len(base)) if linhas[i][-1] < 0]
        if not negativas:
            return ResultadoSimplex("otimo", t.x, -menos_f, base, tabelas)
        r = min(negativas, key=lambda i: (linhas[i][-1], base[i]))
        candidatos = [j for j in range(len(c_rel))
                      if j not in base and linhas[r][j] < 0]
        if not candidatos:
            t.sai = base[r]
            return ResultadoSimplex("infactivel", None, None, base, tabelas)
        k = min(candidatos, key=lambda j: (c_rel[j] / -linhas[r][j], j))
        t.entra, t.sai = k, base[r]
        fator = c_rel[k] / linhas[r][k]
        menos_f = menos_f - fator * linhas[r][-1]
        c_rel = [a - fator * bv for a, bv in zip(c_rel, linhas[r][:-1], strict=True)]
        _pivotear(linhas, r, k)
        base[r] = k
    raise ErroSimplex(f"limite de {max_iter} iterações atingido")


def adicionar_restricao(tabela: Tabela, coef, rhs) -> Tabela:
    """Inclui a restrição ``coef^T x <= rhs`` em uma tabela ótima (Seção 2.10.6).

    ``coef`` refere-se às colunas atuais da tabela. Cria-se uma folga nova, básica
    na nova linha; a linha é reescrita em termos das não básicas eliminando as
    colunas básicas. A tabela resultante continua dual factível e pode ser
    reotimizada com ``dual_simplex``.
    """
    n = len(tabela.c_rel)
    coef = [_fr(v) for v in coef]
    if len(coef) != n:
        raise ValueError(f"coef deve ter {n} elementos")
    linhas = [list(r[:-1]) + [Fraction(0), r[-1]] for r in tabela.linhas]
    nova = coef + [Fraction(1), _fr(rhs)]
    for i, j in enumerate(tabela.base):
        if nova[j] != 0:
            f = nova[j]
            nova = [a - f * bv for a, bv in zip(nova, linhas[i], strict=True)]
    linhas.append(nova)
    return Tabela([*tabela.base, n], linhas, [*tabela.c_rel, Fraction(0)],
                  tabela.menos_f)


__all__ = ["adicionar_restricao", "dual_simplex"]
