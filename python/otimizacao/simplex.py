"""Método simplex didático (Seções 2.6 a 2.8 do livro-base).

Todas as funções supõem o problema na **forma padrão**: minimizar ``c^T x``
sujeito a ``A x = b``, ``x >= 0`` (use ``forma_padrao.para_forma_padrao``).

Notação (ver ``docs/notacao.md``):

- partição básica ``A = [B N]``; solução básica ``x_B = B^{-1} b``, ``x_N = 0``;
- vetor multiplicador simplex ``lam^T = c_B^T B^{-1}``;
- custo relativo ``c_rel_j = c_j - lam^T a_j``;
- direção simplex ``y = B^{-1} a_k``; passo ``eps = min{x_Bi / y_i : y_i > 0}``.

Duas implementações:

- ``simplex_revisado``: ponto flutuante (NumPy), forma matricial do livro;
- ``simplex_tabelas``: frações exatas (``fractions.Fraction``), para que as
  tabelas coincidam com as dos slides.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from itertools import combinations

import numpy as np

TOL = 1e-9


class ErroSimplex(RuntimeError):
    """Erro de execução do simplex (ex.: limite de iterações, possível ciclagem)."""


# ---------------------------------------------------------------------------
# Soluções básicas (Seção 2.6.1)
# ---------------------------------------------------------------------------

def solucao_basica(A, b, base) -> np.ndarray:
    """Calcula a solução básica associada à partição de colunas ``base``.

    Exceções
    --------
    np.linalg.LinAlgError
        Se a matriz básica ``B = A[:, base]`` for singular.
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    base = list(base)
    if len(base) != A.shape[0]:
        raise ValueError(f"a base deve ter {A.shape[0]} colunas")
    x = np.zeros(A.shape[1])
    x[base] = np.linalg.solve(A[:, base], b)
    return x + 0.0


def enumerar_solucoes_basicas(A, b, c=None) -> list[dict]:
    """Enumera todas as partições básicas (Seção 2.6.1).

    Retorna uma lista de dicionários com ``base``, ``x``, ``factivel``,
    ``degenerada`` e, se ``c`` for dado, ``f``. Partições singulares são omitidas.
    """
    A = np.asarray(A, dtype=float)
    m, n = A.shape
    saida = []
    for base in combinations(range(n), m):
        try:
            x = solucao_basica(A, b, base)
        except np.linalg.LinAlgError:
            continue
        item = {
            "base": list(base),
            "x": x,
            "factivel": bool((x >= -TOL).all()),
            "degenerada": bool((np.abs(x[list(base)]) < TOL).any()),
        }
        if c is not None:
            item["f"] = float(np.dot(c, x))
        saida.append(item)
    return saida


# ---------------------------------------------------------------------------
# Simplex revisado (Seções 2.6.2 e 2.6.3)
# ---------------------------------------------------------------------------

def passo_revisado(A, b, c, base, regra: str = "dantzig") -> dict:
    """Executa os Passos 1 a 5 do algoritmo simplex para a partição ``base``.

    Retorna um dicionário com ``x_B``, ``lam``, ``c_rel`` (custos relativos das não
    básicas), ``k`` (entra), ``y``, ``razoes``, ``passo``, ``l`` (posição na base que
    sai) e ``status`` (``"otimo"``, ``"ilimitado"`` ou ``"continua"``).
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)
    base = list(base)
    B = A[:, base]
    nao_basicas = [j for j in range(A.shape[1]) if j not in base]
    x_B = np.linalg.solve(B, b)                      # Passo 1
    lam = np.linalg.solve(B.T, c[base])              # Passo 2
    c_rel = {j: float(c[j] - lam @ A[:, j]) for j in nao_basicas}
    info = {"base": base, "x_B": x_B + 0.0, "lam": lam + 0.0, "c_rel": c_rel,
            "f": float(c[base] @ x_B), "k": None, "y": None, "razoes": None,
            "passo": None, "l": None}
    negativos = [j for j in nao_basicas if c_rel[j] < -TOL]
    if not negativos:                                # Passo 3
        info["status"] = "otimo"
        return info
    k = min(negativos) if regra == "bland" else min(negativos, key=lambda j: (c_rel[j], j))
    y = np.linalg.solve(B, A[:, k])                  # Passo 4
    info.update(k=k, y=y + 0.0)
    positivos = [i for i in range(len(base)) if y[i] > TOL]
    if not positivos:                                # Passo 5
        info["status"] = "ilimitado"
        return info
    razoes = {i: float(x_B[i] / y[i]) for i in positivos}
    menor = min(razoes.values())
    empatados = [i for i in positivos if abs(razoes[i] - menor) < TOL]
    ell = min(empatados, key=lambda i: base[i]) if regra == "bland" else empatados[0]
    info.update(razoes=razoes, passo=menor, l=ell, status="continua")
    return info


@dataclass
class ResultadoSimplex:
    """Resultado de uma execução do simplex."""

    status: str
    x: np.ndarray | list | None
    f: float | Fraction | None
    base: list[int]
    iteracoes: list = field(default_factory=list)
    otimos_multiplos: bool = False


def simplex_revisado(A, b, c, base, regra: str = "dantzig",
                     max_iter: int = 1000) -> ResultadoSimplex:
    """Método simplex revisado (Fase II) a partir de uma partição básica factível.

    Exceções
    --------
    ValueError
        Se a partição inicial não for factível.
    ErroSimplex
        Se ``max_iter`` for atingido (possível ciclagem com a regra de Dantzig).
    """
    base = list(base)
    if (solucao_basica(A, b, base)[base] < -TOL).any():
        raise ValueError("a partição básica inicial não é factível")
    iteracoes = []
    for _ in range(max_iter):
        info = passo_revisado(A, b, c, base, regra)
        iteracoes.append(info)
        if info["status"] == "otimo":
            x = solucao_basica(A, b, base)
            multiplos = any(abs(v) < TOL for v in info["c_rel"].values())
            return ResultadoSimplex("otimo", x, info["f"], base, iteracoes, multiplos)
        if info["status"] == "ilimitado":
            return ResultadoSimplex("ilimitado", None, None, base, iteracoes)
        base = base.copy()
        base[info["l"]] = info["k"]                  # Passo 6
    raise ErroSimplex(f"limite de {max_iter} iterações atingido (possível ciclagem)")


# ---------------------------------------------------------------------------
# Simplex em tabelas com frações exatas (Seção 2.7)
# ---------------------------------------------------------------------------

def _fr(v) -> Fraction:
    return v if isinstance(v, Fraction) else Fraction(v).limit_denominator(10**9)


@dataclass
class Tabela:
    """Uma tabela simplex.

    ``linhas[i]`` = linha da variável básica ``base[i]``: coeficientes de
    ``B^{-1} A`` seguidos de ``B^{-1} b``. ``c_rel`` são os custos relativos e
    ``menos_f`` é ``-f`` (valor à direita da linha de custos, como nos slides).
    ``entra``/``sai`` registram a troca de base feita **a partir** desta tabela.
    """

    base: list[int]
    linhas: list[list[Fraction]]
    c_rel: list[Fraction]
    menos_f: Fraction
    entra: int | None = None
    sai: int | None = None

    @property
    def x(self) -> list[Fraction]:
        """Solução básica da tabela (todas as variáveis)."""
        n = len(self.c_rel)
        x = [Fraction(0)] * n
        for i, j in enumerate(self.base):
            x[j] = self.linhas[i][-1]
        return x

    def como_texto(self, nomes: list[str] | None = None) -> str:
        """Representação textual da tabela (útil em notebooks e testes)."""
        n = len(self.c_rel)
        nomes = nomes or [f"x{j + 1}" for j in range(n)]
        larg = 7
        cab = "base".ljust(6) + "".join(s.rjust(larg) for s in nomes) + "b".rjust(larg)
        linhas = [cab, "c_rel".ljust(6) + "".join(str(v).rjust(larg) for v in self.c_rel)
                  + str(self.menos_f).rjust(larg)]
        for i, j in enumerate(self.base):
            linhas.append(nomes[j].ljust(6)
                          + "".join(str(v).rjust(larg) for v in self.linhas[i]))
        return "\n".join(linhas)


def _pivotear(linhas: list[list[Fraction]], r: int, k: int) -> None:
    piv = linhas[r][k]
    linhas[r] = [v / piv for v in linhas[r]]
    for i in range(len(linhas)):
        if i != r and linhas[i][k] != 0:
            f = linhas[i][k]
            linhas[i] = [a - f * bv for a, bv in zip(linhas[i], linhas[r], strict=True)]


def _tabela(linhas, base, c) -> Tabela:
    n = len(c)
    c_rel = [c[j] - sum(c[base[i]] * linhas[i][j] for i in range(len(base)))
             for j in range(n)]
    menos_f = -sum(c[base[i]] * linhas[i][-1] for i in range(len(base)))
    return Tabela(list(base), [list(r) for r in linhas], c_rel, menos_f)


def simplex_tabelas(A, b, c, base, regra: str = "dantzig",
                    max_iter: int = 500) -> ResultadoSimplex:
    """Método simplex em tabelas com aritmética exata.

    Parâmetros
    ----------
    A, b, c : forma padrão (aceita inteiros, floats ou ``Fraction``).
    base : índices das colunas básicas iniciais (partição factível).
    regra : ``"dantzig"`` (menor custo relativo) ou ``"bland"`` (menor índice;
        evita ciclagem).

    Retorna
    -------
    ResultadoSimplex com ``iteracoes`` = lista de ``Tabela``.
    """
    m = len(b)
    c = [_fr(v) for v in c]
    linhas = [[_fr(v) for v in list(A[i]) + [b[i]]] for i in range(m)]
    base = list(base)
    for i, j in enumerate(base):                     # escreve a tabela na base dada
        if linhas[i][j] == 0:
            troca = next((r for r in range(i + 1, m) if linhas[r][j] != 0), None)
            if troca is None:
                raise ValueError("partição básica singular")
            linhas[i], linhas[troca] = linhas[troca], linhas[i]
        _pivotear(linhas, i, j)
    if any(r[-1] < 0 for r in linhas):
        raise ValueError("a partição básica inicial não é factível")
    tabelas: list[Tabela] = []
    for _ in range(max_iter):
        t = _tabela(linhas, base, c)
        tabelas.append(t)
        nao_basicas = [j for j in range(len(c)) if j not in base]
        negativos = [j for j in nao_basicas if t.c_rel[j] < 0]
        if not negativos:
            multiplos = any(t.c_rel[j] == 0 for j in nao_basicas)
            return ResultadoSimplex("otimo", t.x, -t.menos_f, base, tabelas, multiplos)
        k = min(negativos) if regra == "bland" else min(negativos, key=lambda j: (t.c_rel[j], j))
        positivos = [i for i in range(m) if linhas[i][k] > 0]
        if not positivos:
            t.entra = k
            return ResultadoSimplex("ilimitado", None, None, base, tabelas)
        menor = min(linhas[i][-1] / linhas[i][k] for i in positivos)
        empatados = [i for i in positivos if linhas[i][-1] / linhas[i][k] == menor]
        r = min(empatados, key=lambda i: base[i]) if regra == "bland" else empatados[0]
        t.entra, t.sai = k, base[r]
        _pivotear(linhas, r, k)
        base[r] = k
    raise ErroSimplex(f"limite de {max_iter} iterações atingido (possível ciclagem)")


# ---------------------------------------------------------------------------
# Solução básica factível inicial: método das duas fases (Seção 2.8)
# ---------------------------------------------------------------------------

def _linhas_independentes(A, b) -> tuple[list[int], bool]:
    """Seleciona linhas independentes de [A | b] por eliminação exata.

    Retorna (índices das linhas mantidas, sistema_consistente).
    """
    m = len(b)
    M = [[_fr(v) for v in list(A[i]) + [b[i]]] for i in range(m)]
    n = len(M[0]) - 1 if m else 0
    mantidas, pivo_linha = [], 0
    ordem = list(range(m))
    for col in range(n):
        r = next((i for i in range(pivo_linha, m) if M[i][col] != 0), None)
        if r is None:
            continue
        M[pivo_linha], M[r] = M[r], M[pivo_linha]
        ordem[pivo_linha], ordem[r] = ordem[r], ordem[pivo_linha]
        for i in range(m):
            if i != pivo_linha and M[i][col] != 0:
                f = M[i][col] / M[pivo_linha][col]
                M[i] = [a - f * bv for a, bv in zip(M[i], M[pivo_linha], strict=True)]
        mantidas.append(ordem[pivo_linha])
        pivo_linha += 1
    consistente = all(M[i][-1] == 0 for i in range(pivo_linha, m))
    return sorted(mantidas), consistente


def duas_fases(A, b, c, regra: str = "bland") -> ResultadoSimplex:
    """Resolve a forma padrão pelo método das duas fases.

    Fase I: minimiza a soma das variáveis artificiais. Se o ótimo for positivo,
    o problema é infactível; caso contrário, obtém-se uma partição básica factível
    e a Fase II otimiza ``c^T x``. Restrições redundantes (posto incompleto) são
    eliminadas antes da Fase I.

    Retorna
    -------
    ResultadoSimplex; ``iteracoes`` contém as tabelas da Fase I seguidas das da
    Fase II, e o status pode ser ``"otimo"``, ``"infactivel"`` ou ``"ilimitado"``.
    """
    A = [[_fr(v) for v in linha] for linha in np.asarray(A, dtype=object).tolist()]
    b = [_fr(v) for v in b]
    n = len(A[0])
    for i in range(len(b)):                          # garante b >= 0
        if b[i] < 0:
            A[i] = [-v for v in A[i]]
            b[i] = -b[i]
    linhas, consistente = _linhas_independentes(A, b)
    if not consistente:
        return ResultadoSimplex("infactivel", None, None, [])
    A = [A[i] for i in linhas]
    b = [b[i] for i in linhas]
    m = len(b)
    A1 = [A[i] + [Fraction(int(i == r)) for r in range(m)] for i in range(m)]
    c1 = [Fraction(0)] * n + [Fraction(1)] * m
    fase1 = simplex_tabelas(A1, b, c1, list(range(n, n + m)), regra=regra)
    if fase1.f > 0:
        return ResultadoSimplex("infactivel", None, None, [], fase1.iteracoes)
    base = list(fase1.base)
    ult = fase1.iteracoes[-1]
    tab = [list(r) for r in ult.linhas]
    for i, j in enumerate(base):                     # retira artificiais nulas da base
        if j >= n:
            k = next(col for col in range(n) if tab[i][col] != 0)  # existe: posto completo
            _pivotear(tab, i, k)
            base[i] = k
    fase2 = simplex_tabelas(A, b, c, base, regra=regra)
    fase2.iteracoes = fase1.iteracoes + fase2.iteracoes
    return fase2
