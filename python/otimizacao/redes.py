"""Algoritmos didáticos em redes (Capítulo 4 do livro-base).

Arcos são representados por tuplas ``(i, j, valor)``. Todas as funções registram
os passos para uso em aula e são validadas contra o NetworkX nos testes.
"""

from __future__ import annotations

import math
from collections import deque

import numpy as np

INF = math.inf


class CircuitoNegativo(ValueError):
    """A rede contém circuito de comprimento negativo."""


# ---------------------------------------------------------------------------
# Caminho mínimo (Seção 4.2.1)
# ---------------------------------------------------------------------------

def dijkstra(arcos, origem) -> tuple[dict, dict, list[dict]]:
    """Algoritmo de Dijkstra (comprimentos não negativos).

    Retorna ``(d, pred, iteracoes)``; cada iteração registra o nó tornado
    permanente e os rótulos ``(d, pred)`` dos nós ainda temporários **após** a
    atualização.

    Exceções
    --------
    ValueError
        Se houver arco com comprimento negativo.
    """
    if any(w < 0 for _, _, w in arcos):
        raise ValueError("Dijkstra exige comprimentos não negativos; use ford()")
    nos = sorted({i for i, _, _ in arcos} | {j for _, j, _ in arcos} | {origem})
    sucessores = {v: [] for v in nos}
    for i, j, w in arcos:
        sucessores[i].append((j, w))
    d = {v: INF for v in nos}
    pred = {v: None for v in nos}
    d[origem] = 0
    temporarios = set(nos)
    iteracoes = []
    while temporarios:
        k = min(temporarios, key=lambda v: (d[v], v))
        if d[k] == INF:
            break
        temporarios.remove(k)
        for j, w in sucessores[k]:
            if j in temporarios and d[k] + w < d[j]:
                d[j], pred[j] = d[k] + w, k
        iteracoes.append({"permanente": k, "d_permanente": d[k],
                          "rotulos": {v: (d[v], pred[v]) for v in sorted(temporarios)}})
    return d, pred, iteracoes


def ford(arcos, origem) -> tuple[dict, dict]:
    """Algoritmo de Ford (correção de rótulos), aceita comprimentos negativos.

    Exceções
    --------
    CircuitoNegativo
        Se ainda houver melhora após ``n - 1`` passagens.
    """
    nos = sorted({i for i, _, _ in arcos} | {j for _, j, _ in arcos} | {origem})
    d = {v: INF for v in nos}
    pred = {v: None for v in nos}
    d[origem] = 0
    for _ in range(len(nos) - 1):
        mudou = False
        for i, j, w in arcos:
            if d[i] + w < d[j]:
                d[j], pred[j] = d[i] + w, i
                mudou = True
        if not mudou:
            break
    if any(d[i] + w < d[j] for i, j, w in arcos):
        raise CircuitoNegativo("a rede contém circuito negativo")
    return d, pred


def caminho(pred, destino) -> list:
    """Reconstrói o caminho até ``destino`` a partir dos predecessores."""
    seq = [destino]
    while pred[seq[-1]] is not None:
        seq.append(pred[seq[-1]])
    return seq[::-1]


# ---------------------------------------------------------------------------
# Caminho máximo em projeto: CPM (Seção 4.2.2)
# ---------------------------------------------------------------------------

def cpm(atividades: dict[str, tuple[float, list[str]]]) -> dict:
    """Método do caminho crítico.

    Parâmetros
    ----------
    atividades : ``{nome: (duração, [predecessoras])}``.

    Retorna
    -------
    Dicionário com ``tabela`` (ES, EF, LS, LF, folga por atividade), ``duracao``
    e ``criticas`` (atividades com folga zero, em ordem topológica).
    """
    ordem, visitados = [], set()

    def visitar(a, pilha=()):
        if a in pilha:
            raise ValueError("as precedências formam um circuito")
        if a in visitados:
            return
        for p in atividades[a][1]:
            visitar(p, (*pilha, a))
        visitados.add(a)
        ordem.append(a)

    for a in atividades:
        visitar(a)
    es, ef = {}, {}
    for a in ordem:
        es[a] = max((ef[p] for p in atividades[a][1]), default=0)
        ef[a] = es[a] + atividades[a][0]
    duracao = max(ef.values())
    sucessoras = {a: [b for b in atividades if a in atividades[b][1]] for a in atividades}
    lf, ls = {}, {}
    for a in reversed(ordem):
        lf[a] = min((ls[s] for s in sucessoras[a]), default=duracao)
        ls[a] = lf[a] - atividades[a][0]
    tabela = {a: {"ES": es[a], "EF": ef[a], "LS": ls[a], "LF": lf[a],
                  "folga": ls[a] - es[a]} for a in ordem}
    criticas = [a for a in ordem if abs(tabela[a]["folga"]) < 1e-9]
    return {"tabela": tabela, "duracao": duracao, "criticas": criticas}


# ---------------------------------------------------------------------------
# Árvore geradora mínima: Kruskal (Seção 4.2.3)
# ---------------------------------------------------------------------------

def kruskal(arestas) -> tuple[list, float, list[tuple]]:
    """Algoritmo de Kruskal para grafo não orientado.

    Retorna ``(arvore, custo, passos)``; ``passos`` lista ``(aresta, aceita)`` na
    ordem examinada (custo crescente; empates pela ordem de entrada).
    """
    nos = {i for i, _, _ in arestas} | {j for _, j, _ in arestas}
    pai = {v: v for v in nos}

    def raiz(v):
        while pai[v] != v:
            pai[v] = pai[pai[v]]
            v = pai[v]
        return v

    arvore, passos = [], []
    for e in sorted(arestas, key=lambda e: e[2]):
        ri, rj = raiz(e[0]), raiz(e[1])
        aceita = ri != rj
        passos.append((e, aceita))
        if aceita:
            pai[ri] = rj
            arvore.append(e)
            if len(arvore) == len(nos) - 1:
                break
    return arvore, float(sum(w for _, _, w in arvore)), passos


# ---------------------------------------------------------------------------
# Fluxo máximo: Ford-Fulkerson (Seção 4.2.4)
# ---------------------------------------------------------------------------

def ford_fulkerson(arcos, s, t, caminhos=None) -> dict:
    """Fluxo máximo por caminhos aumentantes.

    Usa primeiro os ``caminhos`` informados (listas de nós), se houver, e depois
    caminhos encontrados por busca em largura na rede residual.

    Retorna ``valor``, ``fluxo`` por arco, ``aumentos`` (caminho, gargalo) e
    ``corte`` (conjunto ``S`` alcançável a partir de ``s`` na rede residual final).
    """
    cap: dict[tuple, float] = {}
    for i, j, u in arcos:
        cap[(i, j)] = cap.get((i, j), 0) + u
    residual = dict(cap)
    for i, j in list(cap):
        residual.setdefault((j, i), 0)
    adj: dict = {}
    for i, j in residual:
        adj.setdefault(i, []).append(j)

    def gargalo(seq):
        return min(residual[(a, b)] for a, b in zip(seq, seq[1:], strict=False))

    def aumentar(seq, delta):
        for a, b in zip(seq, seq[1:], strict=False):
            residual[(a, b)] -= delta
            residual[(b, a)] += delta

    def bfs():
        pred = {s: None}
        fila = deque([s])
        while fila:
            v = fila.popleft()
            for w in sorted(adj.get(v, []), key=str):
                if w not in pred and residual[(v, w)] > 0:
                    pred[w] = v
                    fila.append(w)
        return pred

    aumentos = []
    for seq in caminhos or []:
        delta = gargalo(seq)
        if delta <= 0:
            raise ValueError(f"o caminho {seq} não é aumentante")
        aumentar(seq, delta)
        aumentos.append((list(seq), delta))
    while True:
        pred = bfs()
        if t not in pred:
            break
        seq = [t]
        while pred[seq[-1]] is not None:
            seq.append(pred[seq[-1]])
        seq.reverse()
        delta = gargalo(seq)
        aumentar(seq, delta)
        aumentos.append((seq, delta))
    fluxo = {a: cap[a] - residual[a] if cap[a] - residual[a] > 0 else 0 for a in cap}
    corte = set(bfs())
    return {"valor": sum(d for _, d in aumentos), "fluxo": fluxo,
            "aumentos": aumentos, "corte": corte}


# ---------------------------------------------------------------------------
# Simplex para redes (Seção 4.3) — fluxo a custo mínimo sem capacidades
# ---------------------------------------------------------------------------

def _fluxos_na_arvore(nos, arvore, b):
    """Fluxos nos arcos da árvore que satisfazem a conservação (sai - entra = b)."""
    idx = {v: k for k, v in enumerate(nos)}
    M = np.zeros((len(nos), len(arvore)))
    for col, (i, j) in enumerate(arvore):
        M[idx[i], col] = 1
        M[idx[j], col] = -1
    x, *_ = np.linalg.lstsq(M, np.array([b[v] for v in nos], dtype=float), rcond=None)
    return {a: float(round(v, 9)) + 0.0 for a, v in zip(arvore, x, strict=True)}


def potenciais(nos, arvore, custos, raiz=None) -> dict:
    """Potenciais nodais com ``u_i - u_j = c_ij`` nos arcos da árvore e ``u_raiz = 0``."""
    raiz = nos[0] if raiz is None else raiz
    u = {raiz: 0.0}
    pendentes = list(arvore)
    while pendentes:
        progresso = False
        for a in list(pendentes):
            i, j = a
            if i in u and j not in u:
                u[j] = u[i] - custos[a]
            elif j in u and i not in u:
                u[i] = u[j] + custos[a]
            elif not (i in u and j in u):
                continue
            pendentes.remove(a)
            progresso = True
        if not progresso:
            raise ValueError("os arcos informados não formam uma árvore geradora conexa")
    if set(u) != set(nos):
        raise ValueError("os arcos informados não formam uma árvore geradora conexa")
    return u


def _caminho_na_arvore(arvore, origem, destino):
    """Caminho (lista de (arco, sentido)) de ``origem`` a ``destino`` na árvore."""
    adj: dict = {}
    for a in arvore:
        i, j = a
        adj.setdefault(i, []).append((j, a, +1))
        adj.setdefault(j, []).append((i, a, -1))
    pred = {origem: None}
    fila = deque([origem])
    while fila:
        v = fila.popleft()
        for w, a, sentido in adj.get(v, []):
            if w not in pred:
                pred[w] = (v, a, sentido)
                fila.append(w)
    passos, v = [], destino
    while pred[v] is not None:
        anterior, a, sentido = pred[v]
        passos.append((a, sentido))
        v = anterior
    return passos[::-1]


def simplex_redes(b: dict, custos: dict, arvore_inicial, max_iter: int = 100) -> dict:
    """Simplex para redes (fluxo a custo mínimo, arcos sem capacidade).

    Parâmetros
    ----------
    b : oferta (> 0) / demanda (< 0) de cada nó; deve somar zero.
    custos : ``{(i, j): c_ij}``.
    arvore_inicial : arcos de uma árvore geradora com fluxos não negativos.

    Retorna
    -------
    Dicionário com ``status``, ``fluxo``, ``custo`` e ``iteracoes`` (árvore,
    fluxos, potenciais, custos relativos, arco que entra, ``theta`` e arco que sai).
    Custo relativo: ``c_ij - u_i + u_j``.
    """
    if abs(sum(b.values())) > 1e-9:
        raise ValueError("ofertas e demandas devem somar zero")
    nos = sorted(b)
    arvore = list(arvore_inicial)
    iteracoes = []
    for _ in range(max_iter):
        x = _fluxos_na_arvore(nos, arvore, b)
        if any(v < -1e-9 for v in x.values()):
            raise ValueError("a árvore inicial não é factível (fluxo negativo)")
        u = potenciais(nos, arvore, custos)
        c_rel = {a: custos[a] - u[a[0]] + u[a[1]] for a in custos if a not in arvore}
        custo = sum(custos[a] * x[a] for a in arvore)
        info = {"arvore": list(arvore), "fluxo": x, "u": u, "c_rel": c_rel,
                "custo": custo, "entra": None, "theta": None, "sai": None}
        iteracoes.append(info)
        negativos = [a for a, v in c_rel.items() if v < -1e-9]
        if not negativos:
            fluxo = {a: x.get(a, 0.0) for a in custos}
            return {"status": "otimo", "fluxo": fluxo, "custo": custo,
                    "iteracoes": iteracoes}
        entra = min(negativos, key=lambda a: (c_rel[a], str(a)))
        i, j = entra
        # ciclo: entra (i -> j) e volta de j a i pela árvore
        ciclo = _caminho_na_arvore(arvore, j, i)
        contrarios = [a for a, sentido in ciclo if sentido == -1]
        if not contrarios:
            return {"status": "ilimitado", "fluxo": None, "custo": None,
                    "iteracoes": iteracoes}
        theta = min(x[a] for a in contrarios)
        sai = min((a for a in contrarios if abs(x[a] - theta) < 1e-9), key=str)
        info.update(entra=entra, theta=theta, sai=sai)
        arvore = [a for a in arvore if a != sai] + [entra]
    raise RuntimeError(f"limite de {max_iter} iterações atingido")
