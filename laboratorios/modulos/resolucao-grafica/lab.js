/**
 * OTL-T04 — Resolução gráfica.
 * Passos: restrições uma a uma → região factível → vértices → curvas de nível → ótimo.
 */

import { lerObjetivo, lerRestricoes, mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { Plano, CORES } from "../../js/ui/svg.js";
import { tex, num } from "../../js/ui/matematica.js";
import { regiaoNaJanela, resolverGrafico, ativas } from "../../js/nucleo/geometria.js";

const EXEMPLOS = {
  guia: { obj: "max 40 30", res: "1 1 <= 40   # montagem (h)\n2 1 <= 60   # teste (h)\n0 1 <= 30   # placas de B" },
  multiplos: { obj: "max 30 30", res: "1 1 <= 40\n2 1 <= 60\n0 1 <= 30" },
  ilimitado: { obj: "max 1 1", res: "1 -1 <= 10\n-1 1 <= 20" },
  "ilimitada-limitado": { obj: "min 2 3", res: "1 1 >= 10\n1 3 >= 15" },
  infactivel: { obj: "max 1 1", res: "1 1 <= 10\n1 1 >= 20" },
};

const $ = (id) => document.getElementById(id);
const svg = $("figura");
const plano = new Plano(svg);
let estado = null;
let zAtual = 0;

const reprodutor = new Reprodutor($("controles"), (_, passo) => mostrar(passo));

function carregarExemplo(nome) {
  $("objetivo").value = EXEMPLOS[nome].obj;
  $("restricoes").value = EXEMPLOS[nome].res;
  resolver();
}

function nomesRestricoes(texto) {
  return texto.split("\n").filter((l) => l.replace(/#.*/, "").trim()).map((l, i) => (l.includes("#") ? l.split("#")[1].trim() : `R${i + 1}`));
}

function resolver() {
  try {
    const { sentido, c } = lerObjetivo($("objetivo").value, 2);
    const { A, tipos, b } = lerRestricoes($("restricoes").value, 2);
    mostrarErro($("erro"), null);
    const nomes = nomesRestricoes($("restricoes").value);
    const R = A.map((a, i) => ({ a: a.map((v) => v.valor()), tipo: tipos[i], b: b[i].valor(), nome: nomes[i] }));
    estado = { sentido, c: c.map((v) => v.valor()), R };
    atualizarModelo();
    recalcular();
    reprodutor.carregar(passos());
  } catch (e) {
    mostrarErro($("erro"), e);
  }
}

function recalcular() {
  const { c, R, sentido } = estado;
  estado.sol = resolverGrafico(c, R, sentido);
  const pts = estado.sol.vertices.length ? estado.sol.vertices : [[0, 0]];
  const interceptos = R.flatMap((r) => [r.a[0] > 0 ? r.b / r.a[0] : 0, r.a[1] > 0 ? r.b / r.a[1] : 0]);
  const xm = Math.max(10, ...pts.map((p) => p[0]), ...interceptos.filter((_, i) => i % 2 === 0)) * 1.25;
  const ym = Math.max(10, ...pts.map((p) => p[1]), ...interceptos.filter((_, i) => i % 2 === 1)) * 1.25;
  const lado = Math.min(Math.max(xm, ym) * (estado.sol.status === "ilimitado" ? 1.6 : 1), 1e6);
  plano.escala(lado, lado);
  const zs = estado.sol.vertices.map(([x, y]) => c[0] * x + c[1] * y);
  const cantos = [[0, 0], [plano.xmax, 0], [0, plano.ymax], [plano.xmax, plano.ymax]].map(([x, y]) => c[0] * x + c[1] * y);
  const nivel = $("nivel");
  nivel.min = Math.min(0, ...cantos, ...zs);
  nivel.max = Math.max(...cantos, ...zs);
  nivel.step = (nivel.max - nivel.min) / 400 || 1;
}

function atualizarModelo() {
  const { sentido, c, R } = estado;
  const termo = (a, b) => termoTex([a, b]);
  const linhas = R.map((r) => `${termo(r.a[0], r.a[1])} & ${{ "<=": "\\le", ">=": "\\ge", "=": "=" }[r.tipo]} ${num(r.b).replace("−", "-")} && \\text{(${r.nome.replace(/[{}\\]/g, "")})}`);
  tex($("modelo-tex"), `\\begin{aligned} \\${sentido}\\;& ${termo(c[0], c[1])} \\\\ \\text{s.a.}\\;& \\begin{aligned}${linhas.join("\\\\")}\\\\ x_1, x_2 &\\ge 0\\end{aligned} \\end{aligned}`, { display: true });
}

/** a1 x1 + a2 x2 em TeX, omitindo coeficientes 0 e 1. */
function termoTex(coef) {
  const partes = [];
  coef.forEach((v, j) => {
    if (v === 0) return;
    const abs = Math.abs(v);
    const c = abs === 1 ? "" : num(abs).replace("−", "");
    partes.push(`${v < 0 ? "-" : partes.length ? "+" : ""} ${c}x_${j + 1}`);
  });
  return partes.join(" ") || "0";
}

function passos() {
  const { R, sol, c } = estado;
  const lista = [];
  R.forEach((_, i) => lista.push({ restricoes: i + 1, texto: `Restrição ${R[i].nome}: ${descr(R[i])}. O semiplano factível fica do lado indicado pelo sinal.` }));
  lista.push({ restricoes: R.length, regiao: true, texto: sol.status === "infactivel" ? "A interseção dos semiplanos é vazia: o problema é infactível." : "A região factível é a interseção de todos os semiplanos com x₁, x₂ ≥ 0." });
  if (sol.status === "infactivel") return lista;
  lista.push({ restricoes: R.length, regiao: true, vertices: true, texto: `A região tem ${sol.vertices.length} vértice(s) em sua fronteira.` });
  lista.push({ restricoes: R.length, regiao: true, vertices: true, gradiente: true, texto: `O gradiente c = (${num(c[0])}, ${num(c[1])}) indica a direção de crescimento de f. As curvas de nível são perpendiculares a ele.` });
  if (sol.status === "ilimitado") {
    lista.push({ restricoes: R.length, regiao: true, vertices: true, gradiente: true, nivel: Number($("nivel").min) + 0.7 * (Number($("nivel").max) - Number($("nivel").min)), texto: "A curva de nível pode ser deslocada indefinidamente sem sair da região: o problema é ilimitado." });
    return lista;
  }
  const zs = [...new Set(sol.valores.map((v) => +v.toFixed(9)))].sort((a, b) => (estado.sentido === "max" ? a - b : b - a));
  zs.forEach((z) => lista.push({ restricoes: R.length, regiao: true, vertices: true, gradiente: true, nivel: z,
    texto: `Curva de nível z = ${num(z)}${z === sol.z ? ": último valor que ainda toca a região." : ": ainda há pontos da região além dela."}` }));
  lista.push({ restricoes: R.length, regiao: true, vertices: true, gradiente: true, nivel: sol.z, otimo: true, texto: textoOtimo() });
  return lista;
}

function descr(r) {
  const partes = [];
  r.a.forEach((v, j) => {
    if (v === 0) return;
    const abs = Math.abs(v) === 1 ? "" : num(Math.abs(v));
    partes.push(`${v < 0 ? "−" : partes.length ? "+" : ""}${partes.length ? " " : ""}${abs}x${"₁₂"[j]}`);
  });
  return `${partes.join(" ") || "0"} ${{ "<=": "≤", ">=": "≥", "=": "=" }[r.tipo]} ${num(r.b)}`;
}

function textoOtimo() {
  const { sol, R } = estado;
  const at = ativas(sol.x, R).map((i) => R[i].nome);
  const mult = sol.otimosMultiplos ? " Há ótimos múltiplos: a curva de nível ótima coincide com uma aresta da região." : "";
  return `Ótimo em x* = (${num(sol.x[0])}, ${num(sol.x[1])}) com z* = ${num(sol.z)}. Restrições ativas: ${at.length ? at.join(", ") : "nenhuma (só x ≥ 0)"}.${mult}`;
}

function mostrar(p) {
  if (p.nivel !== undefined) { zAtual = p.nivel; $("nivel").value = p.nivel; } else zAtual = Number($("nivel").min);
  desenhar(p);
  $("narracao").innerHTML = `<p>${p.texto}</p>`;
  resultado(p);
}

function desenhar(p = { restricoes: estado.R.length, regiao: true, vertices: true, gradiente: true }) {
  const { R, c, sol } = estado;
  plano.limpar();
  plano.eixos();
  if (p.regiao) plano.poligono(regiaoNaJanela(R, plano.xmax, plano.ymax), { fill: CORES.regiao, "fill-opacity": 0.45, stroke: "none" });
  R.slice(0, p.restricoes).forEach((r, i) => {
    const cor = CORES.restricoes[i % CORES.restricoes.length];
    const linha = plano.reta(r.a, r.b, { stroke: cor, "stroke-width": 2.2, "data-restricao": i, style: "cursor: grab" }, r.nome);
    if (linha) linha.addEventListener("pointerdown", (ev) => arrastarRestricao(ev, i));
  });
  if (p.vertices) sol.vertices.forEach((v) => plano.ponto(v, { fill: "#fff", stroke: CORES.borda, "stroke-width": 1.5, r: 4 }));
  if (p.gradiente) {
    const base = sol.vertices[0] ?? [0, 0];
    const escala = 0.18 * Math.min(plano.xmax, plano.ymax) / Math.hypot(c[0], c[1] || 1e-9);
    const ponta = [base[0] + c[0] * escala, base[1] + c[1] * escala];
    plano.seta(base, ponta, { stroke: CORES.anil, "stroke-width": 2.5 });
    const alca = plano.ponto(ponta, { fill: CORES.anil, r: 7, style: "cursor: grab", tabindex: 0, role: "slider", "aria-label": "vetor gradiente" }, "c");
    alca.addEventListener("pointerdown", (ev) => arrastarGradiente(ev, base, escala));
    if (zAtual !== null && Number.isFinite(zAtual)) plano.reta(c, zAtual, { stroke: CORES.nivel, "stroke-width": 2, "stroke-dasharray": "7 5" });
    $("nivel-valor").textContent = `z = ${num(zAtual)}`;
  }
  if (p.otimo && sol.status === "otimo") {
    if (sol.otimosMultiplos && sol.verticesOtimos.length > 1) plano.caminho(sol.verticesOtimos, { stroke: CORES.otimo, "stroke-width": 5, opacity: 0.8 });
    plano.ponto(sol.x, { fill: CORES.otimo, r: 7 }, `x* (${num(sol.x[0])}; ${num(sol.x[1])})`);
  }
  $("legenda").innerHTML = R.slice(0, p.restricoes).map((r, i) => `<span style="--cor:${CORES.restricoes[i % 7]}">${r.nome}: ${descr(r)}</span>`).join("")
    + (p.gradiente ? `<span style="--cor:${CORES.nivel}">curva de nível</span>` : "");
}

function resultado(p) {
  const { sol } = estado;
  const caixa = $("resultado");
  caixa.className = `resultado ${p.otimo || sol.status !== "otimo" ? sol.status : ""}`;
  if (!p.otimo && sol.status === "otimo") { caixa.innerHTML = "<p>Avance até o último passo para ver a solução.</p>"; return; }
  const titulo = { otimo: "Solução ótima", ilimitado: "Problema ilimitado", infactivel: "Problema infactível" }[sol.status];
  const interp = {
    otimo: "Em termos gerenciais: as restrições ativas são os recursos escassos; aumentar o lado direito de uma delas pode melhorar o objetivo (ver laboratório de sensibilidade).",
    ilimitado: "Num modelo real, isso indica uma restrição esquecida (ex.: limite de mercado ou de capacidade).",
    infactivel: "As exigências são contraditórias: nenhuma decisão satisfaz todas as restrições. Revise os dados ou relaxe alguma meta.",
  }[sol.status];
  caixa.innerHTML = `<h3>${titulo}</h3><p>${sol.status === "otimo" ? textoOtimo() : ""}</p><p>${interp}</p>`;
}

function arrastarGradiente(ev, base, escala) {
  ev.preventDefault();
  const mover = (e) => {
    const [x, y] = plano.doEvento(e);
    estado.c = [+(((x - base[0]) / escala).toFixed(2)), +(((y - base[1]) / escala).toFixed(2))];
    $("objetivo").value = `${estado.sentido} ${estado.c.map((v) => String(v).replace(".", ",")).join(" ")}`;
    recalcular();
    atualizarModelo();
    desenhar({ restricoes: estado.R.length, regiao: true, vertices: true, gradiente: true, otimo: true });
    resultado({ otimo: true });
  };
  const soltar = () => { window.removeEventListener("pointermove", mover); window.removeEventListener("pointerup", soltar); reprodutor.carregar(passos()); };
  window.addEventListener("pointermove", mover);
  window.addEventListener("pointerup", soltar);
}

function arrastarRestricao(ev, i) {
  ev.preventDefault();
  const r = estado.R[i];
  const mover = (e) => {
    const [x, y] = plano.doEvento(e);
    r.b = Math.round((r.a[0] * x + r.a[1] * y) * 2) / 2;
    const linhas = $("restricoes").value.split("\n");
    let k = -1;
    $("restricoes").value = linhas.map((l) => {
      if (!l.replace(/#.*/, "").trim()) return l;
      k += 1;
      return k === i ? l.replace(/(<=|>=|=)\s*\S+/, `$1 ${String(r.b).replace(".", ",")}`) : l;
    }).join("\n");
    recalcular();
    atualizarModelo();
    desenhar({ restricoes: estado.R.length, regiao: true, vertices: true, gradiente: true, otimo: true });
    resultado({ otimo: true });
  };
  const soltar = () => { window.removeEventListener("pointermove", mover); window.removeEventListener("pointerup", soltar); reprodutor.carregar(passos()); };
  window.addEventListener("pointermove", mover);
  window.addEventListener("pointerup", soltar);
}

$("nivel").addEventListener("input", () => {
  zAtual = Number($("nivel").value);
  desenhar({ restricoes: estado.R.length, regiao: true, vertices: true, gradiente: true, otimo: reprodutor.i === reprodutor.passos.length - 1 });
});
$("exemplo").addEventListener("change", (e) => carregarExemplo(e.target.value));
$("resolver").addEventListener("click", resolver);
carregarExemplo("guia");
