/** OTL-T16 — Fluxo máximo: Ford-Fulkerson, rede residual e corte mínimo. */

import { lerArcos, mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { desenharRede, CORES } from "../../js/ui/svg.js";
import { num } from "../../js/ui/matematica.js";
import { carregarInstancia, arcosParaTexto, posicionar } from "../../js/ui/rede.js";
import { fordFulkerson } from "../../js/nucleo/grafos.js";

const POSICOES = { s: [60, 180], a: [230, 80], b: [230, 280], c: [420, 80], d: [420, 280], t: [590, 180] };
const $ = (id) => document.getElementById(id);
let inst = null;
let rede = null;
let passos = [];

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

async function carregar() {
  try {
    inst = await carregarInstancia("rede_fluxo_maximo");
    $("arcos").value = arcosParaTexto(inst.arcos);
    $("fonte").value = `${inst.fonte} ${inst.sorvedouro}`;
    resolver();
  } catch (e) { mostrarErro($("erro"), e); }
}

function resolver() {
  try {
    const arcos = lerArcos($("arcos").value, { permitirNegativos: false });
    const [s, t] = $("fonte").value.trim().split(/\s+/).map((v) => (/^\d+$/.test(v) ? Number(v) : v));
    const nos = [...new Set(arcos.flatMap(([i, j]) => [i, j]))];
    if (!nos.includes(s) || !nos.includes(t)) throw new Error("fonte e sorvedouro devem aparecer nos arcos");
    const mesmosDados = inst && arcosParaTexto(arcos) === arcosParaTexto(inst.arcos);
    const caminhos = $("ordem").value === "aula" && mesmosDados ? inst.caminhos_aula : [];
    $("ordem").options[0].disabled = !mesmosDados;
    const r = fordFulkerson(arcos, s, t, caminhos);
    rede = { arcos, nos, s, t, r, pos: posicionar(nos, arcos, s, POSICOES) };
    mostrarErro($("erro"), null);
  } catch (e) { mostrarErro($("erro"), e); return; }
  const { r } = rede;
  passos = [{ residual: null, texto: "Fluxo inicial nulo em todos os arcos." }];
  let total = 0;
  r.aumentos.forEach((a, k) => {
    total += a.delta;
    passos.push({ caminho: a.caminho, residual: a.residual, antes: k ? r.aumentos[k - 1].residual : null,
      texto: `Caminho aumentante ${k + 1}: ${a.caminho.join(" → ")}, gargalo ${num(a.delta)}. Fluxo total: ${num(total)}.` });
  });
  passos.push({ residual: r.aumentos.at(-1)?.residual ?? null, corte: true,
    texto: `Não há mais caminho de ${rede.s} a ${rede.t} na rede residual. Os nós alcançáveis a partir de ${rede.s} formam S = {${r.corte.join(", ")}}.` });
  reprodutor.carregar(passos);
}

const chave = (i, j) => `${i}->${j}`;

function mostrar(i) {
  const p = passos[i];
  const { arcos, nos, pos, r } = rede;
  const res = p.residual;
  const cap = Object.fromEntries(arcos.map(([a, b, u]) => [chave(a, b), u]));
  const fluxo = (a, b) => (res ? Math.max(0, cap[chave(a, b)] - res[chave(a, b)]) : 0);
  const noCaminho = (a, b) => p.caminho && p.caminho.some((v, k) => k > 0 && ((p.caminho[k - 1] === a && v === b) || (p.caminho[k - 1] === b && v === a)));
  const S = new Set(p.corte ? r.corte.map(String) : []);
  const noCorte = (a, b) => S.has(String(a)) && !S.has(String(b));
  let arcosDesenho = arcos;
  let rotulo = (a) => `${num(fluxo(a[0], a[1]))}/${num(a[2])}`;
  if ($("residual").checked && res) {
    arcosDesenho = Object.entries(res).filter(([, v]) => v > 0).map(([k, v]) => [...k.split("->").map((x) => (/^\d+$/.test(x) ? Number(x) : x)), v]);
    rotulo = (a) => num(a[2]);
  }
  desenharRede($("figura"), {
    nos, arcos: arcosDesenho, pos, rotulo,
    estiloNo: (v) => ({ fill: S.has(String(v)) ? "#d7f0e1" : v === rede.s || v === rede.t ? "#e8f0ff" : "#fff" }),
    estilo: (a) => (noCaminho(a[0], a[1]) ? { stroke: CORES.caminho, "stroke-width": 3.5, "font-weight": 700 }
      : p.corte && !$("residual").checked && noCorte(a[0], a[1]) ? { stroke: CORES.otimo, "stroke-width": 3, "stroke-dasharray": "7 4", "font-weight": 700 } : {}),
  });
  $("narracao").innerHTML = `<p>${p.texto}${$("residual").checked && res ? " (rede residual: capacidade restante em cada sentido)" : ""}</p>`;
  const caixa = $("resultado");
  if (p.corte) {
    const corte = arcos.filter(([a, b]) => noCorte(a, b));
    const capCorte = corte.reduce((s, a) => s + a[2], 0);
    caixa.className = "resultado otimo";
    caixa.innerHTML = `<h3>Fluxo máximo = ${num(r.valor)}</h3><p>Corte mínimo: ${corte.map(([a, b, u]) => `(${a},${b}) = ${num(u)}`).join(" + ")} = <strong>${num(capCorte)}</strong>, igual ao fluxo máximo (teorema do fluxo máximo e corte mínimo). Os arcos do corte estão saturados: são os gargalos da rede.</p>`;
  } else { caixa.className = "resultado"; caixa.innerHTML = "<p>Avance para o próximo caminho aumentante.</p>"; }
}

$("resolver").addEventListener("click", resolver);
$("ordem").addEventListener("change", resolver);
$("residual").addEventListener("change", () => mostrar(reprodutor.i));
carregar();
