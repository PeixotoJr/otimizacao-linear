"""Resolução gráfica de problemas com duas variáveis (Seção 2.5 do livro-base)."""

from __future__ import annotations

from itertools import combinations

import numpy as np

TOL = 1e-9


def vertices(A_ub, b_ub, nao_negativas: bool = True) -> np.ndarray:
    """Vértices da região ``{x in R^2 : A_ub x <= b_ub}`` (e ``x >= 0``), em ordem angular.

    Retorna um array ``(k, 2)``; vazio se a região for vazia. Supõe região limitada.
    """
    A = np.asarray(A_ub, dtype=float)
    b = np.asarray(b_ub, dtype=float)
    if A.ndim != 2 or A.shape[1] != 2:
        raise ValueError("a resolução gráfica exige exatamente duas variáveis")
    if nao_negativas:
        A = np.vstack([A, -np.eye(2)])
        b = np.concatenate([b, [0.0, 0.0]])
    pontos = []
    for i, j in combinations(range(len(b)), 2):
        M = A[[i, j]]
        if abs(np.linalg.det(M)) < TOL:
            continue
        p = np.linalg.solve(M, b[[i, j]])
        if (A @ p <= b + 1e-7).all() and not any(np.allclose(p, q) for q in pontos):
            pontos.append(p)
    if not pontos:
        return np.empty((0, 2))
    P = np.array(pontos)
    centro = P.mean(axis=0)
    ordem = np.argsort(np.arctan2(P[:, 1] - centro[1], P[:, 0] - centro[0]))
    return P[ordem] + 0.0


def otimo_por_vertices(c, A_ub, b_ub, sentido: str = "max") -> tuple[np.ndarray, float]:
    """Avalia a função objetivo nos vértices e devolve ``(vértice ótimo, valor)``."""
    V = vertices(A_ub, b_ub)
    if V.size == 0:
        raise ValueError("região factível vazia")
    valores = V @ np.asarray(c, dtype=float)
    k = int(np.argmax(valores) if sentido == "max" else np.argmin(valores))
    return V[k], float(valores[k])


def desenhar(c, A_ub, b_ub, nomes=None, niveis=(), sentido: str = "max", ax=None):
    """Desenha restrições, região factível, curvas de nível e o vértice ótimo.

    Retorna o objeto ``Axes`` do Matplotlib.
    """
    import matplotlib.pyplot as plt

    A = np.asarray(A_ub, dtype=float)
    b = np.asarray(b_ub, dtype=float)
    V = vertices(A, b)
    if ax is None:
        _, ax = plt.subplots(figsize=(6, 5))
    xmax = max(V[:, 0].max(), 1) * 1.4
    ymax = max(V[:, 1].max(), 1) * 1.4
    xs = np.linspace(0, xmax, 200)
    for i, (a1, a2) in enumerate(A):
        rotulo = nomes[i] if nomes else f"r{i + 1}"
        if abs(a2) > TOL:
            ax.plot(xs, (b[i] - a1 * xs) / a2, label=rotulo)
        else:
            ax.axvline(b[i] / a1, label=rotulo)
    ax.fill(V[:, 0], V[:, 1], alpha=0.3, label="região factível")
    for z in niveis:
        if abs(c[1]) > TOL:
            ax.plot(xs, (z - c[0] * xs) / c[1], "k--", lw=0.8)
    x_otimo, z_otimo = otimo_por_vertices(c, A, b, sentido)
    ax.plot(*x_otimo, "ro", label=f"ótimo: z = {z_otimo:g}")
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel("$x_1$")
    ax.set_ylabel("$x_2$")
    ax.legend(loc="upper right", fontsize=8)
    return ax
