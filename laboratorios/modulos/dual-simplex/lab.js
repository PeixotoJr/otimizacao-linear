/** OTL-T12 — Nova restrição na tabela ótima e reotimização pelo dual simplex. */

import { lerRestricoes, mostrarErro, ErroEntrada } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { Plano, CORES } from "../../js/ui/svg.js";
import { desenharTabela } from "../../js/ui/tabela.js";
import { lerProblemaFolgas, desenharRegiao, EXEMPLO_GUIA } from "../../js/ui/problema2d.js";
import { simplexTabelas, dualSimplex, adicionarRestricao } from "../../js/nucleo/simplex.js";
import { regiaoNaJanela } from "../../js/nucleo/geometria.js";

const $ = (id) => document.getElementById(id);
const plano = new Plano($("figura"));
let P = null;
let passos = [];
let nova = null;
let resultado = null;

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

function resolver() {
  try {
    P = lerProblemaFolgas($("objetivo").value, $("restricoes").value);
    const r = lerRestricoes($("nova").value, P.n);
    if (r.A.length !== 1) throw new ErroEntrada("informe uma única nova restrição");
    if (r.tipos[0] === "=") throw new ErroEntrada("use <= ou >= na nova restrição");
    const sinal = r.tipos[0] === ">=" ? -1 : 1;
    nova = { coef: r.A[0].map((v) => (sinal < 0 ? v.neg() : v)), rhs: sinal < 0 ? r.b[0].neg() : r.b[0], original: r };
    mostrarErro($("erro"), null);
  } catch (e) { mostrarErro($("erro"), e); return; }
  const otimo = simplexTabelas(P.Apad, P.bpad, P.cpad, P.baseFolgas);
  if (otimo.status !== "otimo") { mostrarErro($("erro"), new Error(`o problema original é ${otimo.status}`)); return; }
  const tOtima = otimo.iteracoes.at(-1);
  const coefTab = [...nova.coef, ...Array(P.m).fill(nova.coef[0].sub(nova.coef[0]))];
  const inicial = adicionarRestricao(tOtima, coefTab, nova.rhs);
  resultado = dualSimplex(inicial);
  P.nomes.push(`f_${P.m + 1}`);
  P.nomesTexto.push(`f${P.m + 1}`);
  passos = [{ tipo: "otima", t: tOtima }, ...resultado.iteracoes.map((t, k) => ({ tipo: k === 0 ? "nova" : "dual", t }))];
  reprodutor.carregar(passos.map((_, i) => i));
}

function mostrar(i) {
  const p = passos[i];
  const t = p.t;
  const nome = (j) => P.nomesTexto[j];
  const x = [0, 0];
  t.base.forEach((j, r) => { if (j < 2) x[j] = t.linhas[r].at(-1).valor(); });
  const z = P.valorOriginal(t.menosF.neg());
  let texto;
  if (p.tipo === "otima") texto = `Tabela ótima do problema original: x = (${x.join(", ")}), z = ${z}.`;
  else if (p.tipo === "nova") {
    const neg = t.linhas.at(-1).at(-1);
    texto = `A nova restrição entra com a folga ${nome(t.base.at(-1))} básica. Reescrita na base atual, essa folga vale ${neg}${neg.sinal < 0 ? ": a solução atual viola a restrição. Os custos relativos continuam ≥ 0 (tabela dual factível)." : " ≥ 0: a solução atual já satisfaz a restrição e continua ótima."}`;
  } else texto = `Tabela ${i}: x = (${x.join(", ")}), z = ${z}.`;
  if (p.tipo !== "otima" && t.sai !== null && t.sai !== undefined) {
    texto += t.entra !== null && t.entra !== undefined
      ? ` Sai ${nome(t.sai)} (valor negativo); entra ${nome(t.entra)}, a de menor razão ĉ/|α|.`
      : ` A linha de ${nome(t.sai)} não tem coeficiente negativo: infactível.`;
  }
  $("narracao").innerHTML = `<p>${texto}</p>`;
  $("tabela").replaceChildren(desenharTabela(t, P.nomes.slice(0, t.cRel.length)));
  const R = P.restricoes2d;
  const novaR = { a: nova.original.A[0].map((v) => v.valor()), tipo: nova.original.tipos[0], b: nova.original.b[0].valor(), nome: "nova" };
  desenharRegiao(plano, R);
  if (p.tipo !== "otima") {
    plano.poligono(regiaoNaJanela([...R, novaR], plano.xmax, plano.ymax), { fill: "#0b6b3a", "fill-opacity": 0.25, stroke: "#0b6b3a", "stroke-width": 1 });
    plano.reta(novaR.a, novaR.b, { stroke: "#0b6b3a", "stroke-width": 2.5, "stroke-dasharray": "8 4" }, "nova restrição");
  }
  plano.ponto(x, { fill: CORES.otimo, r: 7 }, `(${x.join("; ")})`);
  const res = $("resultado");
  if (i === passos.length - 1) {
    res.className = `resultado ${resultado.status}`;
    if (resultado.status === "otimo") {
      const z0 = P.valorOriginal(passos[0].t.menosF.neg());
      const it = resultado.iteracoes.length - 1;
      res.innerHTML = `<h3>Novo ótimo</h3><p>x* = (${x.join(", ")}), z* = ${z}. Com a nova restrição, z passa de ${z0} para ${z} (variação de ${z.sub(z0)}). ${it ? `Bastou${it > 1 ? "ram" : ""} ${it} iteração${it > 1 ? "ões" : ""} do dual simplex, sem recomeçar do zero.` : "A solução anterior já satisfazia a restrição."}</p>`;
    } else res.innerHTML = "<h3>Infactível</h3><p>Com a nova restrição não há solução factível.</p>";
  } else { res.className = "resultado"; res.innerHTML = "<p>Avance para a próxima tabela.</p>"; }
}

$("objetivo").value = EXEMPLO_GUIA.obj;
$("restricoes").value = EXEMPLO_GUIA.res;
$("nova").value = "1 0 <= 15";
$("resolver").addEventListener("click", resolver);
resolver();
