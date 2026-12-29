/**
 * Desenho de tabelas simplex (formato dos slides: linhas das básicas, linha de
 * custos relativos com -f à direita).
 */

import { texSpan } from "./matematica.js";

/**
 * @param {object} t tabela {base, linhas, cRel, menosF, entra?, linhaPivo?}
 * @param {string[]} nomes nomes TeX das colunas (ex.: ["x_1", "x_2", "f_1"])
 * @param {object} opcoes { razoes?: (Fracao|null)[], aoClicar?: (i, j) => void, clicaveis?: (i, j) => boolean,
 *                          rotuloCustos?: string }
 */
export function desenharTabela(t, nomes, opcoes = {}) {
  const n = nomes.length;
  const tab = document.createElement("table");
  tab.className = "tabela-simplex";
  const cap = document.createElement("caption");
  cap.className = "sr-only";
  cap.textContent = "Tabela simplex: linhas das variáveis básicas e linha de custos relativos";
  tab.append(cap);
  const cab = tab.createTHead().insertRow();
  const th0 = document.createElement("th");
  th0.scope = "col";
  th0.textContent = "base";
  cab.append(th0);
  nomes.forEach((nome, j) => {
    const th = document.createElement("th");
    th.scope = "col";
    th.append(texSpan(nome));
    if (j === t.entra) th.classList.add("coluna-entra");
    cab.append(th);
  });
  const thb = document.createElement("th");
  thb.scope = "col";
  thb.append(texSpan("\\hat{x}_B"));
  cab.append(thb);
  if (opcoes.razoes) {
    const thr = document.createElement("th");
    thr.scope = "col";
    thr.textContent = "razão";
    cab.append(thr);
  }
  const corpo = tab.createTBody();
  t.linhas.forEach((linha, i) => {
    const tr = corpo.insertRow();
    if (i === t.linhaPivo) tr.classList.add("linha-sai");
    const th = document.createElement("th");
    th.scope = "row";
    th.append(texSpan(nomes[t.base[i]]));
    tr.append(th);
    linha.forEach((v, j) => {
      const td = tr.insertCell();
      td.append(texSpan(v.latex()));
      if (j === t.entra && j < n) td.classList.add("coluna-entra");
      if (j === t.entra && i === t.linhaPivo) td.classList.add("pivo");
      if (j === n && v.sinal < 0) td.classList.add("negativo");
      if (j < n && opcoes.aoClicar && (!opcoes.clicaveis || opcoes.clicaveis(i, j))) {
        td.classList.add("clicavel");
        td.tabIndex = 0;
        td.setAttribute("role", "button");
        td.setAttribute("aria-label", `pivotear na linha de ${nomes[t.base[i]]}, coluna ${nomes[j]}`);
        td.addEventListener("click", () => opcoes.aoClicar(i, j));
        td.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); opcoes.aoClicar(i, j); } });
      }
    });
    if (opcoes.razoes) {
      const td = tr.insertCell();
      const r = opcoes.razoes[i];
      td.append(r === null || r === undefined ? "—" : texSpan(r.latex()));
    }
  });
  const tr = corpo.insertRow();
  tr.className = "custos";
  const th = document.createElement("th");
  th.scope = "row";
  th.append(texSpan(opcoes.rotuloCustos ?? "\\hat{c}"));
  tr.append(th);
  t.cRel.forEach((v, j) => {
    const td = tr.insertCell();
    td.append(texSpan(v.latex()));
    if (j === t.entra) td.classList.add("coluna-entra");
    if (v.sinal < 0) td.classList.add("negativo");
  });
  tr.insertCell().append(texSpan(t.menosF.latex()));
  if (opcoes.razoes) tr.insertCell();
  const caixa = document.createElement("div");
  caixa.className = "tabela-rolavel";
  caixa.append(tab);
  return caixa;
}
