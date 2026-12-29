"""Conversão de problemas lineares para a forma padrão (Seção 2.4.2 do livro-base).

Forma padrão: minimizar ``c^T x`` sujeito a ``A x = b``, ``x >= 0``.

Transformações aplicadas, nesta ordem:

1. maximizar ``f`` -> minimizar ``-f``;
2. variável ``x_j <= 0`` -> ``x_j = -x_j'`` com ``x_j' >= 0``;
3. variável livre -> ``x_j = x_j^+ - x_j^-``;
4. ``<=`` -> soma de variável de folga; ``>=`` -> subtração de variável de excesso;
5. linha com ``b_i < 0`` -> multiplicada por ``-1``.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .modelos import ProblemaLinear


@dataclass
class FormaPadrao:
    """Problema na forma padrão e o mapa de volta para as variáveis originais.

    Atributos
    ---------
    A, b, c : dados da forma padrão (minimização).
    colunas : nome de cada coluna (variáveis originais, partes de livres, folgas).
    sinal_objetivo : -1 se o problema original era de maximização, 1 caso contrário.
    mapa : para cada variável original, lista de pares (coluna, coeficiente) tais que
        ``x_original = soma(coeficiente * x_coluna)``.
    folgas : índice da coluna de folga/excesso de cada restrição (ou ``None``).
    """

    A: np.ndarray
    b: np.ndarray
    c: np.ndarray
    colunas: list[str]
    sinal_objetivo: float
    mapa: list[list[tuple[int, float]]]
    folgas: list[int | None]

    def recuperar(self, x_padrao) -> np.ndarray:
        """Converte uma solução da forma padrão para as variáveis originais."""
        x_padrao = np.asarray(x_padrao, dtype=float)
        return np.array([sum(a * x_padrao[j] for j, a in m) for m in self.mapa])

    def valor_original(self, f_padrao: float) -> float:
        """Converte o valor ótimo da forma padrão para o sentido original."""
        return self.sinal_objetivo * f_padrao


def para_forma_padrao(p: ProblemaLinear) -> FormaPadrao:
    """Converte ``p`` para a forma padrão.

    Exemplo
    -------
    >>> from otimizacao.modelos import ProblemaLinear
    >>> p = ProblemaLinear("max", [40, 30], [[1, 1], [2, 1]], ["<=", "<="], [40, 60])
    >>> fp = para_forma_padrao(p)
    >>> fp.colunas
    ['x1', 'x2', 'f1', 'f2']
    >>> fp.c.tolist()
    [-40.0, -30.0, 0.0, 0.0]
    """
    sinal = -1.0 if p.sentido == "max" else 1.0
    cols: list[np.ndarray] = []
    custos: list[float] = []
    nomes: list[str] = []
    mapa: list[list[tuple[int, float]]] = []
    for j, s in enumerate(p.sinais):
        aj, cj, nome = p.A[:, j], sinal * p.c[j], p.variaveis[j]
        if s == ">=0":
            mapa.append([(len(cols), 1.0)])
            cols.append(aj)
            custos.append(cj)
            nomes.append(nome)
        elif s == "<=0":
            mapa.append([(len(cols), -1.0)])
            cols.append(-aj)
            custos.append(-cj)
            nomes.append(f"{nome}'")
        else:
            mapa.append([(len(cols), 1.0), (len(cols) + 1, -1.0)])
            cols += [aj, -aj]
            custos += [cj, -cj]
            nomes += [f"{nome}+", f"{nome}-"]
    folgas: list[int | None] = []
    for i, t in enumerate(p.tipos):
        if t == "=":
            folgas.append(None)
            continue
        e = np.zeros(p.m)
        e[i] = 1.0 if t == "<=" else -1.0
        folgas.append(len(cols))
        cols.append(e)
        custos.append(0.0)
        nomes.append(f"f{i + 1}" if t == "<=" else f"e{i + 1}")
    A = np.column_stack(cols) if cols else np.zeros((p.m, 0))
    b = p.b.copy()
    negativos = b < 0
    A[negativos] *= -1
    b[negativos] *= -1
    return FormaPadrao(A + 0.0, b + 0.0, np.array(custos) + 0.0, nomes, sinal, mapa, folgas)
