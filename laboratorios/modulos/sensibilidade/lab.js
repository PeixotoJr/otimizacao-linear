/** OTL-T11 — Análise de sensibilidade: preços-sombra e faixas de validade de b e c. */

import { mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { Plano, CORES } from "../../js/ui/svg.js";
import { num } from "../../js/ui/matematica.js";
import { lerProblemaFolgas, desenharRegiao, EXEMPLO_GUIA } from "../../js/ui/problema2d.js";
import { simplexTabelas } from "../../js/nucleo/simplex.js";
import { faixasRHS, faixasCustos, multiplicadores } from "../../js/nucleo/sensibilidade.js";
import { Fracao } from "../../js/nucleo/fracao.js";
import { regiaoNaJanela } from "../../js/nucleo/geometria.js";

const $ = (id) => document.getElementById(id);
const plano = new Plano($("figura"));
let original = null;   // problema lido
let atual = null;      // {b, c} com as alterações dos sliders
let base0 = null;      // base ótima dos dados originais
let etapa = 3;

const reprodutor = new Reprodutor($("controles"), (i) => { etapa = i; atualizar(); });
const fx = (v) => (v === null ? "∞" : num(v.valor()));

function resolverDados() {
  try {
    original = lerProblemaFolgas($("objetivo").value, $("restricoes").value);
    if (original.n !== 2) throw new Error("use duas variáveis para ver a região");
    mostrarErro($("erro"), null);
  } catch (e) { mostrarErro($("erro"), e); return; }
  atual = { b: original.b.map((v) => v.valor()), c: original.c.map((v) => v.valor()) };
  base0 = analisar().base;
  montarSliders();
  reprodutor.carregar([0, 1, 2, 3]);
}

/** Resolve o problema com os dados atuais e calcula o relatório na base ótima. */
function analisar() {
  const { m, n, Apad } = original;
  const b = atual.b.map((v) => Fracao.de(v));
  const cMax = atual.c.map((v) => Fracao.de(v));
  const c = [...cMax.map((v) => (original.sentido === "max" ? v.neg() : v)), ...Array(m).fill(Fracao.de(0))];
  const r = simplexTabelas(Apad, b, c, original.baseFolgas);
  if (r.status !== "otimo") return { status: r.status };
  const sinal = original.sentido === "max" ? -1 : 1;
  const lam = multiplicadores(Apad, c, r.base);
  return {
    status: "otimo", base: r.base, x: r.x.slice(0, n), z: original.valorOriginal(r.f),
    sombra: lam.map((v) => (sinal < 0 ? v.neg() : v)),
    rhs: faixasRHS(Apad, b, r.base),
    // custos na forma de maximização: c_j em [−max, −min] da forma de minimização
    custos: faixasCustos(Apad, c, r.base).slice(0, n).map((f) => (sinal < 0 ? { min: f.max === null ? null : f.max.neg(), max: f.min === null ? null : f.min.neg() } : f)),
    folgas: r.x.slice(n),
  };
}

function montarSliders() {
  const caixa = $("sliders");
  caixa.replaceChildren();
  const add = (rotulo, id, valor, onInput) => {
    const lab = document.createElement("label");
    lab.htmlFor = id;
    lab.innerHTML = `${rotulo}: <output id="${id}-v">${num(valor)}</output>`;
    const inp = document.createElement("input");
    Object.assign(inp, { type: "range", id, min: 0, max: Math.max(2 * valor, 10), step: Math.max(valor, 10) / 100, value: valor });
    inp.addEventListener("input", () => { onInput(Number(inp.value)); $(`${id}-v`).textContent = num(Number(inp.value)); atualizar(); });
    caixa.append(lab, inp);
  };
  original.b.forEach((v, i) => add(`b<sub>${i + 1}</sub> (R${i + 1})`, `b${i}`, v.valor(), (x) => { atual.b[i] = x; }));
  original.c.forEach((v, j) => add(`c<sub>${j + 1}</sub> (coef. de x<sub>${j + 1}</sub>)`, `c${j}`, v.valor(), (x) => { atual.c[j] = x; }));
}

function atualizar() {
  const s = analisar();
  const R = original.restricoes2d.map((r, i) => ({ ...r, b: atual.b[i] }));
  desenharRegiao(plano, R);
  const res = $("resultado");
  if (s.status !== "otimo") {
    $("narracao").innerHTML = `<p>Com estes dados o problema é ${s.status}.</p>`;
    res.className = `resultado ${s.status}`;
    res.innerHTML = "";
    $("relatorio").replaceChildren();
    return;
  }
  const x = s.x.map((v) => v.valor());
  plano.reta(atual.c, atual.c[0] * x[0] + atual.c[1] * x[1], { stroke: CORES.nivel, "stroke-width": 2, "stroke-dasharray": "7 5" });
  plano.ponto(x, { fill: CORES.otimo, r: 7 }, `x* (${num(x[0])}; ${num(x[1])})`);
  if (regiaoNaJanela(R, plano.xmax, plano.ymax).length === 0) return;
  const nome = (j) => original.nomesTexto[j];
  const mudou = s.base.slice().sort().join() !== base0.slice().sort().join();
  const textos = [
    `Solução ótima: base {${s.base.map(nome).join(", ")}}, x* = (${s.x.join(", ")}), z* = ${s.z}.`,
    `Preços-sombra: ${s.sombra.map((v, i) => `R${i + 1}: ${v}`).join("; ")}. Restrições com folga positiva têm preço-sombra zero.`,
    `Faixas de validade dos lados direitos: ${s.rhs.map((f, i) => `b${i + 1} ∈ [${fx(f.min)}, ${fx(f.max)}]`).join("; ")}.`,
    `Faixas dos coeficientes da função objetivo: ${s.custos.map((f, j) => `c${j + 1} ∈ [${fx(f.min)}, ${fx(f.max)}]`).join("; ")}. Agora mova os controles.`,
  ];
  $("narracao").innerHTML = `<p>${textos[etapa] ?? textos[3]}</p>${mudou ? "<p><strong>A base ótima mudou</strong> em relação aos dados originais: os preços-sombra antigos deixaram de valer.</p>" : ""}`;
  // relatório
  const t = document.createElement("table");
  t.innerHTML = `<caption class="sr-only">Relatório de sensibilidade das restrições</caption>
   <thead><tr><th scope="col">Restrição</th><th scope="col">b atual</th><th scope="col">Folga</th><th scope="col">Preço-sombra</th><th scope="col">Faixa de b</th></tr></thead>`;
  const tb = t.createTBody();
  s.rhs.forEach((f, i) => {
    const tr = tb.insertRow();
    [`R${i + 1}`, num(atual.b[i]), String(s.folgas[i]), String(s.sombra[i]), `[${fx(f.min)}, ${fx(f.max)}]`].forEach((v) => { tr.insertCell().textContent = v; });
  });
  const t2 = document.createElement("table");
  t2.innerHTML = `<caption class="sr-only">Faixas dos coeficientes da função objetivo</caption>
   <thead><tr><th scope="col">Variável</th><th scope="col">c atual</th><th scope="col">Valor ótimo</th><th scope="col">Faixa de c</th></tr></thead>`;
  const tb2 = t2.createTBody();
  s.custos.forEach((f, j) => {
    const tr = tb2.insertRow();
    [`x${j + 1}`, num(atual.c[j]), String(s.x[j]), `[${fx(f.min)}, ${fx(f.max)}]`].forEach((v) => { tr.insertCell().textContent = v; });
  });
  const rolavel = (tab) => Object.assign(document.createElement("div"), { className: "tabela-rolavel" }).appendChild(tab).parentNode;
  $("relatorio").replaceChildren(rolavel(t), rolavel(t2));
  res.className = "resultado otimo";
  res.innerHTML = `<h3>Interpretação</h3><p>${s.sombra.map((v, i) => (v.zero ? `R${i + 1} tem folga ${s.folgas[i]}: mais recurso não aumenta z.` : `Cada unidade a mais em R${i + 1} muda z em ${v}, enquanto b${i + 1} ficar em [${fx(s.rhs[i].min)}, ${fx(s.rhs[i].max)}].`)).join(" ")} Fora da faixa, a base muda e é preciso resolver de novo.</p>`;
}

$("objetivo").value = EXEMPLO_GUIA.obj;
$("restricoes").value = EXEMPLO_GUIA.res;
$("resolver").addEventListener("click", resolverDados);
$("restaurar").addEventListener("click", resolverDados);
resolverDados();
