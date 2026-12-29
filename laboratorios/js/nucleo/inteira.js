/**
 * Otimização inteira (Cap. 3): branch-and-bound didático e corte de Gomory.
 * Regras iguais a `otimizacao.inteira.branch_and_bound` (Python): busca em
 * profundidade, ramo <= primeiro, ramificação na primeira variável fracionária,
 * nós numerados na ordem em que são resolvidos.
 */

import { Fracao } from "./fracao.js";
import { resolverPL, comRestricao } from "./pl.js";

export function branchAndBound(p, { inteiras = null, maxNos = 2000 } = {}) {
  const n = p.c.length;
  const int = inteiras ?? Array(n).fill(true);
  const max = p.sentido === "max";
  const melhor = (a, b) => (max ? a.gt(b) : a.lt(b));
  let incX = null;
  let incZ = null;
  const nos = [];
  const pilha = [{ pai: null, ramo: "raiz", sub: p, nivel: 0 }];
  while (pilha.length) {
    if (nos.length >= maxNos) throw new RangeError(`limite de ${maxNos} nós atingido`);
    const { pai, ramo, sub, nivel } = pilha.pop();
    const r = resolverPL(sub);
    const no = { id: nos.length, pai, ramo, nivel, status: r.status, x: r.x, z: r.valor, decisao: "", incumbente: incZ, problema: sub };
    nos.push(no);
    if (r.status !== "otimo") { no.decisao = r.status === "infactivel" ? "poda: infactível" : r.status; continue; }
    if (incZ !== null && !melhor(r.valor, incZ)) { no.decisao = "poda: limitante"; continue; }
    const j = r.x.findIndex((v, k) => int[k] && !v.inteiro);
    if (j < 0) {
      no.decisao = "inteira: nova incumbente";
      incX = r.x;
      incZ = r.valor;
      continue;
    }
    no.decisao = `ramifica em x${j + 1}`;
    no.ramificaEm = j;
    const e = Array.from({ length: n }, (_, k) => (k === j ? 1 : 0));
    const piso = r.x[j].piso();
    const teto = piso.add(1);
    pilha.push({ pai: no.id, ramo: `x${j + 1} >= ${teto}`, sub: comRestricao(sub, e, ">=", teto), nivel: nivel + 1 });
    pilha.push({ pai: no.id, ramo: `x${j + 1} <= ${piso}`, sub: comRestricao(sub, e, "<=", piso), nivel: nivel + 1 });
  }
  return { status: incZ === null ? "infactivel" : "otimo", x: incX, z: incZ, nos };
}

/**
 * Corte de Gomory a partir de uma linha da tabela ótima:
 *   sum_j frac(α_j) x_j >= frac(β), para j não básico.
 * `linha` = coeficientes seguidos do lado direito.
 */
export function corteGomory(linha, naoBasicas) {
  const beta = Fracao.de(linha.at(-1));
  if (beta.inteiro) throw new RangeError("o lado direito já é inteiro: a linha não gera corte");
  const coef = linha.slice(0, -1).map((v, j) => (naoBasicas.includes(j) ? Fracao.de(v).frac() : new Fracao(0)));
  return { coef, f0: beta.frac() };
}

/**
 * Reescreve o corte nas variáveis originais substituindo as folgas
 * f_i = b_i - A_i x (restrições <=). `folgas[k]` = índice da coluna da folga da linha k.
 * Devolve g, h com o corte na forma g·x <= h.
 */
export function corteNasOriginais(coef, f0, A, b, folgas) {
  const n = A[0].length;
  let g = Array.from({ length: n }, (_, j) => coef[j].neg());
  let h = Fracao.de(f0).neg();
  folgas.forEach((col, i) => {
    const a = coef[col];
    if (!a.zero) {
      // a·f_i = a·(b_i - A_i x); multiplicando o corte por -1: (a A_i - α) x <= a b_i - f0
      g = g.map((gj, j) => gj.add(a.mul(A[i][j])));
      h = h.add(a.mul(b[i]));
    }
  });
  return { g, h };
}
