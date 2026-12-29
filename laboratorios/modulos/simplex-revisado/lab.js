/** OTL-T06 — Simplex revisado: cálculos de cada iteração e caminho pelos vértices. */

import { mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { Plano, CORES } from "../../js/ui/svg.js";
import { tex } from "../../js/ui/matematica.js";
import { lerProblemaFolgas, desenharRegiao, EXEMPLO_GUIA } from "../../js/ui/problema2d.js";
import { simplexRevisado, ErroSimplex } from "../../js/nucleo/simplex.js";

const $ = (id) => document.getElementById(id);
const plano = new Plano($("figura"));
let P = null;
let R = null;

const reprodutor = new Reprodutor($("controles"), (_, passo) => mostrar(passo));
const vet = (v) => `\\begin{bmatrix}${v.map((x) => x.latex().replace("\\tfrac", "\\frac")).join("\\\\[2pt]")}\\end{bmatrix}`;
const lin = (v) => `(${v.map((x) => x.latex()).join(",\\;")})`;

function resolver() {
  try {
    P = lerProblemaFolgas($("objetivo").value, $("restricoes").value);
    R = simplexRevisado(P.Apad, P.bpad, P.cpad, P.baseFolgas, { regra: $("regra").value });
    mostrarErro($("erro"), null);
  } catch (e) {
    mostrarErro($("erro"), e instanceof ErroSimplex ? new Error(`${e.message}. Tente a regra de Bland.`) : e);
    return;
  }
  const passos = [];
  R.iteracoes.forEach((it, k) => {
    const nb = it.base.map((j) => P.nomes[j]).join(",\\,");
    passos.push({ k, it, etapa: 1, texto: `Iteração ${k + 1}: partição básica B = {${it.base.map((j) => P.nomesTexto[j]).join(", ")}}. Solução básica e valor da função objetivo da forma padrão.`,
      tex: `B=\\{${nb}\\},\\quad \\hat{x}_B = B^{-1}b = ${vet(it.xB)},\\quad f = ${it.f.latex()}` });
    passos.push({ k, it, etapa: 2, texto: "Vetor multiplicador simplex: os preços dos recursos na base atual.",
      tex: `\\lambda^T = c_B^T B^{-1} = ${lin(it.lam)}` });
    const nao = it.cRel.map((_, j) => j).filter((j) => !it.base.includes(j));
    const cr = nao.map((j) => `\\hat{c}_{${P.nomes[j]}} = ${it.cRel[j].latex()}`).join(",\\quad ");
    if (it.status === "otimo") {
      passos.push({ k, it, etapa: 3, fim: true, texto: "Todos os custos relativos são não negativos: a solução básica atual é ótima.", tex: cr });
      return;
    }
    passos.push({ k, it, etapa: 3, texto: `Custos relativos das não básicas. Pela regra ${$("regra").value === "bland" ? "de Bland" : "de Dantzig"}, entra ${P.nomesTexto[it.k]}.`,
      tex: `${cr} \\;\\Rightarrow\\; \\text{entra } ${P.nomes[it.k]}` });
    passos.push({ k, it, etapa: 4, texto: `Direção simplex: como as básicas variam quando ${P.nomesTexto[it.k]} aumenta (x_B = x̂_B − ε y).`,
      tex: `y = B^{-1} a_{${P.nomes[it.k]}} = ${vet(it.y)}` });
    if (it.status === "ilimitado") {
      passos.push({ k, it, etapa: 5, fim: true, texto: "Nenhum componente de y é positivo: a variável pode crescer indefinidamente. Problema ilimitado.", tex: "y \\le 0" });
      return;
    }
    const rz = it.razoes.map((r, i) => (r === null ? null : `\\tfrac{${it.xB[i].latex()}}{${it.y[i].latex()}} = ${r.latex()}`)).filter(Boolean).join(",\\; ");
    passos.push({ k, it, etapa: 5, texto: `Teste da razão: o passo é ε̂ = ${it.passo}; sai ${P.nomesTexto[it.base[it.l]]}, que é a primeira básica a se anular.`,
      tex: `\\hat{\\varepsilon} = \\min\\{${rz}\\} = ${it.passo.latex()} \\;\\Rightarrow\\; \\text{sai } ${P.nomes[it.base[it.l]]}` });
  });
  reprodutor.carregar(passos);
}

function ponto(it) {
  const x = Array(P.n + P.m).fill(0);
  it.base.forEach((j, i) => { x[j] = it.xB[i].valor(); });
  return [x[0], x[1]];
}

function mostrar(p) {
  $("narracao").innerHTML = `<p>${p.texto}</p>`;
  const caixa = document.createElement("div");
  caixa.className = "equacoes";
  tex(caixa, p.tex, { display: true });
  $("calculos").replaceChildren(caixa);
  const percorridos = R.iteracoes.slice(0, p.k + 1).map(ponto);
  desenharRegiao(plano, P.restricoes2d);
  plano.caminho(percorridos, { stroke: CORES.anil, "stroke-width": 3, "marker-end": "url(#seta)" });
  percorridos.forEach((q, i) => plano.ponto(q, { fill: i === p.k ? CORES.otimo : CORES.anil, r: i === p.k ? 7 : 5 }, i === p.k ? `iteração ${p.k + 1}` : null));
  if (p.etapa >= 4 && p.it.y && P.n === 2) {
    // direção simplex no plano x1 x2: variação de (x1, x2) por unidade de ε
    const d = [0, 0];
    if (p.it.k < 2) d[p.it.k] = 1;
    p.it.base.forEach((j, i) => { if (j < 2) d[j] = -p.it.y[i].valor(); });
    const q = ponto(p.it);
    const passo = p.it.passo ? p.it.passo.valor() : 0.25 * plano.xmax;
    plano.seta(q, [q[0] + d[0] * passo, q[1] + d[1] * passo], { stroke: CORES.otimo, "stroke-width": 2.5, "stroke-dasharray": "6 4" });
  }
  const res = $("resultado");
  if (p.fim) {
    res.className = `resultado ${R.status}`;
    if (R.status === "otimo") {
      const x = ponto(p.it);
      res.innerHTML = `<h3>Solução ótima em ${R.iteracoes.length} iteração(ões)</h3><p>x* = (${x.join(", ")}), z* = ${P.valorOriginal(R.f)} no problema original (f* = ${R.f} na forma padrão, que minimiza). Os componentes de λ são os preços-sombra das restrições (convenção de minimização; veja docs/convencoes-de-sinal.md).</p>`;
    } else res.innerHTML = "<h3>Problema ilimitado</h3><p>Ao longo da aresta indicada, a função objetivo melhora sem limite.</p>";
  } else {
    res.className = "resultado";
    res.innerHTML = `<p>Iteração ${p.k + 1}, etapa ${p.etapa} de 5.</p>`;
  }
}

$("objetivo").value = EXEMPLO_GUIA.obj;
$("restricoes").value = EXEMPLO_GUIA.res;
$("resolver").addEventListener("click", resolver);
$("regra").addEventListener("change", resolver);
resolver();
