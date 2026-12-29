/**
 * Problemas com duas variáveis e restrições <= (b >= 0), comuns aos laboratórios
 * do simplex: leitura, forma padrão com folgas e desenho da região factível.
 */

import { lerObjetivo, lerRestricoes, ErroEntrada } from "./entrada.js";
import { fracoes, Fracao } from "../nucleo/fracao.js";
import { regiaoNaJanela, vertices } from "../nucleo/geometria.js";
import { CORES } from "./svg.js";

export const EXEMPLO_GUIA = { obj: "max 40 30", res: "1 1 <= 40\n2 1 <= 60\n0 1 <= 30" };

/**
 * Lê objetivo e restrições (todas <=, b >= 0) e devolve a forma padrão:
 * minimizar c^T x, [A I] x = b, base inicial das folgas.
 */
export function lerProblemaFolgas(textoObj, textoRes, { n: nFixo = 2, exigirB = true } = {}) {
  const { sentido, c } = lerObjetivo(textoObj, nFixo);
  const n = c.length;
  const { A, tipos, b } = lerRestricoes(textoRes, n);
  if (tipos.some((t) => t !== "<=")) throw new ErroEntrada("este laboratório usa apenas restrições <= (folgas como base inicial)");
  if (exigirB && b.some((v) => v.sinal < 0)) throw new ErroEntrada("os lados direitos devem ser >= 0 para a base das folgas ser factível");
  const m = A.length;
  const Apad = A.map((l, i) => [...l, ...Array.from({ length: m }, (_, k) => new Fracao(i === k ? 1n : 0n))]);
  const cpad = [...c.map((v) => (sentido === "max" ? v.neg() : v)), ...Array.from({ length: m }, () => new Fracao(0n))];
  const nomes = [...Array.from({ length: n }, (_, j) => `x_${j + 1}`), ...Array.from({ length: m }, (_, i) => `f_${i + 1}`)];
  const nomesTexto = nomes.map((s) => s.replace("_", ""));
  return {
    sentido, c, A, b, m, n,
    Apad, bpad: fracoes(b), cpad, nomes, nomesTexto,
    baseFolgas: Array.from({ length: m }, (_, i) => n + i),
    restricoes2d: n !== 2 ? null : A.map((l, i) => ({ a: l.map((v) => v.valor()), tipo: "<=", b: b[i].valor(), nome: `R${i + 1}` })),
    /** valor da função objetivo original a partir de f da forma padrão */
    valorOriginal: (f) => (sentido === "max" ? f.neg() : f),
  };
}

/** Ajusta a escala do plano à região e desenha eixos, região e retas. */
export function desenharRegiao(plano, R, { extras = [] } = {}) {
  const v = vertices(R);
  const pts = [...v, ...extras];
  const lim = Math.max(10, ...pts.flatMap((p) => p), ...R.flatMap((r) => [r.a[0] > 0 ? r.b / r.a[0] : 0, r.a[1] > 0 ? r.b / r.a[1] : 0]));
  plano.escala(lim * 1.2, lim * 1.2);
  plano.limpar();
  plano.eixos();
  plano.poligono(regiaoNaJanela(R, plano.xmax, plano.ymax), { fill: CORES.regiao, "fill-opacity": 0.4, stroke: "none" });
  R.forEach((r, i) => plano.reta(r.a, r.b, { stroke: CORES.restricoes[i % CORES.restricoes.length], "stroke-width": 1.8 }, r.nome));
  return v;
}
