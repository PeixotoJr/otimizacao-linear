/**
 * Leitura dos dados digitados nos laboratórios.
 *
 * Restrições, uma por linha:   2 1 <= 60      (coeficientes, tipo, lado direito)
 * Objetivo:                    max 40 30
 * Arcos, um por linha:         1 2 4          (origem, destino, valor)
 * Aceita vírgula decimal, frações ("3/4") e comentários iniciados por #.
 */

import { Fracao } from "../nucleo/fracao.js";

export class ErroEntrada extends Error {}

const linhasUteis = (texto) => texto.split("\n").map((l, i) => [l.replace(/#.*/, "").trim(), i + 1]).filter(([l]) => l);

const numero = (s, onde) => {
  try {
    return Fracao.de(s);
  } catch {
    throw new ErroEntrada(`${onde}: "${s}" não é um número`);
  }
};

/** "max 40 30" -> {sentido, c: Fracao[]} */
export function lerObjetivo(texto, n = null) {
  const partes = texto.trim().split(/[\s;]+/).filter(Boolean);
  const sentido = (partes.shift() ?? "").toLowerCase();
  if (!["max", "min"].includes(sentido)) throw new ErroEntrada("objetivo: comece com max ou min");
  const c = partes.map((s) => numero(s, "objetivo"));
  if (!c.length) throw new ErroEntrada("objetivo: informe os coeficientes");
  if (n !== null && c.length !== n) throw new ErroEntrada(`objetivo: esperava ${n} coeficientes`);
  return { sentido, c };
}

/** Linhas "a1 a2 ... tipo b" -> {A, tipos, b} (Fracao). */
export function lerRestricoes(texto, n) {
  const A = [];
  const tipos = [];
  const b = [];
  for (const [linha, num] of linhasUteis(texto)) {
    const m = /^(.*?)\s*(<=|>=|=|≤|≥)\s*(\S+)$/.exec(linha);
    if (!m) throw new ErroEntrada(`linha ${num}: use o formato "a1 a2 <= b"`);
    const coef = m[1].split(/[\s;]+/).filter(Boolean).map((s) => numero(s, `linha ${num}`));
    if (coef.length !== n) throw new ErroEntrada(`linha ${num}: esperava ${n} coeficientes, encontrei ${coef.length}`);
    A.push(coef);
    tipos.push({ "≤": "<=", "≥": ">=" }[m[2]] ?? m[2]);
    b.push(numero(m[3], `linha ${num}`));
  }
  if (!A.length) throw new ErroEntrada("informe pelo menos uma restrição");
  return { A, tipos, b };
}

/** Linhas "i j valor" -> [[i, j, valor]] (valores numéricos; nós numéricos se possível). */
export function lerArcos(texto, { permitirNegativos = true } = {}) {
  const arcos = [];
  for (const [linha, num] of linhasUteis(texto)) {
    const p = linha.split(/[\s;,]+/).filter(Boolean);
    if (p.length !== 3) throw new ErroEntrada(`linha ${num}: use "origem destino valor"`);
    const no = (s) => (/^-?\d+$/.test(s) ? Number(s) : s);
    const v = Number(p[2].replace(",", "."));
    if (!Number.isFinite(v)) throw new ErroEntrada(`linha ${num}: "${p[2]}" não é um número`);
    if (!permitirNegativos && v < 0) throw new ErroEntrada(`linha ${num}: valor negativo não permitido`);
    arcos.push([no(p[0]), no(p[1]), v]);
  }
  if (!arcos.length) throw new ErroEntrada("informe pelo menos um arco");
  return arcos;
}

/**
 * Mostra a mensagem de erro no elemento indicado (ou limpa). Erros de dados
 * (entrada, dimensão, problema sem solução) são esperados; só erros de
 * programação (TypeError, ReferenceError) vão para o console.
 */
export function mostrarErro(el, erro) {
  el.textContent = erro ? erro.message : "";
  if (erro instanceof TypeError || erro instanceof ReferenceError) console.error(erro);
}
