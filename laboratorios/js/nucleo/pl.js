/**
 * Problemas lineares gerais -> forma padrão -> duas fases (aritmética exata).
 *
 * Problema: { sentido: "max"|"min", c: [...], A: [[...]], tipos: ["<=", ">=", "="], b: [...] }
 * com todas as variáveis >= 0 (como nos exemplos de duas variáveis dos laboratórios).
 */

import { Fracao, ZERO, UM, fracoes } from "./fracao.js";
import { duasFases } from "./simplex.js";

const TIPOS = new Set(["<=", ">=", "="]);

export function validarProblema(p) {
  const n = p.c.length;
  if (!["max", "min"].includes(p.sentido)) throw new RangeError("sentido deve ser 'max' ou 'min'");
  if (p.A.length !== p.b.length || p.A.length !== p.tipos.length) throw new RangeError("A, b e tipos com tamanhos diferentes");
  p.A.forEach((l, i) => { if (l.length !== n) throw new RangeError(`linha ${i + 1} de A deveria ter ${n} coeficientes`); });
  p.tipos.forEach((t) => { if (!TIPOS.has(t)) throw new RangeError(`tipo de restrição inválido: ${t}`); });
}

/** Forma padrão: folga (<=) ou excesso (>=) por restrição; max vira min. */
export function formaPadrao(p) {
  validarProblema(p);
  const n = p.c.length;
  const m = p.b.length;
  const colunas = p.c.map((_, j) => `x${j + 1}`);
  const extras = [];
  p.tipos.forEach((t, i) => { if (t !== "=") extras.push([i, t === "<=" ? UM : UM.neg(), `${t === "<=" ? "f" : "e"}${i + 1}`]); });
  const A = p.A.map((l, i) => [...fracoes(l), ...extras.map(([r, s]) => (r === i ? s : ZERO))]);
  const sinal = p.sentido === "max" ? -1 : 1;
  const c = [...fracoes(p.c).map((v) => (sinal < 0 ? v.neg() : v)), ...extras.map(() => ZERO)];
  extras.forEach(([, , nome]) => colunas.push(nome));
  return { A, b: fracoes(p.b), c, colunas, sinal, n, m };
}

/** Resolve o PL; devolve status, x (Fracao, variáveis originais) e valor no sentido original. */
export function resolverPL(p) {
  const fp = formaPadrao(p);
  const r = duasFases(fp.A, fp.b, fp.c);
  if (r.status !== "otimo") return { status: r.status, x: null, valor: null, fp, resultado: r };
  const x = r.x.slice(0, fp.n);
  const valor = fp.sinal < 0 ? r.f.neg() : r.f;
  return { status: "otimo", x, valor, fp, resultado: r };
}

/** Novo problema com uma restrição a mais (sem alterar o original). */
export function comRestricao(p, coef, tipo, rhs) {
  return { ...p, A: [...p.A, coef], tipos: [...p.tipos, tipo], b: [...p.b, rhs] };
}

export { Fracao };
