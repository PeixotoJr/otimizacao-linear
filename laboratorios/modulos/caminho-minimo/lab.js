/** OTL-T16 — Caminho mínimo: Dijkstra (rótulos permanentes) × Ford (correção de rótulos). */

import { lerArcos, mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { desenharRede, CORES } from "../../js/ui/svg.js";
import { num } from "../../js/ui/matematica.js";
import { carregarInstancia, arcosParaTexto, posicionar } from "../../js/ui/rede.js";
import { dijkstra, ford, caminho, CircuitoNegativo } from "../../js/nucleo/grafos.js";

const POSICOES = {
  rede_dijkstra_6nos: { 1: [60, 180], 2: [230, 70], 3: [230, 290], 4: [410, 70], 5: [410, 290], 6: [580, 180] },
  rede_ford_4nos: { 1: [80, 180], 2: [320, 70], 3: [320, 290], 4: [560, 180] },
};

const $ = (id) => document.getElementById(id);
let rede = null;
let passos = [];

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

async function carregar() {
  try {
    const d = await carregarInstancia($("exemplo").value);
    $("arcos").value = arcosParaTexto(d.arcos);
    $("origem").value = d.origem_caminho;
    $("algoritmo").value = d.arcos.some((a) => a[2] < 0) ? "ford" : "dijkstra";
    resolver();
  } catch (e) { mostrarErro($("erro"), e); }
}

function resolver() {
  try {
    const arcos = lerArcos($("arcos").value);
    const o = /^-?\d+$/.test($("origem").value.trim()) ? Number($("origem").value) : $("origem").value.trim();
    const nos = [...new Set(arcos.flatMap(([i, j]) => [i, j]))].sort((a, b) => (a > b ? 1 : -1));
    if (!nos.includes(o)) throw new Error(`o nó de origem ${o} não aparece nos arcos`);
    const alg = $("algoritmo").value;
    const r = alg === "dijkstra" ? dijkstra(arcos, o) : ford(arcos, o);
    rede = { arcos, nos, origem: o, alg, r, pos: posicionar(nos, arcos, o, POSICOES[$("exemplo").value]) };
    mostrarErro($("erro"), null);
  } catch (e) {
    if (e instanceof CircuitoNegativo) mostrarErro($("erro"), new Error("a rede tem circuito negativo: não existe caminho mínimo"));
    else if (e instanceof RangeError && $("algoritmo").value === "dijkstra") mostrarErro($("erro"), new Error("Dijkstra exige comprimentos não negativos: escolha o algoritmo de Ford"));
    else mostrarErro($("erro"), e);
    return;
  }
  passos = montarPassos();
  reprodutor.carregar(passos);
}

function montarPassos() {
  const { r, nos, origem, alg } = rede;
  const d0 = Object.fromEntries(nos.map((v) => [v, v === origem ? 0 : Infinity]));
  const p0 = Object.fromEntries(nos.map((v) => [v, null]));
  const lista = [{ d: d0, pred: p0, perm: [], texto: `Rótulos iniciais: d(${origem}) = 0 e ∞ nos demais.` }];
  if (alg === "dijkstra") {
    const d = { ...d0 };
    const pred = { ...p0 };
    const perm = [];
    for (const it of r.iteracoes) {
      perm.push(it.permanente);
      for (const [v, [dv, pv]] of Object.entries(it.rotulos)) { d[v] = dv; pred[v] = pv; }
      const atual = it.atualizados.length ? `atualizados: ${it.atualizados.map((v) => `${v} → ${num(d[v])}`).join(", ")}` : "nenhum rótulo melhora";
      lista.push({ d: { ...d }, pred: { ...pred }, perm: [...perm], exame: it.permanente,
        texto: `O nó ${it.permanente} tem o menor rótulo temporário (${num(it.dPermanente)}) e torna-se permanente; ${atual}.` });
    }
  } else {
    const d = { ...d0 };
    const pred = { ...p0 };
    for (const c of r.correcoes) {
      d[c.arco[1]] = c.depois;
      pred[c.arco[1]] = c.arco[0];
      lista.push({ d: { ...d }, pred: { ...pred }, perm: [], arco: c.arco,
        texto: `Passagem ${c.passagem}, arco (${c.arco[0]}, ${c.arco[1]}): d(${c.arco[1]}) corrigido de ${num(c.antes)} para ${num(c.depois)}${c.depois < 0 || c.antes !== Infinity ? " — um rótulo já atribuído pode voltar a mudar" : ""}.` });
    }
    lista.push({ d: { ...d }, pred: { ...pred }, perm: nos, texto: "Uma passagem completa sem correções: os rótulos são definitivos." });
  }
  return lista;
}

function mostrar(i) {
  const p = passos[i];
  const ultima = i === passos.length - 1;
  const { arcos, nos, pos } = rede;
  const naArvore = (a) => p.pred[a[1]] === a[0] && (ultima || p.perm.includes(a[1]));
  desenharRede($("figura"), {
    nos, arcos, pos,
    rotuloNo: (v) => (p.d[v] === Infinity ? "∞" : `${num(p.d[v])}${p.pred[v] !== null ? ` (${p.pred[v]})` : ""}`),
    estiloNo: (v) => ({ fill: v === p.exame ? "#fff3bf" : p.perm.includes(v) ? "#d7f0e1" : "#fff" }),
    estilo: (a) => (p.arco && a[0] === p.arco[0] && a[1] === p.arco[1] ? { stroke: CORES.otimo, "stroke-width": 3.5 }
      : naArvore(a) ? { stroke: CORES.caminho, "stroke-width": 3.5, "font-weight": 700 } : {}),
  });
  $("narracao").innerHTML = `<p>${p.texto}</p>`;
  const tab = document.createElement("table");
  tab.innerHTML = `<caption class="sr-only">Rótulos dos nós neste passo</caption><thead><tr><th scope="col">Nó</th>${nos.map((v) => `<th scope="col">${v}</th>`).join("")}</tr></thead>`;
  const tb = tab.createTBody();
  [["d", (v) => num(p.d[v])], ["pred", (v) => p.pred[v] ?? "—"], ["situação", (v) => (p.perm.includes(v) ? "perm." : "temp.")]]
    .slice(0, rede.alg === "dijkstra" ? 3 : 2).forEach(([rot, f]) => {
      const tr = tb.insertRow();
      const th = document.createElement("th");
      th.scope = "row";
      th.textContent = rot;
      tr.append(th);
      nos.forEach((v) => { tr.insertCell().textContent = f(v); });
    });
  $("rotulos").replaceChildren(tab);
  const res = $("resultado");
  if (ultima) {
    const alcancaveis = nos.filter((v) => p.d[v] !== Infinity && v !== rede.origem);
    res.className = "resultado otimo";
    res.innerHTML = `<h3>Árvore de caminhos mínimos a partir de ${rede.origem}</h3><ul>${alcancaveis.map((v) => `<li>até ${v}: ${caminho(p.pred, v).join(" → ")} (comprimento ${num(p.d[v])})</li>`).join("")}</ul>`
      + (nos.some((v) => p.d[v] === Infinity) ? `<p>Inalcançáveis: ${nos.filter((v) => p.d[v] === Infinity).join(", ")}.</p>` : "")
      + (rede.arcos.some((a) => a[2] < 0) ? "<p>Com arcos negativos, Dijkstra pode errar porque um nó permanente ainda poderia ser melhorado; por isso o laboratório exige Ford nesse caso.</p>" : "");
  } else { res.className = "resultado"; res.innerHTML = "<p>Avance para o próximo passo.</p>"; }
}

$("exemplo").addEventListener("change", carregar);
$("resolver").addEventListener("click", resolver);
$("algoritmo").addEventListener("change", resolver);
carregar();
