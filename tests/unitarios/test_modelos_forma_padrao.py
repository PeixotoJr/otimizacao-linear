"""Testes de ``otimizacao.modelos``, ``otimizacao.forma_padrao`` e ``otimizacao.dados``."""

import numpy as np
import pytest
from otimizacao import dados
from otimizacao.forma_padrao import para_forma_padrao
from otimizacao.modelos import ProblemaLinear, resolver


def guia():
    return ProblemaLinear.de_dict(dados.carregar("inversores"))


class TestProblemaLinear:
    def test_de_dict(self):
        p = guia()
        assert (p.m, p.n) == (3, 2)
        assert p.restricoes == ["montagem", "teste", "placa"]

    @pytest.mark.parametrize(
        "kwargs, msg",
        [
            ({"c": [1, 2, 3]}, "c tem"),
            ({"b": [1]}, "b tem"),
            ({"tipos": ["<=", "!="]}, "tipos"),
            ({"sentido": "maximizar"}, "sentido"),
            ({"A": [[1, np.nan], [1, 1]]}, "ausentes"),
            ({"sinais": [">=0"]}, "sinais"),
        ],
    )
    def test_validacao_de_dados(self, kwargs, msg):
        base = {"sentido": "max", "c": [1, 1], "A": [[1, 0], [0, 1]],
                "tipos": ["<=", "<="], "b": [1, 1]}
        base.update(kwargs)
        with pytest.raises(ValueError, match=msg):
            ProblemaLinear(**base)

    def test_com_restricao_nao_altera_original(self):
        p = guia()
        q = p.com_restricao([1, 0], "<=", 15, "nova")
        assert p.m == 3 and q.m == 4 and q.restricoes[-1] == "nova"


class TestResolver:
    def test_exemplo_guia(self):
        r = resolver(guia())
        assert r.status == "otimo"
        assert r.valor == pytest.approx(1400)
        assert r.x == pytest.approx([20, 20])
        assert r.duais == pytest.approx([20, 10, 0])
        assert r.folgas == pytest.approx([0, 0, 10])

    def test_infactivel(self):
        p = ProblemaLinear("min", [1, 1], [[1, 1], [1, 1]], ["<=", ">="], [2, 5])
        assert resolver(p).status == "infactivel"

    def test_ilimitado(self):
        p = ProblemaLinear("max", [1, 1], [[1, -1]], ["<="], [1])
        assert resolver(p).status == "ilimitado"

    def test_inteiro_e_relaxacao(self):
        p = ProblemaLinear.de_dict(dados.carregar("bb_2variaveis"))
        assert resolver(p).valor == pytest.approx(23)
        assert resolver(p, relaxar=True).valor == pytest.approx(23.75)

    def test_duais_minimizacao_com_igualdade(self):
        # min x1 + 2x2 s.a. x1 + x2 = 4, x1 <= 3  -> x = (3, 1), f = 5
        p = ProblemaLinear("min", [1, 2], [[1, 1], [1, 0]], ["=", "<="], [4, 3])
        r = resolver(p)
        assert r.valor == pytest.approx(5)
        # df/db: +1 unidade em b1 -> +2 (x2 aumenta); +1 em b2 -> -1
        assert r.duais == pytest.approx([2, -1])


class TestFormaPadrao:
    def test_exemplo_guia(self):
        fp = para_forma_padrao(guia())
        assert fp.colunas == ["x1", "x2", "f1", "f2", "f3"]
        assert fp.c.tolist() == [-40, -30, 0, 0, 0]
        assert fp.A.tolist() == [[1, 1, 1, 0, 0], [2, 1, 0, 1, 0], [0, 1, 0, 0, 1]]
        assert fp.sinal_objetivo == -1

    def test_livre_excesso_igualdade_b_negativo(self):
        p = ProblemaLinear("max", [2, -1], [[1, 1], [1, -1], [1, 0]], [">=", "=", "<="],
                           [2, -1, 3], sinais=[">=0", "livre"])
        fp = para_forma_padrao(p)
        assert fp.colunas == ["x1", "x2+", "x2-", "e1", "f3"]
        assert (fp.b >= 0).all()
        assert fp.folgas == [3, None, 4]
        ref = resolver(p)
        pad = resolver(ProblemaLinear("min", fp.c, fp.A, ["="] * 3, fp.b))
        assert fp.valor_original(pad.valor) == pytest.approx(ref.valor)
        assert fp.recuperar(pad.x) == pytest.approx(ref.x)

    def test_variavel_nao_positiva(self):
        p = ProblemaLinear("min", [1], [[1]], [">="], [-2], sinais=["<=0"])
        fp = para_forma_padrao(p)
        pad = resolver(ProblemaLinear("min", fp.c, fp.A, ["="], fp.b))
        assert fp.recuperar(pad.x) == pytest.approx([-2])


class TestDados:
    def test_listar_e_carregar(self):
        nomes = dados.listar()
        assert "inversores" in nomes and len(nomes) >= 19
        for nome in nomes:
            d = dados.carregar(nome)
            assert d["descricao"] and d["origem"] and d["topicos"]

    def test_instancia_inexistente(self):
        with pytest.raises(FileNotFoundError, match="Disponíveis"):
            dados.carregar("nao_existe")

    def test_livro_ausente(self, monkeypatch):
        monkeypatch.setenv("OTL_SEM_DADOS_LIVRO", "1")
        with pytest.raises(FileNotFoundError, match="não são distribuídos"):
            dados.carregar_livro("mrp_secao_1_3")
