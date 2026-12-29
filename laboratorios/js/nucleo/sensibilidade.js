/**
 * Análise de sensibilidade (Seção 2.10.3) em aritmética exata, com as mesmas
 * fórmulas de `otimizacao.sensibilidade` (Python). Forma padrão de minimização.
 * Limites ausentes são `null` (±∞).
 */

import { ZERO, fracoes } from "./fracao.js";
import { inversa } from "./simplex.js";

const coluna = (M, j) => M.map((l) => l[j]);
const prodEscalar = (u, v) => u.reduce((s, a, i) => s.add(a.mul(v[i])), ZERO);

/** Vetor multiplicador simplex λ^T = c_B^T B^{-1}. */
export function multiplicadores(A, c, base) {
  const Af = fracoes(A);
  const cf = fracoes(c);
  const Binv = inversa(Af.map((l) => base.map((j) => l[j])));
  return Binv[0].map((_, j) => base.reduce((s, bj, i) => s.add(cf[bj].mul(Binv[i][j])), ZERO));
}

/** Faixa de cada b_i em que B^{-1}(b + δ e_i) >= 0: [{min, max}] (null = sem limite). */
export function faixasRHS(A, b, base) {
  const Af = fracoes(A);
  const bf = fracoes(b);
  const Binv = inversa(Af.map((l) => base.map((j) => l[j])));
  const xB = Binv.map((l) => prodEscalar(l, bf));
  return bf.map((bi, i) => {
    const col = coluna(Binv, i);
    let baixo = null;
    let alto = null;
    col.forEach((v, r) => {
      if (v.sinal > 0) { const d = xB[r].neg().div(v); if (baixo === null || d.gt(baixo)) baixo = d; }
      if (v.sinal < 0) { const d = xB[r].neg().div(v); if (alto === null || d.lt(alto)) alto = d; }
    });
    return { min: baixo === null ? null : bi.add(baixo), max: alto === null ? null : bi.add(alto) };
  });
}

/** Faixa de cada c_j (minimização) em que a base atual continua ótima. */
export function faixasCustos(A, c, base) {
  const Af = fracoes(A);
  const cf = fracoes(c);
  const n = cf.length;
  const Binv = inversa(Af.map((l) => base.map((j) => l[j])));
  const lam = multiplicadores(Af, cf, base);
  const cRel = cf.map((cj, j) => cj.sub(prodEscalar(lam, coluna(Af, j))));
  const alfa = Binv.map((l) => Array.from({ length: n }, (_, j) => prodEscalar(l, coluna(Af, j))));
  const naoBasicas = Array.from({ length: n }, (_, k) => k).filter((k) => !base.includes(k));
  return cf.map((cj, j) => {
    if (!base.includes(j)) return { min: cj.sub(cRel[j]), max: null };
    const linha = alfa[base.indexOf(j)];
    let baixo = null;
    let alto = null;
    for (const k of naoBasicas) {
      if (linha[k].sinal < 0) { const d = cRel[k].div(linha[k]); if (baixo === null || d.gt(baixo)) baixo = d; }
      if (linha[k].sinal > 0) { const d = cRel[k].div(linha[k]); if (alto === null || d.lt(alto)) alto = d; }
    }
    return { min: baixo === null ? null : cj.add(baixo), max: alto === null ? null : cj.add(alto) };
  });
}
