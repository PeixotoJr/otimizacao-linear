"""Construção do problema dual e folgas complementares (Seções 2.10.1 e 2.10.2).

Regras de correspondência (primal de minimização -> dual de maximização):

=====================  =====================
Primal (mín.)          Dual (máx.)
=====================  =====================
restrição ``>=``       variável ``>= 0``
restrição ``=``        variável livre
restrição ``<=``       variável ``<= 0``
variável ``>= 0``      restrição ``<=``
variável livre         restrição ``=``
variável ``<= 0``      restrição ``>=``
=====================  =====================

Para um primal de maximização, as correspondências se invertem (o dual é de
minimização). O dual do dual é o primal.
"""

from __future__ import annotations

import numpy as np

from .modelos import ProblemaLinear

_RESTR_PARA_VAR_MIN = {">=": ">=0", "=": "livre", "<=": "<=0"}
_VAR_PARA_RESTR_MIN = {">=0": "<=", "livre": "=", "<=0": ">="}
_RESTR_PARA_VAR_MAX = {"<=": ">=0", "=": "livre", ">=": "<=0"}
_VAR_PARA_RESTR_MAX = {">=0": ">=", "livre": "=", "<=0": "<="}


def construir_dual(p: ProblemaLinear) -> ProblemaLinear:
    """Constrói o problema dual de ``p`` segundo as regras de correspondência."""
    if p.sentido == "min":
        sinais = [_RESTR_PARA_VAR_MIN[t] for t in p.tipos]
        tipos = [_VAR_PARA_RESTR_MIN[s] for s in p.sinais]
        sentido = "max"
    else:
        sinais = [_RESTR_PARA_VAR_MAX[t] for t in p.tipos]
        tipos = [_VAR_PARA_RESTR_MAX[s] for s in p.sinais]
        sentido = "min"
    return ProblemaLinear(
        sentido=sentido, c=p.b.copy(), A=p.A.T.copy(), tipos=tipos, b=p.c.copy(),
        variaveis=[f"y_{nome}" for nome in p.restricoes],
        restricoes=[f"dual_{nome}" for nome in p.variaveis],
        sinais=sinais,
    )


def folgas_complementares(p: ProblemaLinear, x, y, tol: float = 1e-7) -> dict:
    """Verifica as condições de folgas complementares para o par (x, y).

    Retorna um dicionário com os produtos ``y_i * folga_primal_i`` e
    ``x_j * folga_dual_j`` e o indicador ``satisfeitas``.
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    folga_primal = p.b - p.A @ x
    folga_dual = p.c - p.A.T @ y
    prod_primal = y * folga_primal
    prod_dual = x * folga_dual
    ok = bool(np.all(np.abs(prod_primal) < tol) and np.all(np.abs(prod_dual) < tol))
    return {"y_vezes_folga_primal": prod_primal + 0.0,
            "x_vezes_folga_dual": prod_dual + 0.0, "satisfeitas": ok}
