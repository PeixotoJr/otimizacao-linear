/** OTL-T15 — Branch-and-bound: árvore de enumeração e região de cada nó. */

import { lerObjetivo, lerRestricoes, mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { Plano, CORES, el } from "../../js/ui/svg.js";
import { branchAndBound } from "../../js/nucleo/inteira.js";
import { regiaoNaJanela, satisfaz } from "../../js/nucleo/geometria.js";
import { num } from "../../js/ui/matematica.js";

const EXEMPLOS = {
  slides: { obj: "max 5 4", res: "1 1 <= 5\n10 6 <= 45" },
  estreito: { obj: "max 1 1", res: "2 2 <= 7\n-2 2 <= 1" },
  infactivel: { obj: "max 1 1", res: "2 0 >= 1\n2 0 <= 1.5" },
};

const $ = (id) => document.getElementById(id);
const plano = new Plano($("figura"));
let r = null;
let p = null;
let pos = {};

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

function carregar() {
  const e = EXEMPLOS[$("exemplo").value];
  $("objetivo").value = e.obj;
  $("restricoes").value = e.res;
  resolver();
}

function resolver() {
  try {
    const { sentido, c } = lerObjetivo($("objetivo").value);
    const { A, tipos, b } = lerRestricoes($("restricoes").value, c.length);
    p = { sentido, c, A, tipos, b };
    r = branchAndBound(p, { maxNos: 300 });
    mostrarErro($("erro"), null);
  } catch (e) { mostrarErro($("erro"), e); return; }
  layout();
  reprodutor.carregar(r.nos.map((_, i) => i));
}

/** Posições da árvore: folhas da esquerda para a direita (ramo <= à esquerda). */
function layout() {
  const filhos = new Map(r.nos.map((n) => [n.id, []]));
  r.nos.forEach((n) => { if (n.pai !== null) filhos.get(n.pai).push(n); });
  filhos.forEach((l) => l.sort((a, b) => (a.ramo.includes("<=") ? -1 : 1) - (b.ramo.includes("<=") ? -1 : 1)));
  let folha = 0;
  const prof = Math.max(...r.nos.map((n) => n.nivel));
  const visitar = (n) => {
    const fs = filhos.get(n.id);
    if (!fs.length) { pos[n.id] = [folha++, n.nivel]; return; }
    fs.forEach(visitar);
    pos[n.id] = [(pos[fs[0].id][0] + pos[fs.at(-1).id][0]) / 2, n.nivel];
  };
  pos = {};
  visitar(r.nos[0]);
  const L = Math.max(640, folha * 120);
  const H = 90 + prof * 95;
  Object.keys(pos).forEach((k) => { pos[k] = [60 + (pos[k][0] / Math.max(1, folha - 1)) * (L - 120), 45 + pos[k][1] * 95]; });
  pos.L = L;
  pos.H = H;
}

const cor = (n) => (n.decisao.startsWith("ramifica") ? "#e8f0ff" : n.decisao.startsWith("inteira") ? "#d7f0e1" : "#fde2df");

function desenharArvore(i) {
  const svg = $("arvore");
  svg.setAttribute("viewBox", `0 0 ${pos.L} ${pos.H}`);
  svg.replaceChildren();
  r.nos.slice(1, i + 1).forEach((n) => {
    const [x1, y1] = pos[n.pai];
    const [x2, y2] = pos[n.id];
    svg.append(el("line", { x1, y1: y1 + 26, x2, y2: y2 - 26, stroke: "#3d4766", "stroke-width": 1.5 }));
    svg.append(el("text", { x: (x1 + x2) / 2 + (x2 < x1 ? -8 : 8), y: (y1 + y2) / 2, "text-anchor": x2 < x1 ? "end" : "start", "font-size": 12, fill: "#132190" }, n.ramo.replace("<=", "≤").replace(">=", "≥")));
  });
  r.nos.slice(0, i + 1).forEach((n) => {
    const [x, y] = pos[n.id];
    const atual = n.id === r.nos[i].id;
    svg.append(el("rect", { x: x - 52, y: y - 26, width: 104, height: 52, rx: 8, fill: atual ? cor(n) : cor(n), stroke: atual ? CORES.anil : "#8a97b8", "stroke-width": atual ? 3 : 1.2 }));
    svg.append(el("text", { x, y: y - 9, "text-anchor": "middle", "font-size": 12, "font-weight": 700, fill: "#132190" }, `P${n.id}`));
    svg.append(el("text", { x, y: y + 6, "text-anchor": "middle", "font-size": 11, fill: "#0f1733" }, n.z === null ? "infactível" : `z̄ = ${num(n.z.valor(), 3)}`));
    if (n.x) svg.append(el("text", { x, y: y + 20, "text-anchor": "middle", "font-size": 10.5, fill: "#3d4766" }, `(${n.x.map((v) => num(v.valor(), 2)).join("; ")})`));
  });
}

function mostrar(i) {
  const n = r.nos[i];
  desenharArvore(i);
  const inc = n.incumbente === null ? "nenhuma ainda" : String(n.incumbente);
  let texto = `Nó P${n.id} (${n.ramo.replace("<=", "≤").replace(">=", "≥")}). `;
  texto += n.status === "otimo" ? `Relaxação: x = (${n.x.join(", ")}), z̄ = ${n.z}. Incumbente: ${inc}. ` : "Relaxação infactível. ";
  const motivo = {
    "poda: infactível": "Podado por infactibilidade.",
    "poda: limitante": `Podado por limitante: z̄ = ${n.z} não supera a incumbente ${inc}.`,
    "inteira: nova incumbente": "Solução inteira: nova incumbente; o nó não precisa ser dividido.",
  }[n.decisao] ?? `Há variável fracionária: ${n.decisao}, criando os ramos ≤ e ≥.`;
  $("narracao").innerHTML = `<p>${texto}${motivo}</p>`;
  if (p.c.length === 2) desenharRegiaoNo(n); else $("figura").replaceChildren();
  const res = $("resultado");
  if (i === r.nos.length - 1) {
    res.className = `resultado ${r.status}`;
    res.innerHTML = r.status === "otimo"
      ? `<h3>Ótimo inteiro</h3><p>x* = (${r.x.join(", ")}), z* = ${r.z}, com ${r.nos.length} relaxações resolvidas. Compare com a relaxação da raiz (z̄ = ${r.nos[0].z}): a diferença é o <i>gap</i> de integralidade.</p>`
      : `<h3>Sem solução inteira</h3><p>Todos os ramos foram podados por infactibilidade, embora a relaxação da raiz fosse factível.</p>`;
  } else { res.className = "resultado"; res.innerHTML = "<p>Avance para resolver o próximo nó da pilha.</p>"; }
}

function desenharRegiaoNo(n) {
  const R0 = p.A.map((a, k) => ({ a: a.map((v) => v.valor()), tipo: p.tipos[k], b: Fr(p.b[k]) }));
  const Rn = n.problema.A.map((a, k) => ({ a: a.map((v) => Fr(v)), tipo: n.problema.tipos[k], b: Fr(n.problema.b[k]) }));
  const lim = Math.max(5, ...R0.flatMap((q) => [q.a[0] > 0 ? q.b / q.a[0] : 0, q.a[1] > 0 ? q.b / q.a[1] : 0])) * 1.2;
  plano.escala(lim, lim);
  plano.limpar();
  plano.eixos();
  plano.poligono(regiaoNaJanela(R0, lim, lim), { fill: "#e6ecf7", stroke: "#8a97b8" });
  plano.poligono(regiaoNaJanela(Rn, lim, lim), { fill: CORES.regiao, "fill-opacity": 0.55, stroke: CORES.borda });
  for (let x = 0; x <= lim; x++) {
    for (let y = 0; y <= lim; y++) {
      const ok = R0.every((q) => satisfaz([x, y], q));
      if (ok) plano.ponto([x, y], { r: 3, fill: "#132190" });
    }
  }
  if (n.x) plano.ponto(n.x.map((v) => v.valor()), { fill: CORES.otimo, r: 7 }, `x̄ P${n.id}`);
}

const Fr = (v) => (typeof v === "number" ? v : v.valor ? v.valor() : Number(v));

$("exemplo").addEventListener("change", carregar);
$("resolver").addEventListener("click", resolver);
carregar();
