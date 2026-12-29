"""Testes do módulo ``otimizacao.simplex``, incluindo casos extremos."""

from fractions import Fraction as F

import numpy as np
import pytest
from otimizacao.simplex import (
    ErroSimplex,
    duas_fases,
    enumerar_solucoes_basicas,
    passo_revisado,
    simplex_revisado,
    simplex_tabelas,
    solucao_basica,
)

A = [[1, 1, 1, 0, 0], [2, 1, 0, 1, 0], [0, 1, 0, 0, 1]]
B = [40, 60, 30]
C = [-40, -30, 0, 0, 0]

# Exemplo clássico de ciclagem (Beale): cicla com a regra de Dantzig.
A_BEALE = [[F(1, 4), -8, -1, 9, 1, 0, 0], [F(1, 2), -12, F(-1, 2), 3, 0, 1, 0],
           [0, 0, 1, 0, 0, 0, 1]]
B_BEALE = [0, 0, 1]
C_BEALE = [F(-3, 4), 20, F(-1, 2), 6, 0, 0, 0]


class TestSolucoesBasicas:
    def test_solucao_basica(self):
        assert solucao_basica(A, B, [1, 0, 4]).tolist() == [20, 20, 0, 0, 10]

    def test_base_singular(self):
        with pytest.raises(np.linalg.LinAlgError):
            solucao_basica([[1, 2, 1], [2, 4, 0]], [1, 2], [0, 1])

    def test_tamanho_da_base(self):
        with pytest.raises(ValueError, match="3 colunas"):
            solucao_basica(A, B, [0, 1])

    def test_enumeracao(self):
        sol = enumerar_solucoes_basicas(A, B, C)
        assert len(sol) == 9
        assert sum(s["factivel"] for s in sol) == 5
        assert min(s["f"] for s in sol if s["factivel"]) == -1400


class TestSimplex:
    def test_passo_revisado_inicial(self):
        info = passo_revisado(A, B, C, [2, 3, 4])
        assert info["k"] == 0 and info["l"] == 1 and info["passo"] == 30

    def test_revisado_exemplo_guia(self):
        r = simplex_revisado(A, B, C, [2, 3, 4])
        assert r.status == "otimo" and r.f == pytest.approx(-1400)
        assert len(r.iteracoes) == 3

    def test_tabelas_exatas(self):
        r = simplex_tabelas(A, B, C, [2, 3, 4])
        final = r.iteracoes[-1]
        assert final.c_rel == [0, 0, 20, 10, 0] and final.menos_f == 1400
        assert r.iteracoes[1].linhas[0] == [0, F(1, 2), 1, F(-1, 2), 0, 10]

    def test_base_inicial_infactivel(self):
        with pytest.raises(ValueError, match="factível"):
            simplex_revisado(A, B, C, [0, 3, 4])   # x4 = -20
        with pytest.raises(ValueError, match="factível"):
            simplex_tabelas(A, B, C, [0, 3, 4])

    def test_ilimitado(self):
        # min -x1 s.a. x1 - x2 + s = 1
        assert simplex_tabelas([[1, -1, 1]], [1], [-1, 0, 0], [2]).status == "ilimitado"
        assert simplex_revisado([[1, -1, 1]], [1], [-1, 0, 0], [2]).status == "ilimitado"

    def test_otimos_multiplos(self):
        # max x1 + x2 s.a. x1 + x2 <= 4 (forma padrão)
        r = simplex_tabelas([[1, 1, 1]], [4], [-1, -1, 0], [2])
        assert r.status == "otimo" and r.otimos_multiplos

    def test_degenerada(self):
        # vértice degenerado: x1 + x2 <= 2, x1 <= 2, x2 <= 0
        A_deg = [[1, 1, 1, 0, 0], [1, 0, 0, 1, 0], [0, 1, 0, 0, 1]]
        r = simplex_tabelas(A_deg, [2, 2, 0], [-1, -1, 0, 0, 0], [2, 3, 4])
        assert r.status == "otimo" and r.f == -2
        assert any(t.linhas[i][-1] == 0 for t in r.iteracoes for i in range(3))

    def test_ciclagem_dantzig_e_bland(self):
        with pytest.raises(ErroSimplex, match="ciclagem"):
            simplex_tabelas(A_BEALE, B_BEALE, C_BEALE, [4, 5, 6], max_iter=50)
        r = simplex_tabelas(A_BEALE, B_BEALE, C_BEALE, [4, 5, 6], regra="bland")
        assert r.status == "otimo" and r.f == F(-5, 4)


class TestDuasFases:
    def test_exemplo(self):
        r = duas_fases([[1, 2, -1, 0], [3, 1, 0, -1]], [4, 6], [1, 1, 0, 0])
        assert r.status == "otimo" and r.f == F(14, 5)
        assert r.x[:2] == [F(8, 5), F(6, 5)]

    def test_infactivel(self):
        assert duas_fases([[1, 1, 1, 0], [1, 1, 0, -1]], [2, 5], [1, 1, 0, 0]).status \
            == "infactivel"

    def test_sistema_inconsistente(self):
        assert duas_fases([[1, 1], [2, 2]], [2, 5], [1, 1]).status == "infactivel"

    def test_restricao_redundante_posto_incompleto(self):
        r = duas_fases([[1, 1], [2, 2]], [2, 4], [1, 2])
        assert r.status == "otimo" and r.x == [2, 0]

    def test_b_negativo(self):
        # -x1 - x2 = -3 equivale a x1 + x2 = 3
        r = duas_fases([[-1, -1]], [-3], [2, 1])
        assert r.status == "otimo" and r.f == 3

    def test_ilimitado(self):
        assert duas_fases([[1, -1, 1]], [1], [-1, 0, 0]).status == "ilimitado"
