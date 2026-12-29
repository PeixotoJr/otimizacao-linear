"""Testes de otimização inteira, redes e resolução gráfica."""

import numpy as np
import pytest
from otimizacao import dados, redes
from otimizacao.grafico import desenhar, otimo_por_vertices, vertices
from otimizacao.inteira import branch_and_bound, corte_gomory, corte_nas_variaveis_originais
from otimizacao.modelos import ProblemaLinear


class TestBranchAndBound:
    def test_arvore_dos_slides(self):
        r = branch_and_bound(ProblemaLinear.de_dict(dados.carregar("bb_2variaveis")))
        assert r.status == "otimo" and r.z == pytest.approx(23) and r.x.tolist() == [3, 2]
        decisoes = [n.decisao for n in r.nos]
        assert decisoes == ["ramifica em x1", "inteira: nova incumbente", "ramifica em x2",
                            "poda: limitante", "poda: infactível"]
        assert [n.ramo for n in r.nos] == ["raiz", "x1 <= 3", "x1 >= 4", "x2 <= 0",
                                           "x2 >= 1"]

    def test_infactivel(self):
        p = ProblemaLinear("max", [1], [[2], [2]], [">=", "<="], [1, 1.5], inteiras=[True])
        assert branch_and_bound(p).status == "infactivel"

    def test_limite_de_nos(self):
        with pytest.raises(RuntimeError, match="limite"):
            branch_and_bound(ProblemaLinear.de_dict(dados.carregar("bb_2variaveis")),
                             max_nos=2)


class TestGomory:
    def test_corte(self):
        coef, f0 = corte_gomory([0, 1, 0.25, 0.25, 1.5], nao_basicas=[2, 3])
        assert [float(c) for c in coef] == [0, 0, 0.25, 0.25] and float(f0) == 0.5
        g, h = corte_nas_variaveis_originais(coef, f0, [[3, 2], [-3, 2]], [6, 0], [2, 3])
        assert g == pytest.approx([0, 1]) and h == pytest.approx(1)

    def test_linha_inteira(self):
        with pytest.raises(ValueError, match="inteiro"):
            corte_gomory([1, 0, 2], [1])


class TestRedes:
    def test_dijkstra_rejeita_negativo(self):
        with pytest.raises(ValueError, match="não negativos"):
            redes.dijkstra([(1, 2, -1)], 1)

    def test_ford_circuito_negativo(self):
        with pytest.raises(redes.CircuitoNegativo):
            redes.ford([(1, 2, 1), (2, 3, -2), (3, 2, 1)], 1)

    def test_no_inalcancavel(self):
        d, _, _ = redes.dijkstra([(1, 2, 1), (3, 4, 1)], 1)
        assert d[4] == np.inf

    def test_cpm_circuito(self):
        with pytest.raises(ValueError, match="circuito"):
            redes.cpm({"A": (1, ["B"]), "B": (1, ["A"])})

    def test_simplex_redes_validacoes(self):
        with pytest.raises(ValueError, match="somar zero"):
            redes.simplex_redes({1: 1, 2: 0}, {(1, 2): 1}, [(1, 2)])
        with pytest.raises(ValueError, match="árvore"):
            redes.potenciais([1, 2, 3], [(1, 2)], {(1, 2): 1})

    def test_ford_fulkerson_caminho_invalido(self):
        with pytest.raises(ValueError, match="aumentante"):
            redes.ford_fulkerson([("s", "t", 1)], "s", "t", caminhos=[["s", "t"], ["s", "t"]])


class TestGrafico:
    A = [[1, 1], [2, 1], [0, 1]]
    b = [40, 60, 30]

    def test_vertices(self):
        v = {tuple(p) for p in vertices(self.A, self.b).round(9)}
        assert v == {(0, 0), (30, 0), (20, 20), (10, 30), (0, 30)}

    def test_otimo(self):
        x, z = otimo_por_vertices([40, 30], self.A, self.b)
        assert x.tolist() == [20, 20] and z == 1400

    def test_regiao_vazia_e_dimensao(self):
        assert vertices([[1, 1], [-1, -1]], [1, -3]).size == 0
        with pytest.raises(ValueError, match="região factível vazia"):
            otimo_por_vertices([1, 1], [[1, 1], [-1, -1]], [1, -3])
        with pytest.raises(ValueError, match="duas variáveis"):
            vertices([[1, 1, 1]], [1])

    def test_desenhar(self):
        import matplotlib

        matplotlib.use("Agg")
        ax = desenhar([40, 30], self.A, self.b, ["m", "t", "p"], niveis=(1400,))
        assert len(ax.lines) >= 4
