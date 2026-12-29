/**
 * Método simplex em aritmética exata, na notação de Arenales et al. (2011), Cap. 2.
 *
 * Forma padrão: minimizar c^T x sujeito a A x = b, x >= 0.
 * Mesmas regras de escolha que `otimizacao.simplex` (Python):
 *   - Dantzig: menor custo relativo; empate pelo menor índice.
 *   - Bland: menor índice com custo relativo negativo; na razão mínima, empate
 *     pela variável básica de menor índice.
 *   - Dantzig, razão mínima empatada: primeira linha.
 */

import { Fracao, ZERO, UM, fracoes } from "./fracao.js";

export class ErroSimplex extends Error {}

/** Pivoteia `linhas` (cada linha termina com o lado direito) em (r, k). */
export function pivotear(linhas, r, k) {
  const piv = linhas[r][k];
  if (piv.zero) throw new ErroSimplex("pivô nulo");
  linhas[r] = linhas[r].map((v) => v.div(piv));
  for (let i = 0; i < linhas.length; i++) {
    if (i !== r && !linhas[i][k].zero) {
      const f = linhas[i][k];
      linhas[i] = linhas[i].map((a, j) => a.sub(f.mul(linhas[r][j])));
    }
  }
}

/** Fotografia de uma tabela: base, linhas, custos relativos e -f. */
export function fotografar(linhas, base, c) {
  const n = c.length;
  const cRel = [];
  for (let j = 0; j < n; j++) {
    let s = c[j];
    base.forEach((bj, i) => { s = s.sub(c[bj].mul(linhas[i][j])); });
    cRel.push(s);
  }
  let menosF = ZERO;
  base.forEach((bj, i) => { menosF = menosF.sub(c[bj].mul(linhas[i][n])); });
  const x = Array.from({ length: n }, () => ZERO);
  base.forEach((bj, i) => { x[bj] = linhas[i][n]; });
  return { base: [...base], linhas: linhas.map((l) => [...l]), cRel, menosF, x, entra: null, sai: null };
}

/** Escreve o sistema na partição dada (B^{-1}[A b]); lança erro se singular. */
export function tabelaNaBase(A, b, base) {
  const m = b.length;
  const linhas = A.map((l, i) => [...fracoes(l), Fracao.de(b[i])]);
  base.forEach((j, i) => {
    if (linhas[i][j].zero) {
      let troca = -1;
      for (let r = i + 1; r < m; r++) if (!linhas[r][j].zero) { troca = r; break; }
      if (troca < 0) throw new ErroSimplex("partição básica singular");
      [linhas[i], linhas[troca]] = [linhas[troca], linhas[i]];
    }
    pivotear(linhas, i, j);
  });
  return linhas;
}

/** Variável que entra segundo a regra; null se a tabela é ótima. */
export function escolherEntrada(t, regra = "dantzig") {
  const naoBasicas = t.cRel.map((_, j) => j).filter((j) => !t.base.includes(j));
  const negativos = naoBasicas.filter((j) => t.cRel[j].sinal < 0);
  if (!negativos.length) return null;
  if (regra === "bland") return Math.min(...negativos);
  return negativos.reduce((a, j) => (t.cRel[j].lt(t.cRel[a]) ? j : a));
}

/** Razões x_B_i / y_i para y_i > 0 (null onde não se aplica). */
export function razoes(t, k) {
  const n = t.cRel.length;
  return t.linhas.map((l) => (l[k].sinal > 0 ? l[n].div(l[k]) : null));
}

/** Linha que sai pela razão mínima; null se ilimitado. */
export function escolherSaida(t, k, regra = "dantzig") {
  const r = razoes(t, k);
  const validos = r.map((v, i) => i).filter((i) => r[i] !== null);
  if (!validos.length) return null;
  const menor = validos.reduce((a, i) => (r[i].lt(r[a]) ? i : a));
  const empatados = validos.filter((i) => r[i].eq(r[menor]));
  if (regra === "bland") return empatados.reduce((a, i) => (t.base[i] < t.base[a] ? i : a));
  return empatados[0];
}

/**
 * Simplex em tabelas a partir de uma partição básica factível.
 * @returns {{status: string, iteracoes: object[], x: Fracao[]|null, f: Fracao|null,
 *           base: number[], otimosMultiplos: boolean}}
 */
export function simplexTabelas(A, b, c, base, { regra = "dantzig", maxIter = 500 } = {}) {
  const cf = fracoes(c);
  const linhas = tabelaNaBase(A, b, base);
  const n = cf.length;
  if (linhas.some((l) => l[n].sinal < 0)) throw new ErroSimplex("a partição básica inicial não é factível");
  const bAtual = [...base];
  const iteracoes = [];
  for (let it = 0; it < maxIter; it++) {
    const t = fotografar(linhas, bAtual, cf);
    iteracoes.push(t);
    const k = escolherEntrada(t, regra);
    if (k === null) {
      const multiplos = t.cRel.some((v, j) => !bAtual.includes(j) && v.zero);
      return { status: "otimo", iteracoes, x: t.x, f: t.menosF.neg(), base: bAtual, otimosMultiplos: multiplos };
    }
    t.entra = k;
    t.razoes = razoes(t, k);
    const r = escolherSaida(t, k, regra);
    if (r === null) return { status: "ilimitado", iteracoes, x: null, f: null, base: bAtual, otimosMultiplos: false };
    t.sai = bAtual[r];
    t.linhaPivo = r;
    pivotear(linhas, r, k);
    bAtual[r] = k;
  }
  const erro = new ErroSimplex(`limite de ${maxIter} iterações atingido (possível ciclagem)`);
  erro.iteracoes = iteracoes;
  throw erro;
}

/** Inversa exata por Gauss-Jordan. */
export function inversa(M) {
  const m = M.length;
  const aum = M.map((l, i) => [...fracoes(l), ...Array.from({ length: m }, (_, j) => (i === j ? UM : ZERO))]);
  for (let k = 0; k < m; k++) {
    let p = k;
    while (p < m && aum[p][k].zero) p++;
    if (p === m) throw new ErroSimplex("matriz singular");
    [aum[k], aum[p]] = [aum[p], aum[k]];
    const piv = aum[k][k];
    aum[k] = aum[k].map((v) => v.div(piv));
    for (let i = 0; i < m; i++) {
      if (i !== k && !aum[i][k].zero) {
        const f = aum[i][k];
        aum[i] = aum[i].map((v, j) => v.sub(f.mul(aum[k][j])));
      }
    }
  }
  return aum.map((l) => l.slice(m));
}

const mulMatVet = (M, v) => M.map((l) => l.reduce((s, a, j) => s.add(a.mul(v[j])), ZERO));
const mulVetMat = (v, M) => M[0].map((_, j) => M.reduce((s, l, i) => s.add(v[i].mul(l[j])), ZERO));

/**
 * Uma iteração do simplex revisado (Seção 2.6): x_B, λ, custos relativos,
 * direção simplex y, razões e passo ε̂. Mesmo formato que `passo_revisado`.
 */
export function passoRevisado(A, b, c, base, regra = "dantzig") {
  const Af = fracoes(A);
  const bf = fracoes(b);
  const cf = fracoes(c);
  const n = cf.length;
  const B = Af.map((l) => base.map((j) => l[j]));
  const Binv = inversa(B);
  const xB = mulMatVet(Binv, bf);
  const lam = mulVetMat(base.map((j) => cf[j]), Binv);
  const coluna = (j) => Af.map((l) => l[j]);
  const cRel = Array.from({ length: n }, (_, j) =>
    base.includes(j) ? ZERO : cf[j].sub(lam.reduce((s, li, i) => s.add(li.mul(Af[i][j])), ZERO)));
  const f = base.reduce((s, j, i) => s.add(cf[j].mul(xB[i])), ZERO);
  const info = { base: [...base], xB, lam, cRel, f, k: null, y: null, razoes: null, passo: null, l: null };
  const negativos = cRel.map((_, j) => j).filter((j) => !base.includes(j) && cRel[j].sinal < 0);
  if (!negativos.length) return { ...info, status: "otimo" };
  const k = regra === "bland" ? Math.min(...negativos) : negativos.reduce((a, j) => (cRel[j].lt(cRel[a]) ? j : a));
  const y = mulMatVet(Binv, coluna(k));
  const rz = y.map((yi, i) => (yi.sinal > 0 ? xB[i].div(yi) : null));
  const validos = rz.map((_, i) => i).filter((i) => rz[i] !== null);
  if (!validos.length) return { ...info, k, y, razoes: rz, status: "ilimitado" };
  const l = validos.reduce((a, i) => (rz[i].lt(rz[a]) ? i : a));
  return { ...info, k, y, razoes: rz, passo: rz[l], l, status: "continua" };
}

/** Simplex revisado completo; devolve a lista de iterações de `passoRevisado`. */
export function simplexRevisado(A, b, c, base, { regra = "dantzig", maxIter = 500 } = {}) {
  let bAtual = [...base];
  const iteracoes = [];
  const xB0 = mulMatVet(inversa(fracoes(A).map((l) => bAtual.map((j) => l[j]))), fracoes(b));
  if (xB0.some((v) => v.sinal < 0)) throw new ErroSimplex("a partição básica inicial não é factível");
  for (let it = 0; it < maxIter; it++) {
    const p = passoRevisado(A, b, c, bAtual, regra);
    iteracoes.push(p);
    if (p.status !== "continua") return { status: p.status, iteracoes, f: p.status === "otimo" ? p.f : null };
    bAtual = [...bAtual];
    bAtual[p.l] = p.k;
  }
  throw new ErroSimplex(`limite de ${maxIter} iterações atingido (possível ciclagem)`);
}

/** Índices de linhas linearmente independentes de [A b] e se o sistema é consistente. */
function linhasIndependentes(A, b) {
  const linhas = A.map((l, i) => [...fracoes(l), Fracao.de(b[i])]);
  const n = A[0].length;
  const escolhidas = [];
  const ref = [];
  linhas.forEach((orig, i) => {
    let l = [...orig];
    for (const [p, lr] of ref) {
      if (!l[p].zero) { const f = l[p]; l = l.map((v, j) => v.sub(f.mul(lr[j]))); }
    }
    const p = l.slice(0, n).findIndex((v) => !v.zero);
    if (p < 0) { if (!l[n].zero) escolhidas.inconsistente = true; return; }
    const piv = l[p];
    ref.push([p, l.map((v) => v.div(piv))]);
    escolhidas.push(i);
  });
  return escolhidas;
}

/**
 * Método das duas fases (Seção 2.8). Linhas com b < 0 são multiplicadas por -1;
 * linhas redundantes são removidas. Devolve as tabelas das duas fases.
 */
export function duasFases(A, b, c, { regra = "dantzig", maxIter = 500 } = {}) {
  const sel = linhasIndependentes(A, b);
  const n = A[0].length;
  if (sel.inconsistente) return { status: "infactivel", fase1: [], fase2: [], removidas: [] };
  const removidas = A.map((_, i) => i).filter((i) => !sel.includes(i));
  let A2 = sel.map((i) => fracoes(A[i]));
  let b2 = sel.map((i) => Fracao.de(b[i]));
  A2 = A2.map((l, i) => (b2[i].sinal < 0 ? l.map((v) => v.neg()) : l));
  b2 = b2.map((v) => (v.sinal < 0 ? v.neg() : v));
  const m = b2.length;
  const Aart = A2.map((l, i) => [...l, ...Array.from({ length: m }, (_, j) => (i === j ? UM : ZERO))]);
  const cArt = [...Array(n).fill(ZERO), ...Array(m).fill(UM)];
  const baseArt = Array.from({ length: m }, (_, i) => n + i);
  const f1 = simplexTabelas(Aart, b2, cArt, baseArt, { regra, maxIter });
  if (f1.f.sinal > 0) return { status: "infactivel", fase1: f1.iteracoes, fase2: [], removidas };
  // retira artificiais básicas (nível zero) da base
  const linhas = f1.iteracoes.at(-1).linhas.map((l) => [...l]);
  const base = [...f1.base];
  base.forEach((bj, i) => {
    if (bj >= n) {
      const k = linhas[i].slice(0, n).findIndex((v) => !v.zero);
      if (k >= 0) { pivotear(linhas, i, k); base[i] = k; }
    }
  });
  const f2 = simplexTabelas(A2, b2, c, base, { regra, maxIter });
  return { ...f2, fase1: f1.iteracoes, fase2: f2.iteracoes, removidas };
}

/** Solução básica de uma tabela (todas as variáveis). */
function solucaoDaTabela(linhas, base, n) {
  const x = Array.from({ length: n }, () => ZERO);
  base.forEach((bj, i) => { x[bj] = linhas[i][linhas[i].length - 1]; });
  return x;
}

/**
 * Dual simplex a partir de uma tabela dual factível (custos relativos >= 0),
 * com as regras de `otimizacao.dual_simplex`: sai a básica mais negativa (empate:
 * menor índice de variável); entra a não básica com coeficiente negativo nessa
 * linha que minimiza ĉ_j / |α_rj| (empate: menor índice).
 */
export function dualSimplex(tabela, { maxIter = 500 } = {}) {
  if (tabela.cRel.some((v) => v.sinal < 0)) throw new ErroSimplex("a tabela não é dual factível");
  const linhas = tabela.linhas.map((l) => [...l]);
  const base = [...tabela.base];
  let cRel = [...tabela.cRel];
  let menosF = tabela.menosF;
  const n = cRel.length;
  const iteracoes = [];
  for (let it = 0; it < maxIter; it++) {
    const t = { base: [...base], linhas: linhas.map((l) => [...l]), cRel: [...cRel], menosF,
      x: solucaoDaTabela(linhas, base, n), entra: null, sai: null };
    iteracoes.push(t);
    const negs = linhas.map((_, i) => i).filter((i) => linhas[i][n].sinal < 0);
    if (!negs.length) return { status: "otimo", iteracoes, x: t.x, f: menosF.neg(), base };
    const r = negs.reduce((a, i) => {
      const d = linhas[i][n].cmp(linhas[a][n]);
      return d < 0 || (d === 0 && base[i] < base[a]) ? i : a;
    });
    const cand = Array.from({ length: n }, (_, j) => j).filter((j) => !base.includes(j) && linhas[r][j].sinal < 0);
    t.sai = base[r];
    t.linhaPivo = r;
    if (!cand.length) return { status: "infactivel", iteracoes, x: null, f: null, base };
    const razao = (j) => cRel[j].div(linhas[r][j].neg());
    t.razoesDuais = Array.from({ length: n }, (_, j) => (cand.includes(j) ? razao(j) : null));
    const k = cand.reduce((a, j) => (razao(j).lt(razao(a)) ? j : a));
    t.entra = k;
    const fator = cRel[k].div(linhas[r][k]);
    menosF = menosF.sub(fator.mul(linhas[r][n]));
    cRel = cRel.map((a, j) => a.sub(fator.mul(linhas[r][j])));
    pivotear(linhas, r, k);
    base[r] = k;
  }
  throw new ErroSimplex(`limite de ${maxIter} iterações atingido`);
}

/**
 * Acrescenta a restrição coef·x <= rhs (nas colunas da tabela) com nova folga,
 * básica na nova linha, reescrita em termos das não básicas.
 */
export function adicionarRestricao(tabela, coef, rhs) {
  const n = tabela.cRel.length;
  if (coef.length !== n) throw new ErroSimplex(`coef deve ter ${n} elementos`);
  let nova = [...fracoes(coef), UM, Fracao.de(rhs)];
  const linhas = tabela.linhas.map((l) => [...l.slice(0, n), ZERO, l[n]]);
  tabela.base.forEach((bj, i) => {
    if (!nova[bj].zero) { const f = nova[bj]; nova = nova.map((a, j) => a.sub(f.mul(linhas[i][j]))); }
  });
  linhas.push(nova);
  const base = [...tabela.base, n];
  return { base, linhas, cRel: [...tabela.cRel, ZERO], menosF: tabela.menosF,
    x: solucaoDaTabela(linhas, base, n + 1), entra: null, sai: null };
}

/** Converte resultados com Fracao em números (útil para comparações e JSON). */
export const paraNumero = (v) => (Array.isArray(v) ? v.map(paraNumero) : v instanceof Fracao ? v.valor() : v);
