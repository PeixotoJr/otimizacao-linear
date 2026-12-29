"""Testes de dualidade, sensibilidade e dual simplex."""

from fractions import Fraction as F

import numpy as np
import pytest
from otimizacao import dados
from otimizacao.dual_simplex import adicionar_restricao, dual_simplex
from otimizacao.dualidade import construir_dual, folgas_complementares
from otimizacao.modelos import ProblemaLinear, resolver
from otimizacao.sensibilidade import faixas_custos, faixas_rhs, multiplicadores
from otimizacao.simplex import Tabela, simplex_tabelas

A = np.array([[1, 1, 1, 0, 0], [2, 1, 0, 1, 0], [0, 1, 0, 0, 1]], dtype=float)
B = np.array([40, 60, 30], dtype=float)
C = np.array([-40, -30, 0, 0, 0], dtype=float)
BASE = [1, 0, 4]


class TestDual:
    def test_regras_max(self):
        p = ProblemaLinear.de_dict(dados.carregar("inversores"))
        d = construir_dual(p)
        assert d.sentido == "min" and d.tipos == [">=", ">="]
        assert d.sinais == [">=0"] * 3
        assert resolver(d).valor == pytest.approx(resolver(p).valor)

    def test_regras_min_mistas(self):
        p = ProblemaLinear("min", [1, 2, 3], [[1, 1, 0], [0, 1, 1], [1, 0, 1]],
                           [">=", "=", "<="], [2, 3, 4], sinais=[">=0", "livre", "<=0"])
        d = construir_dual(p)
        assert d.sinais == [">=0", "livre", "<=0"]
        assert d.tipos == ["<=", "=", ">="]
        rp, rd = resolver(p), resolver(d)
        # primal ilimitado <=> dual infactível (x3 <= 0 com custo positivo é ilimitado)
        assert (rp.status, rd.status) == ("ilimitado", "infactivel")
        q = ProblemaLinear("min", [1, 2, -3], p.A, p.tipos, p.b, sinais=p.sinais)
        rq, rdq = resolver(q), resolver(construir_dual(q))
        assert rq.status == rdq.status == "otimo"
        assert rdq.valor == pytest.approx(rq.valor)

    def test_dual_do_dual(self):
        p = ProblemaLinear.de_dict(dados.carregar("inversores"))
        dd = construir_dual(construir_dual(p))
        assert dd.sentido == p.sentido and dd.tipos == p.tipos
        assert np.allclose(dd.A, p.A) and np.allclose(dd.c, p.c)

    def test_folgas_complementares(self):
        p = ProblemaLinear.de_dict(dados.carregar("inversores"))
        assert folgas_complementares(p, [20, 20], [20, 10, 0])["satisfeitas"]
        assert not folgas_complementares(p, [20, 20], [0, 20, 0])["satisfeitas"]


class TestSensibilidade:
    def test_multiplicadores(self):
        assert multiplicadores(A, C, BASE) == pytest.approx([-20, -10, 0])

    def test_faixas_rhs(self):
        assert faixas_rhs(A, B, BASE) == [(30, 45), (50, 80), (20, np.inf)]

    def test_faixas_custos(self):
        fx = faixas_custos(A, C, BASE)
        assert fx[0] == pytest.approx((-60, -30))   # lucro de x1 entre 30 e 60
        assert fx[1] == pytest.approx((-40, -20))   # lucro de x2 entre 20 e 40
        assert fx[2] == pytest.approx((-20, np.inf))


class TestDualSimplex:
    def tabela_otima(self):
        return simplex_tabelas(A.astype(int), B.astype(int), C.astype(int),
                               [2, 3, 4]).iteracoes[-1]

    def test_reotimizacao(self):
        tab = adicionar_restricao(self.tabela_otima(), [1, 0, 0, 0, 0], 15)
        assert tab.linhas[-1] == [0, 0, 1, -1, 0, 1, -5]
        r = dual_simplex(tab)
        assert r.status == "otimo" and r.f == -1350 and r.x[:2] == [15, 25]
        assert len(r.iteracoes) == 2

    def test_primal_infactivel(self):
        # x1 >= 25 e x1 <= 20 na tabela ótima: x1 <= 20 já vale; impomos x1 + x2 <= -1
        tab = adicionar_restricao(self.tabela_otima(), [1, 1, 0, 0, 0], -1)
        assert dual_simplex(tab).status == "infactivel"

    def test_exige_dual_factivel(self):
        t = Tabela([0], [[F(1), F(1), F(1)]], [F(0), F(-1)], F(0))
        with pytest.raises(ValueError, match="dual factível"):
            dual_simplex(t)

    def test_tamanho_coef(self):
        with pytest.raises(ValueError, match="elementos"):
            adicionar_restricao(self.tabela_otima(), [1, 0], 15)
