"""Análise de sensibilidade (pós-otimização) — Seção 2.10.3 do livro-base.

Funções para a forma padrão de minimização (``min c^T x``, ``Ax = b``, ``x >= 0``)
e uma base ótima conhecida. Cada parâmetro é variado isoladamente.
"""

from __future__ import annotations

import numpy as np

TOL = 1e-9


def multiplicadores(A, c, base) -> np.ndarray:
    """Vetor multiplicador simplex ``lam^T = c_B^T B^{-1}`` (preços-sombra da forma padrão)."""
    A = np.asarray(A, dtype=float)
    c = np.asarray(c, dtype=float)
    return np.linalg.solve(A[:, list(base)].T, c[list(base)]) + 0.0


def faixas_rhs(A, b, base) -> list[tuple[float, float]]:
    """Faixa de cada ``b_i`` na qual a base continua ótima (``B^{-1}(b + delta e_i) >= 0``).

    Retorna uma lista de pares ``(b_i mínimo, b_i máximo)``; ``inf`` indica ausência
    de limite.
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    B_inv = np.linalg.inv(A[:, list(base)])
    x_B = B_inv @ b
    faixas = []
    for i in range(len(b)):
        coluna = B_inv[:, i]
        baixo = max((-x_B[r] / coluna[r] for r in range(len(b)) if coluna[r] > TOL),
                    default=-np.inf)
        alto = min((-x_B[r] / coluna[r] for r in range(len(b)) if coluna[r] < -TOL),
                   default=np.inf)
        faixas.append((float(b[i] + baixo), float(b[i] + alto)))
    return faixas


def faixas_custos(A, c, base) -> list[tuple[float, float]]:
    """Faixa de cada ``c_j`` (minimização) na qual a solução ótima atual permanece ótima.

    - não básica ``j``: ``c_j >= lam^T a_j`` (custo relativo não negativo);
    - básica ``j``: limites obtidos de ``c_rel_k - delta * alpha_jk >= 0`` para as
      não básicas ``k``, em que ``alpha_jk`` é a linha de ``j`` em ``B^{-1} A``.
    """
    A = np.asarray(A, dtype=float)
    c = np.asarray(c, dtype=float)
    base = list(base)
    n = A.shape[1]
    B_inv = np.linalg.inv(A[:, base])
    lam = c[base] @ B_inv
    c_rel = c - lam @ A
    alfa = B_inv @ A
    nao_basicas = [k for k in range(n) if k not in base]
    faixas = []
    for j in range(n):
        if j not in base:
            faixas.append((float(c[j] - c_rel[j]), float(np.inf)))
            continue
        linha = alfa[base.index(j)]
        baixo = max((c_rel[k] / linha[k] for k in nao_basicas if linha[k] < -TOL),
                    default=-np.inf)
        alto = min((c_rel[k] / linha[k] for k in nao_basicas if linha[k] > TOL),
                   default=np.inf)
        faixas.append((float(c[j] + baixo), float(c[j] + alto)))
    return faixas
