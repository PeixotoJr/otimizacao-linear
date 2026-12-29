/** Comportamentos comuns às páginas: menu móvel e renderização de equações. */

import { renderizarEquacoes } from "./matematica.js";

export function iniciarPagina() {
  const botao = document.querySelector(".topo__menu");
  const nav = document.querySelector(".topo nav");
  if (botao && nav) {
    botao.addEventListener("click", () => {
      const aberto = nav.classList.toggle("aberto");
      botao.setAttribute("aria-expanded", String(aberto));
    });
  }
  renderizarEquacoes();
}

iniciarPagina();
