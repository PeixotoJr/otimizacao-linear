"""Verifica os valores publicados em ``docs/convencoes-de-sinal.md``.

Exemplo-guia (didático): maximizar 40 x1 + 30 x2 sujeito a
x1 + x2 <= 40 (montagem), 2 x1 + x2 <= 60 (teste), x2 <= 30 (placa), x >= 0.
"""

import numpy as np
import pulp
import pytest
from scipy.optimize import linprog

pytestmark = pytest.mark.reprodutibilidade

LUCRO = [40, 30]
A_UB = [[1, 1], [2, 1], [0, 1]]
B_UB = [40, 60, 30]
NOMES = ["montagem", "teste", "placa"]
TOL = 1e-6


def _pulp(sentido):
    """Resolve o exemplo-guia no PuLP e devolve (valor ótimo, duais, folgas)."""
    modelo = pulp.LpProblem("inversores", sentido)
    x = [pulp.LpVariable(f"x{j + 1}", lowBound=0) for j in range(2)]
    sinal = 1 if sentido == pulp.LpMaximize else -1
    modelo += pulp.lpSum(sinal * LUCRO[j] * x[j] for j in range(2))
    for i, nome in enumerate(NOMES):
        modelo += pulp.lpSum(A_UB[i][j] * x[j] for j in range(2)) <= B_UB[i], nome
    modelo.solve(pulp.PULP_CBC_CMD(msg=0))
    assert pulp.LpStatus[modelo.status] == "Optimal"
    duais = [modelo.constraints[n].pi for n in NOMES]
    folgas = [modelo.constraints[n].slack for n in NOMES]
    return pulp.value(modelo.objective), duais, folgas


def test_pulp_maximizacao():
    valor, duais, folgas = _pulp(pulp.LpMaximize)
    assert valor == pytest.approx(1400, abs=TOL)
    assert duais == pytest.approx([20, 10, 0], abs=TOL)
    assert folgas == pytest.approx([0, 0, 10], abs=TOL)


def test_pulp_minimizacao():
    valor, duais, _ = _pulp(pulp.LpMinimize)
    assert valor == pytest.approx(-1400, abs=TOL)
    assert duais == pytest.approx([-20, -10, 0], abs=TOL)


def test_scipy_desigualdades():
    res = linprog([-c for c in LUCRO], A_ub=A_UB, b_ub=B_UB, method="highs")
    assert res.status == 0
    assert res.fun == pytest.approx(-1400, abs=TOL)
    assert res.x == pytest.approx([20, 20], abs=TOL)
    assert res.ineqlin.marginals == pytest.approx([-20, -10, 0], abs=TOL)
    assert res.ineqlin.residual == pytest.approx([0, 0, 10], abs=TOL)


def test_scipy_forma_padrao_coincide_com_livro():
    """Forma padrão: eqlin.marginals = lambda do livro.

    lower.marginals = custos relativos das variáveis.
    """
    c = np.array([-40, -30, 0, 0, 0])
    a_eq = np.hstack([np.array(A_UB), np.eye(3)])
    res = linprog(c, A_eq=a_eq, b_eq=B_UB, method="highs")
    assert res.status == 0
    lam = res.eqlin.marginals
    assert lam == pytest.approx([-20, -10, 0], abs=TOL)
    assert res.lower.marginals == pytest.approx([0, 0, 20, 10, 0], abs=TOL)
    # custo relativo do livro: c_j - lambda^T a_j
    custos_relativos = c - a_eq.T @ lam
    assert custos_relativos == pytest.approx([0, 0, 20, 10, 0], abs=TOL)
