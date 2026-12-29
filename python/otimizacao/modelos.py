"""Representação de problemas de otimização linear e resolução com HiGHS.

O formato é o mesmo das instâncias JSON de ``dados/didaticos``::

    {
      "sentido": "max",
      "variaveis": ["x1", "x2"],
      "c": [40, 30],
      "restricoes": [
        {"nome": "montagem", "coef": [1, 1], "tipo": "<=", "rhs": 40}
      ],
      "sinais": [">=0", ">=0"],          # opcional: ">=0", "<=0" ou "livre"
      "inteiras": [false, false]          # opcional
    }
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp

TIPOS = ("<=", ">=", "=")
SINAIS = (">=0", "<=0", "livre")


@dataclass
class ProblemaLinear:
    """Problema de otimização linear em forma geral.

    Atributos
    ---------
    sentido : ``"max"`` ou ``"min"``.
    c : coeficientes da função objetivo (n).
    A : matriz das restrições (m x n).
    tipos : tipo de cada restrição: ``"<="``, ``">="`` ou ``"="``.
    b : termos independentes (m).
    variaveis, restricoes : nomes.
    sinais : domínio de sinal de cada variável (``">=0"``, ``"<=0"``, ``"livre"``).
    inteiras : indica variáveis inteiras.
    """

    sentido: str
    c: np.ndarray
    A: np.ndarray
    tipos: list[str]
    b: np.ndarray
    variaveis: list[str] = field(default_factory=list)
    restricoes: list[str] = field(default_factory=list)
    sinais: list[str] = field(default_factory=list)
    inteiras: list[bool] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.c = np.asarray(self.c, dtype=float)
        self.A = np.atleast_2d(np.asarray(self.A, dtype=float))
        self.b = np.asarray(self.b, dtype=float)
        m, n = self.A.shape
        if self.sentido not in ("max", "min"):
            raise ValueError("sentido deve ser 'max' ou 'min'")
        if self.c.shape != (n,):
            raise ValueError(f"c tem {self.c.size} elementos; esperado {n}")
        if self.b.shape != (m,):
            raise ValueError(f"b tem {self.b.size} elementos; esperado {m}")
        if len(self.tipos) != m or any(t not in TIPOS for t in self.tipos):
            raise ValueError(f"tipos deve ter {m} elementos em {TIPOS}")
        if np.isnan(self.A).any() or np.isnan(self.b).any() or np.isnan(self.c).any():
            raise ValueError("dados com valores ausentes (NaN)")
        self.variaveis = self.variaveis or [f"x{j + 1}" for j in range(n)]
        self.restricoes = self.restricoes or [f"r{i + 1}" for i in range(m)]
        self.sinais = self.sinais or [">=0"] * n
        self.inteiras = self.inteiras or [False] * n
        if len(self.sinais) != n or any(s not in SINAIS for s in self.sinais):
            raise ValueError(f"sinais deve ter {n} elementos em {SINAIS}")

    @property
    def m(self) -> int:
        """Número de restrições."""
        return self.A.shape[0]

    @property
    def n(self) -> int:
        """Número de variáveis."""
        return self.A.shape[1]

    @classmethod
    def de_dict(cls, d: dict[str, Any]) -> ProblemaLinear:
        """Cria o problema a partir de um dicionário no formato das instâncias JSON."""
        r = d["restricoes"]
        return cls(
            sentido=d["sentido"],
            c=d["c"],
            A=[ri["coef"] for ri in r],
            tipos=[ri["tipo"] for ri in r],
            b=[ri["rhs"] for ri in r],
            variaveis=list(d.get("variaveis", [])),
            restricoes=[ri.get("nome", "") for ri in r] if r else [],
            sinais=list(d.get("sinais", [])),
            inteiras=list(d.get("inteiras", [])),
        )

    def com_restricao(self, coef, tipo: str, rhs: float, nome: str = "") -> ProblemaLinear:
        """Devolve uma cópia do problema com uma restrição adicional."""
        return ProblemaLinear(
            self.sentido, self.c.copy(), np.vstack([self.A, coef]), [*self.tipos, tipo],
            np.append(self.b, rhs), list(self.variaveis),
            [*self.restricoes, nome or f"r{self.m + 1}"], list(self.sinais),
            list(self.inteiras),
        )


@dataclass
class Resultado:
    """Resultado de uma resolução.

    ``duais`` estão na convenção do livro para o problema **original**: derivada
    do valor ótimo em relação a ``b`` (ver ``docs/convencoes-de-sinal.md``).
    """

    status: str
    x: np.ndarray | None = None
    valor: float | None = None
    duais: np.ndarray | None = None
    folgas: np.ndarray | None = None


def _limites(sinais: list[str]) -> list[tuple[float | None, float | None]]:
    mapa = {">=0": (0, None), "<=0": (None, 0), "livre": (None, None)}
    return [mapa[s] for s in sinais]


def resolver(p: ProblemaLinear, relaxar: bool = False) -> Resultado:
    """Resolve o problema com HiGHS (via SciPy).

    Parâmetros
    ----------
    p : ProblemaLinear
    relaxar : bool
        Se ``True``, ignora a integralidade (relaxação linear).

    Retorna
    -------
    Resultado com status ``"otimo"``, ``"infactivel"`` ou ``"ilimitado"``.
    """
    sinal = -1.0 if p.sentido == "max" else 1.0
    inteiro = any(p.inteiras) and not relaxar
    if inteiro:
        lim = _limites(p.sinais)
        lb = [-np.inf if a is None else a for a, _ in lim]
        ub = [np.inf if c is None else c for _, c in lim]
        lo = np.where(np.isin(p.tipos, [">=", "="]), p.b, -np.inf)
        hi = np.where(np.isin(p.tipos, ["<=", "="]), p.b, np.inf)
        res = milp(sinal * p.c, constraints=LinearConstraint(p.A, lo, hi),
                   integrality=np.array(p.inteiras, dtype=int), bounds=Bounds(lb, ub))
        if res.status == 0:
            return Resultado("otimo", res.x, sinal * res.fun, None,
                             _folgas(p, res.x))
        return Resultado({2: "infactivel", 3: "ilimitado"}.get(res.status, "erro"))

    ub_rows = [i for i, t in enumerate(p.tipos) if t != "="]
    eq_rows = [i for i, t in enumerate(p.tipos) if t == "="]
    sinal_linha = np.array([1.0 if p.tipos[i] == "<=" else -1.0 for i in ub_rows])
    kw: dict[str, Any] = {}
    if ub_rows:
        kw["A_ub"] = p.A[ub_rows] * sinal_linha[:, None]
        kw["b_ub"] = p.b[ub_rows] * sinal_linha
    if eq_rows:
        kw["A_eq"] = p.A[eq_rows]
        kw["b_eq"] = p.b[eq_rows]
    res = linprog(sinal * p.c, bounds=_limites(p.sinais), method="highs", **kw)
    if res.status != 0:
        return Resultado({2: "infactivel", 3: "ilimitado"}.get(res.status, "erro"))
    duais = np.zeros(p.m)
    if ub_rows:
        duais[ub_rows] = res.ineqlin.marginals * sinal_linha
    if eq_rows:
        duais[eq_rows] = res.eqlin.marginals
    duais = sinal * duais + 0.0  # derivada do valor ótimo do problema original
    return Resultado("otimo", res.x, sinal * res.fun, duais, _folgas(p, res.x))


def _folgas(p: ProblemaLinear, x: np.ndarray) -> np.ndarray:
    """Folga de cada restrição (não negativa quando satisfeita; zero em igualdades)."""
    ax = p.A @ x
    return np.array([
        (p.b[i] - ax[i]) if t == "<=" else (ax[i] - p.b[i]) if t == ">=" else 0.0
        for i, t in enumerate(p.tipos)
    ]) + 0.0
