/** OTL-T07 — Simplex em tabelas: pivoteamento automático ou escolhido pelo aluno. */

import { mostrarErro } from "../../js/ui/entrada.js";
import { Reprodutor } from "../../js/ui/reprodutor.js";
import { desenharTabela } from "../../js/ui/tabela.js";
import { lerProblemaFolgas, EXEMPLO_GUIA } from "../../js/ui/problema2d.js";
import {
  simplexTabelas, tabelaNaBase, fotografar, pivotear, escolherEntrada, escolherSaida, razoes, ErroSimplex,
} from "../../js/nucleo/simplex.js";

const $ = (id) => document.getElementById(id);
let P = null;
let tabelas = [];
let linhasAtuais = null;
let modo = "dantzig";

const reprodutor = new Reprodutor($("controles"), (i) => mostrar(i));

function montar() {
  modo = $("modo").value;
  try {
    P = lerProblemaFolgas($("objetivo").value, $("restricoes").value, { n: null });
    mostrarErro($("erro"), null);
  } catch (e) { mostrarErro($("erro"), e); return; }
  if (modo === "aluno") {
    linhasAtuais = tabelaNaBase(P.Apad, P.bpad, P.baseFolgas);
    tabelas = [fotografar(linhasAtuais, P.baseFolgas, P.cpad)];
  } else {
    try {
      tabelas = simplexTabelas(P.Apad, P.bpad, P.cpad, P.baseFolgas, { regra: modo, maxIter: 60 }).iteracoes;
    } catch (e) {
      if (!(e instanceof ErroSimplex)) throw e;
      mostrarErro($("erro"), new Error(`${e.message}. Use a regra de Bland.`));
      return;
    }
    tabelas.forEach((t) => {
      if (t.entra !== null && t.entra !== undefined) t.razoes = razoes(t, t.entra);
    });
  }
  reprodutor.carregar(tabelas.map((_, i) => i));
}

function situacao(t) {
  const k = escolherEntrada(t, "dantzig");
  if (k === null) return "otimo";
  return escolherSaida(t, k) === null ? "ilimitado" : "continua";
}

function mostrar(i) {
  const t = tabelas[i];
  const ultima = i === tabelas.length - 1;
  const st = situacao(t);
  const narr = $("narracao");
  const nome = (j) => P.nomesTexto[j];
  const z = P.valorOriginal(t.menosF.neg());
  let texto = `Tabela ${i + 1}: base {${t.base.map(nome).join(", ")}}, solução básica com z = ${z}.`;
  if (st === "otimo") texto += " Nenhum custo relativo é negativo: tabela ótima.";
  else if (t.entra !== null && t.entra !== undefined && t.sai !== null && t.sai !== undefined) {
    texto += ` Entra ${nome(t.entra)} (ĉ = ${t.cRel[t.entra]}); a razão mínima indica que sai ${nome(t.sai)}. Pivô = ${t.linhas[t.linhaPivo][t.entra]}.`;
  } else if (st === "ilimitado" && modo !== "aluno") texto += ` Entra ${nome(escolherEntrada(t, modo))}, mas nenhum coeficiente da coluna é positivo: problema ilimitado.`;
  else if (modo === "aluno" && ultima) texto += " Clique num elemento da tabela para escolher o pivô (coluna com ĉ < 0 e linha da razão mínima).";
  narr.innerHTML = `<p>${texto}</p>`;
  const opcoes = {};
  if (t.razoes) opcoes.razoes = t.razoes;
  if (modo === "aluno" && ultima && st === "continua") {
    opcoes.aoClicar = (r, k) => tentarPivo(r, k);
  }
  $("tabela").replaceChildren(desenharTabela(t, P.nomes, opcoes));
  const res = $("resultado");
  if (ultima && st !== "continua") {
    res.className = `resultado ${st}`;
    if (st === "otimo") {
      const x = t.x.slice(0, P.n).map((v) => v.toString());
      const sombra = t.cRel.slice(P.n).map((v) => v.toString());
      res.innerHTML = `<h3>Ótimo após ${tabelas.length - 1} pivoteamento(s)</h3><p>x* = (${x.join(", ")}), z* = ${z}.</p><p>Os custos relativos das folgas (${sombra.join(", ")}) são os preços-sombra das restrições${P.sentido === "max" ? " (no problema de maximização)" : ""}: quanto o objetivo melhora por unidade a mais de cada recurso, dentro da faixa de sensibilidade.</p>`;
    } else res.innerHTML = "<h3>Problema ilimitado</h3><p>A variável que entra pode crescer sem limite mantendo a factibilidade.</p>";
  } else {
    res.className = "resultado";
    res.innerHTML = modo === "aluno" ? "<p>Escolha o próximo pivô.</p>" : "<p>Avance para a próxima tabela.</p>";
  }
}

function tentarPivo(r, k) {
  const t = tabelas.at(-1);
  const n = t.cRel.length;
  let erro = null;
  if (t.base.includes(k)) erro = `${P.nomesTexto[k]} já é básica.`;
  else if (t.cRel[k].sinal >= 0) erro = `O custo relativo de ${P.nomesTexto[k]} é ${t.cRel[k]} (≥ 0): ela não melhora o objetivo.`;
  else if (t.linhas[r][k].sinal <= 0) erro = `O coeficiente ${t.linhas[r][k]} não é positivo: essa linha não limita o crescimento de ${P.nomesTexto[k]}.`;
  else {
    const rz = razoes(t, k);
    const menor = rz.filter((v) => v !== null).reduce((a, v) => (v.lt(a) ? v : a));
    if (!rz[r].eq(menor)) erro = `A razão desta linha é ${rz[r]}, mas a mínima é ${menor}: pivotear aqui tornaria alguma básica negativa.`;
  }
  if (erro) {
    $("narracao").innerHTML = `<p><strong>Pivô inválido.</strong> ${erro}</p>`;
    return;
  }
  t.entra = k;
  t.sai = t.base[r];
  t.linhaPivo = r;
  t.razoes = razoes(t, k);
  const base = [...t.base];
  pivotear(linhasAtuais, r, k);
  base[r] = k;
  tabelas.push(fotografar(linhasAtuais, base, P.cpad));
  if (tabelas.length > 80 || n > 60) return;
  reprodutor.passos = tabelas.map((_, i) => i);
  reprodutor.ir(tabelas.length - 1);
}

$("objetivo").value = EXEMPLO_GUIA.obj;
$("restricoes").value = EXEMPLO_GUIA.res;
$("resolver").addEventListener("click", montar);
$("modo").addEventListener("change", montar);
montar();
