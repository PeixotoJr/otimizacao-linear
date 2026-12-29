/** OTL-T08 — Método das duas fases, degeneração e ciclagem (exemplo de Beale). */

import { lerObjetivo, lerRestricoes, mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { desenharTabela } from "../../js/ui/tabela.js";
import { tex } from "../../js/ui/matematica.js";
import { formaPadrao } from "../../js/nucleo/pl.js";
import { duasFases, simplexTabelas, razoes, ErroSimplex } from "../../js/nucleo/simplex.js";
import { Fracao } from "../../js/nucleo/fracao.js";

const EXEMPLOS = {
  fase1: { obj: "min 1 1", res: "1 2 >= 4\n3 1 >= 6" },
  infactivel: { obj: "min 1 1", res: "1 1 <= 2\n1 1 >= 5" },
  igualdade: { obj: "max 2 3", res: "1 1 = 10\n-1 -2 <= -4\n1 0 <= 8" },
};
// Exemplo de ciclagem de Beale (forma padrão; folgas x5, x6, x7 na base inicial)
const F = (s) => Fracao.de(s);
const BEALE = {
  A: [["1/4", -8, -1, 9, 1, 0, 0], ["1/2", -12, "-1/2", 3, 0, 1, 0], [0, 0, 1, 0, 0, 0, 1]].map((l) => l.map(F)),
  b: [0, 0, 1].map(F),
  c: ["-3/4", 20, "-1/2", 6, 0, 0, 0].map(F),
  base: [4, 5, 6],
};

const $ = (id) => document.getElementById(id);
let passos = [];
let nomes = [];
let nomesF1 = [];
let resultadoFinal = null;

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

function carregar() {
  const ex = $("exemplo").value;
  $("campos").hidden = ex === "beale";
  if (ex !== "beale") {
    $("objetivo").value = EXEMPLOS[ex].obj;
    $("restricoes").value = EXEMPLOS[ex].res;
  }
  resolver();
}

function resolver() {
  const regra = $("regra").value;
  mostrarErro($("erro"), null);
  if ($("exemplo").value === "beale") return beale(regra);
  let fp;
  try {
    const { sentido, c } = lerObjetivo($("objetivo").value);
    const { A, tipos, b } = lerRestricoes($("restricoes").value, c.length);
    fp = formaPadrao({ sentido, c, A, tipos, b });
  } catch (e) { mostrarErro($("erro"), e); return; }
  nomes = fp.colunas.map((s) => s.replace(/(\D)(\d+)/, "$1_{$2}"));
  const r = duasFases(fp.A, fp.b, fp.c, { regra });
  const m = fp.b.length - r.removidas.length;
  nomesF1 = [...nomes, ...Array.from({ length: m }, (_, i) => `a_{${i + 1}}`)];
  tex($("forma-padrao"), `\\text{forma padrão: } \\min\\; ${fp.c.map((v, j) => (v.zero ? "" : `${v.sinal < 0 ? "-" : "+"}${v.num < 0n ? v.neg().latex() : v.latex()}${nomes[j]}`)).join("").replace(/^\+/, "").replace(/(^|[+-])1(?=[a-z])/g, "$1")}`, { display: true });
  passos = [
    ...r.fase1.map((t) => ({ fase: 1, t })),
    ...(r.fase2 ?? []).map((t) => ({ fase: 2, t })),
  ];
  passos.forEach((p) => { if (p.t.entra !== null && p.t.entra !== undefined) p.t.razoes = razoes(p.t, p.t.entra); });
  resultadoFinal = { ...r, fp };
  reprodutor.carregar(passos.map((_, i) => i));
}

function beale(regra) {
  nomes = Array.from({ length: 7 }, (_, j) => `x_{${j + 1}}`);
  tex($("forma-padrao"), "\\min\\; -\\tfrac34 x_1 + 20x_2 - \\tfrac12 x_3 + 6x_4", { display: true });
  let iteracoes;
  let cicla = false;
  try {
    iteracoes = simplexTabelas(BEALE.A, BEALE.b, BEALE.c, BEALE.base, { regra, maxIter: regra === "dantzig" ? 7 : 50 }).iteracoes;
  } catch (e) {
    if (!(e instanceof ErroSimplex)) throw e;
    iteracoes = e.iteracoes;
    cicla = true;
  }
  passos = iteracoes.map((t) => ({ fase: "beale", t, cicla }));
  passos.forEach((p) => { if (p.t.entra !== null && p.t.entra !== undefined) p.t.razoes = razoes(p.t, p.t.entra); });
  resultadoFinal = { beale: true, cicla, regra, ultima: iteracoes.at(-1) };
  reprodutor.carregar(passos.map((_, i) => i));
}

function mostrar(i) {
  const p = passos[i];
  const t = p.t;
  const ultima = i === passos.length - 1;
  const cols = p.fase === 1 ? nomesF1 : nomes;
  const nt = (j) => cols[j].replace(/[{}_]/g, "");
  let texto;
  if (p.fase === "beale") {
    const repete = passos.slice(0, i).findIndex((q) => q.t.base.join() === t.base.join());
    texto = `Tabela ${i + 1}: base {${t.base.map(nt).join(", ")}}, f = ${t.menosF.neg()}.`;
    if (repete >= 0) texto += ` <strong>A base é a mesma da tabela ${repete + 1}: o método voltou ao ponto de partida (ciclagem).</strong>`;
    else if (t.entra !== null && t.entra !== undefined && t.razoes && t.razoes[t.linhaPivo]?.zero) texto += " Passo nulo (solução degenerada): a base muda, mas o ponto e o valor de f não.";
  } else {
    const fase = p.fase === 1 ? "Fase I (minimiza w = soma das artificiais)" : "Fase II (minimiza f)";
    texto = `${fase}, tabela ${i + 1}: base {${t.base.map(nt).join(", ")}}, ${p.fase === 1 ? "w" : "f"} = ${t.menosF.neg()}.`;
    if (p.fase === 1 && i === resultadoFinal.fase1.length - 1) {
      texto += resultadoFinal.status === "infactivel" ? " O mínimo de w é positivo: não há solução factível." : " w* = 0: as artificiais saíram (ou estão em nível zero) e temos uma base factível.";
    }
  }
  if (t.entra !== null && t.entra !== undefined && t.sai !== null && t.sai !== undefined) texto += ` Entra ${nt(t.entra)}, sai ${nt(t.sai)}.`;
  $("narracao").innerHTML = `<p>${texto}</p>`;
  $("tabela").replaceChildren(desenharTabela(t, cols, { razoes: t.razoes, rotuloCustos: p.fase === 1 ? "\\hat{c}^{\\,w}" : "\\hat{c}" }));
  const res = $("resultado");
  if (!ultima) { res.className = "resultado"; res.innerHTML = "<p>Avance para a próxima tabela.</p>"; return; }
  if (resultadoFinal.beale) {
    res.className = `resultado ${resultadoFinal.cicla ? "infactivel" : "otimo"}`;
    res.innerHTML = resultadoFinal.cicla
      ? "<h3>Ciclagem</h3><p>Com a regra de Dantzig (e desempate pela primeira linha), a sequência de bases se repete após 6 pivoteamentos degenerados, sem nunca melhorar f. Troque para a regra de Bland.</p>"
      : `<h3>Ótimo com a regra de Bland</h3><p>f* = ${resultadoFinal.ultima.menosF.neg()} em ${passos.length - 1} pivoteamentos. A regra de Bland (menor índice para entrar e para desempatar a saída) impede a ciclagem.</p>`;
    return;
  }
  const r = resultadoFinal;
  res.className = `resultado ${r.status}`;
  if (r.status === "infactivel") res.innerHTML = "<h3>Problema infactível</h3><p>A Fase I terminou com w* > 0: as restrições não podem ser satisfeitas ao mesmo tempo.</p>";
  else if (r.status === "ilimitado") res.innerHTML = "<h3>Problema ilimitado</h3><p>Na Fase II, a variável que entra pode crescer indefinidamente.</p>";
  else {
    const x = r.x.slice(0, r.fp.n).map(String);
    const valor = r.fp.sinal < 0 ? r.f.neg() : r.f;
    const extra = r.removidas.length ? ` Restrição(ões) redundante(s) removida(s): ${r.removidas.map((k) => k + 1).join(", ")}.` : "";
    res.innerHTML = `<h3>Solução ótima</h3><p>x* = (${x.join(", ")}), valor ótimo = ${valor} no problema original.${extra}</p>`;
  }
}

$("exemplo").addEventListener("change", carregar);
$("regra").addEventListener("change", resolver);
$("resolver").addEventListener("click", resolver);
carregar();
