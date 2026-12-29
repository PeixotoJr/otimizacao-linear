/** OTL-T05 — Enumeração das soluções básicas e correspondência base ↔ vértice. */

import { mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { Plano, CORES } from "../../js/ui/svg.js";
import { tex, texSpan } from "../../js/ui/matematica.js";
import { lerProblemaFolgas, desenharRegiao, EXEMPLO_GUIA } from "../../js/ui/problema2d.js";
import { tabelaNaBase, ErroSimplex } from "../../js/nucleo/simplex.js";
import { ZERO } from "../../js/nucleo/fracao.js";

const $ = (id) => document.getElementById(id);
const plano = new Plano($("figura"));
let P = null;
let bases = [];

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

function combinacoes(n, k) {
  const res = [];
  const rec = (ini, atual) => {
    if (atual.length === k) { res.push([...atual]); return; }
    for (let j = ini; j < n; j++) rec(j + 1, [...atual, j]);
  };
  rec(0, []);
  return res;
}

function enumerar() {
  try {
    P = lerProblemaFolgas($("objetivo").value, $("restricoes").value);
    mostrarErro($("erro"), null);
  } catch (e) { mostrarErro($("erro"), e); return; }
  const N = P.n + P.m;
  bases = combinacoes(N, P.m).map((base) => {
    try {
      const linhas = tabelaNaBase(P.Apad, P.bpad, base);
      const x = Array.from({ length: N }, () => ZERO);
      // tabelaNaBase pode trocar a ordem das linhas; a linha i corresponde a base[i]
      base.forEach((j, i) => { x[j] = linhas[i][N]; });
      const factivel = x.every((v) => v.sinal >= 0);
      const f = P.cpad.reduce((s, cj, j) => s.add(cj.mul(x[j])), ZERO);
      return { base, singular: false, x, factivel, z: P.valorOriginal(f) };
    } catch (e) {
      if (e instanceof ErroSimplex) return { base, singular: true };
      throw e;
    }
  });
  tex($("forma-padrao"), `A = \\left[\\begin{array}{${"r".repeat(N)}}${P.Apad.map((l) => l.map((v) => v.latex()).join(" & ")).join("\\\\")}\\end{array}\\right],\\; b = \\begin{bmatrix}${P.bpad.map((v) => v.latex()).join("\\\\")}\\end{bmatrix}`, { display: true });
  reprodutor.carregar([...bases.map((_, i) => i), "fim"]);
}

const nomeBase = (base) => `\\{${base.map((j) => P.nomes[j]).join(",\\,")}\\}`;

function mostrar(i) {
  const fim = i === bases.length;
  const atual = fim ? null : bases[i];
  const vistos = fim ? bases : bases.slice(0, i + 1);
  const v = desenharRegiao(plano, P.restricoes2d, { extras: vistos.filter((s) => !s.singular).map((s) => [s.x[0].valor(), s.x[1].valor()]) });
  vistos.filter((s) => !s.singular).forEach((s) => {
    const p = [s.x[0].valor(), s.x[1].valor()];
    plano.ponto(p, { fill: s.factivel ? "#0b6b3a" : CORES.otimo, r: s === atual ? 8 : 5, stroke: s === atual ? CORES.anil : "#fff", "stroke-width": s === atual ? 3 : 1 });
  });
  const narr = $("narracao");
  if (fim) {
    const nao = bases.filter((s) => !s.singular);
    const fact = nao.filter((s) => s.factivel);
    const melhor = fact.reduce((a, s) => (a === null || (P.sentido === "max" ? s.z.gt(a.z) : s.z.lt(a.z)) ? s : a), null);
    narr.innerHTML = `<p>${bases.length} partições examinadas: ${nao.length} com B invertível, ${fact.length} factíveis — tantas quanto os vértices da região (${v.length}).</p>`;
    $("resultado").className = "resultado otimo";
    $("resultado").innerHTML = `<h3>Conclusão</h3><p>O melhor vértice é <strong>(${melhor.x[0]}, ${melhor.x[1]})</strong> com z = <strong>${melhor.z}</strong>. Enumerar todas as bases cresce combinatoriamente com <i>n</i> e <i>m</i>; o método simplex percorre apenas vértices adjacentes que melhoram o objetivo.</p>`;
  } else {
    narr.replaceChildren();
    const p = document.createElement("p");
    p.append("Partição ", texSpan(`B = ${nomeBase(atual.base)}`), ": ");
    if (atual.singular) p.append("as colunas são linearmente dependentes (B singular) — não há solução básica.");
    else {
      p.append(texSpan(`\\hat{x} = (${atual.x.map((x) => x.latex()).join(",\\,")})`), atual.factivel
        ? ` — factível: é o vértice (${atual.x[0]}, ${atual.x[1]}), com z = ${atual.z}.`
        : " — infactível: alguma variável básica é negativa (ponto fora da região).");
    }
    narr.append(p);
    $("resultado").className = "resultado";
    $("resultado").innerHTML = "<p>Avance para examinar as demais partições.</p>";
  }
  desenharLista(vistos, atual);
}

function desenharLista(vistos, atual) {
  const t = $("lista");
  t.querySelectorAll("thead, tbody").forEach((e) => e.remove());
  const cab = t.createTHead().insertRow();
  ["#", "Básicas", ...P.nomes.map((s) => s), "Situação", "z"].forEach((h, k) => {
    const th = document.createElement("th");
    th.scope = "col";
    if (k >= 2 && k < 2 + P.nomes.length) th.append(texSpan(h)); else th.textContent = h;
    cab.append(th);
  });
  const corpo = t.createTBody();
  vistos.forEach((s, k) => {
    const tr = corpo.insertRow();
    if (s === atual) tr.style.background = "#e8f0ff";
    tr.insertCell().textContent = k + 1;
    tr.insertCell().append(texSpan(nomeBase(s.base)));
    P.nomes.forEach((_, j) => tr.insertCell().append(s.singular ? "—" : texSpan(s.x[j].latex())));
    tr.insertCell().textContent = s.singular ? "B singular" : s.factivel ? "factível (vértice)" : "infactível";
    tr.insertCell().append(s.singular || !s.factivel ? "—" : texSpan(s.z.latex()));
  });
}

$("objetivo").value = EXEMPLO_GUIA.obj;
$("restricoes").value = EXEMPLO_GUIA.res;
$("resolver").addEventListener("click", enumerar);
enumerar();
