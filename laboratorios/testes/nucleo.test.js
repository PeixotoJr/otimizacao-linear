/**
 * Testes do núcleo de cálculo dos laboratórios contra valores gerados em Python
 * (scripts/gerar_referencias_labs.py: pacote `otimizacao`, HiGHS e NetworkX).
 * Executar:  node --test laboratorios/testes/
 */

import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import { Fracao } from "../js/nucleo/fracao.js";
import {
  simplexTabelas, simplexRevisado, duasFases, dualSimplex, adicionarRestricao, ErroSimplex,
  passoRevisado,
} from "../js/nucleo/simplex.js";
import { resolverPL } from "../js/nucleo/pl.js";
import { faixasRHS, faixasCustos, multiplicadores } from "../js/nucleo/sensibilidade.js";
import { branchAndBound, corteGomory, corteNasOriginais } from "../js/nucleo/inteira.js";
import { vertices, resolverGrafico, regiaoNaJanela } from "../js/nucleo/geometria.js";
import { dijkstra, ford, fordFulkerson, kruskal, caminho, CircuitoNegativo } from "../js/nucleo/grafos.js";

const REF = JSON.parse(readFileSync(new URL("./referencias.json", import.meta.url), "utf-8"));
const txt = (m) => (Array.isArray(m) ? m.map(txt) : m === null ? null : m.toString());
const perto = (a, b, tol = 1e-7) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), `${a} != ${b}`);

test("Fracao: aritmética, parsing e representação", () => {
  const a = Fracao.de("3/4");
  assert.equal(a.add("1/4").toString(), "1");
  assert.equal(Fracao.de("0,25").toString(), "1/4");
  assert.equal(Fracao.de(-2.5).toString(), "-5/2");
  assert.equal(Fracao.de("-7/2").piso().toString(), "-4");
  assert.equal(Fracao.de("-7/2").frac().toString(), "1/2");
  assert.equal(Fracao.de("-1/2").latex(), "-\\tfrac{1}{2}");
  assert.throws(() => Fracao.de("abc"), SyntaxError);
  assert.throws(() => Fracao.de(1).div(0), RangeError);
});

for (const regra of ["dantzig", "bland"]) {
  test(`simplex em tabelas do exemplo-guia (${regra}) = Python`, () => {
    const g = REF.guia;
    const r = simplexTabelas(g.A, g.b, g.c, g.base, { regra });
    const esp = g[regra];
    assert.equal(r.status, esp.status);
    assert.equal(r.f.toString(), esp.f);
    assert.equal(r.iteracoes.length, esp.tabelas.length);
    r.iteracoes.forEach((t, i) => {
      const e = esp.tabelas[i];
      assert.deepEqual(t.base, e.base);
      assert.deepEqual(txt(t.linhas), e.linhas);
      assert.deepEqual(txt(t.cRel), e.cRel);
      assert.equal(t.menosF.toString(), e.menosF);
      assert.equal(t.entra, e.entra);
      assert.equal(t.sai, e.sai);
    });
  });
}

test("simplex revisado do exemplo-guia = passo_revisado (Python)", () => {
  const g = REF.guia;
  const r = simplexRevisado(g.A, g.b, g.c, g.base);
  assert.equal(r.iteracoes.length, g.revisado.length);
  r.iteracoes.forEach((p, i) => {
    const e = g.revisado[i];
    assert.deepEqual(p.base, e.base);
    assert.deepEqual(p.xB.map((v) => v.valor()), e.x_B);
    assert.deepEqual(p.lam.map((v) => v.valor() + 0), e.lam);
    for (const [j, v] of Object.entries(e.c_rel)) perto(p.cRel[j].valor(), v);
    assert.equal(p.status, e.status);
    if (e.status === "continua") {
      assert.equal(p.k, e.k);
      assert.equal(p.l, e.l);
      perto(p.passo.valor(), e.passo);
      assert.deepEqual(p.y.map((v) => v.valor() + 0), e.y);
    }
  });
});

test("enumeração de soluções básicas = Python", () => {
  const g = REF.guia;
  for (const s of REF.guia.basicas) {
    const p = passoRevisado(g.A, g.b, g.c, s.base);
    const x = Array(5).fill(0);
    s.base.forEach((j, i) => { x[j] = p.xB[i].valor(); });
    x.forEach((v, j) => perto(v, s.x[j]));
    assert.equal(p.xB.every((v) => v.sinal >= 0), s.factivel);
  }
});

test("dual simplex após x1 <= 15 = Python", () => {
  const g = REF.guia;
  const otima = simplexTabelas(g.A, g.b, g.c, g.base).iteracoes.at(-1);
  const nova = adicionarRestricao(otima, g.dualSimplex.coef, g.dualSimplex.rhs);
  assert.deepEqual(txt(nova.linhas), g.dualSimplex.inicial.linhas);
  const r = dualSimplex(nova);
  assert.equal(r.status, g.dualSimplex.status);
  assert.equal(r.f.toString(), g.dualSimplex.f);
  assert.deepEqual(txt(r.x), g.dualSimplex.x);
  r.iteracoes.forEach((t, i) => {
    assert.deepEqual(txt(t.linhas), g.dualSimplex.tabelas[i].linhas);
    assert.deepEqual(txt(t.cRel), g.dualSimplex.tabelas[i].cRel);
  });
});

test("ciclagem: Dantzig cicla no exemplo de Beale; Bland termina", () => {
  const be = REF.beale;
  assert.ok(be.dantzigCicla);
  assert.throws(() => simplexTabelas(be.A, be.b, be.c, be.base, { maxIter: 50 }), ErroSimplex);
  const r = simplexTabelas(be.A, be.b, be.c, be.base, { regra: "bland" });
  assert.equal(r.f.toString(), be.bland.f);
  assert.equal(r.iteracoes.length, be.bland.iteracoes);
});

test("duas fases: exemplo da Fase I = Python", () => {
  const f = REF.faseI;
  const r = duasFases(f.A, f.b, f.c);
  assert.equal(r.status, f.status);
  assert.equal(r.f.toString(), f.f);
  assert.deepEqual(txt(r.x), f.x);
});

test("duas fases e PL geral contra HiGHS em 50 instâncias aleatórias", () => {
  for (const caso of REF.aleatorios) {
    if (caso.problema) {
      const r = resolverPL(caso.problema);
      assert.equal(r.status, caso.status, `semente ${caso.semente}`);
      perto(r.valor.valor(), caso.valor);
    } else {
      const r = duasFases(caso.A, caso.b, caso.c);
      assert.equal(r.status, caso.status, `semente ${caso.semente}`);
      if (caso.status === "otimo") perto(r.f.valor(), caso.f);
    }
  }
});

test("branch-and-bound: árvore dos slides = Python", () => {
  const e = REF.inteira.bb_2variaveis;
  const r = branchAndBound(e.problema);
  assert.equal(r.z.valor(), e.z);
  assert.deepEqual(r.nos.map((n) => n.decisao), e.nos.map((n) => n.decisao));
  assert.deepEqual(r.nos.map((n) => n.ramo), e.nos.map((n) => n.ramo));
  r.nos.forEach((n, i) => { if (n.z) perto(n.z.valor(), e.nos[i].z); });
});

test("branch-and-bound: mochila e 15 instâncias aleatórias = Python", () => {
  const mo = REF.inteira.mochila;
  const r = branchAndBound(mo.problema);
  assert.equal(r.z.valor(), mo.z);
  assert.deepEqual(r.nos.map((n) => n.decisao), mo.decisoes);
  for (const caso of REF.inteira.aleatorios) {
    const rr = branchAndBound(caso.problema);
    perto(rr.z.valor(), caso.z);
    assert.equal(rr.nos.length, caso.nos);
  }
});

test("corte de Gomory = Python (x2 <= 1)", () => {
  const go = REF.inteira.gomory;
  const { coef, f0 } = corteGomory(go.linha, go.naoBasicas);
  assert.deepEqual(txt(coef), go.coef);
  assert.equal(f0.toString(), go.f0);
  const { g, h } = corteNasOriginais(coef, f0, go.problema.A, go.problema.b, [2, 3]);
  assert.deepEqual(g.map((v) => v.valor() + 0), go.g);
  assert.equal(h.valor(), go.h);
});

test("geometria: vértices e ótimo do exemplo-guia; casos especiais", () => {
  const R = [
    { a: [1, 1], tipo: "<=", b: 40 }, { a: [2, 1], tipo: "<=", b: 60 }, { a: [0, 1], tipo: "<=", b: 30 },
  ];
  assert.equal(vertices(R).length, 5);
  const r = resolverGrafico([40, 30], R);
  assert.deepEqual(r.x, [20, 20]);
  assert.equal(r.z, 1400);
  assert.equal(r.otimosMultiplos, false);
  assert.equal(resolverGrafico([30, 30], R).otimosMultiplos, true);
  assert.equal(resolverGrafico([1, 1], [{ a: [1, -1], tipo: "<=", b: 2 }]).status, "ilimitado");
  assert.equal(resolverGrafico([1, 1], [{ a: [1, 1], tipo: "<=", b: 2 }, { a: [1, 1], tipo: ">=", b: 5 }]).status, "infactivel");
  assert.equal(resolverGrafico([-1, -1], [{ a: [1, -1], tipo: "<=", b: 2 }]).status, "otimo");
  assert.ok(regiaoNaJanela(R, 50, 50).length >= 5);
});

test("Dijkstra (origens 1 e 3), Ford, Kruskal e Ford-Fulkerson = Python", () => {
  const G = REF.grafos;
  for (const [origem, e] of Object.entries(G.dijkstra)) {
    const r = dijkstra(e.arcos, Number(origem));
    for (const [v, dv] of Object.entries(e.d)) assert.equal(r.d[v], dv === null ? Infinity : dv);
    assert.deepEqual(r.iteracoes.map((i) => i.permanente), e.ordem);
    if (e.caminho6) assert.deepEqual(caminho(r.pred, 6), e.caminho6);
  }
  const f = ford(G.ford.arcos, 1);
  for (const [v, dv] of Object.entries(G.ford.d)) assert.equal(f.d[v], dv);
  assert.throws(() => dijkstra(G.ford.arcos, 1), RangeError);
  assert.throws(() => ford([[1, 2, 1], [2, 3, -2], [3, 2, 1]], 1), CircuitoNegativo);
  const k = kruskal(G.kruskal.arestas);
  assert.equal(k.custo, G.kruskal.custo);
  const fm = G.fluxoMaximo;
  for (const [nome, cams] of [["aula", fm.caminhosAula], ["bfs", []]]) {
    const r = fordFulkerson(fm.arcos, "s", "t", cams);
    assert.equal(r.valor, fm[nome].valor);
    assert.deepEqual([...r.corte].sort(), fm[nome].corte);
    assert.deepEqual(r.aumentos.map((a) => [a.caminho, a.delta]), fm[nome].aumentos);
  }
});

test("sensibilidade: λ e faixas de b e c = Python (guia + 12 aleatórias)", () => {
  const val = (v) => (v === null ? null : v.valor());
  for (const caso of REF.sensibilidade) {
    multiplicadores(caso.A, caso.c, caso.base).forEach((v, i) => perto(v.valor(), caso.lam[i]));
    faixasRHS(caso.A, caso.b, caso.base).forEach((f, i) => {
      for (const [k, lado] of [[0, "min"], [1, "max"]]) {
        const e = caso.rhs[i][k];
        if (e === null) assert.equal(f[lado], null); else perto(val(f[lado]), e);
      }
    });
    faixasCustos(caso.A, caso.c, caso.base).forEach((f, j) => {
      for (const [k, lado] of [[0, "min"], [1, "max"]]) {
        const e = caso.custos[j][k];
        if (e === null) assert.equal(f[lado], null); else perto(val(f[lado]), e);
      }
    });
  }
});
