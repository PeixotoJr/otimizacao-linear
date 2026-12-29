/**
 * Renderização de equações com KaTeX (embutido em assets/vendor/katex).
 * Se o KaTeX não carregar, o texto TeX é mostrado como está (o laboratório continua funcionando).
 */

const katex = () => globalThis.katex;

/** Renderiza TeX dentro de `el`. */
export function tex(el, fonte, { display = false } = {}) {
  if (katex()) {
    katex().render(fonte, el, { displayMode: display, throwOnError: false, strict: "ignore" });
  } else {
    el.textContent = fonte;
  }
  return el;
}

/** Cria um elemento <span> com TeX renderizado. */
export function texSpan(fonte, opcoes) {
  return tex(document.createElement("span"), fonte, opcoes);
}

/** Renderiza todos os elementos com atributo data-tex (display se data-display). */
export function renderizarEquacoes(raiz = document) {
  raiz.querySelectorAll("[data-tex]").forEach((el) => {
    tex(el, el.dataset.tex, { display: "display" in el.dataset });
    if (!el.getAttribute("aria-label")) el.setAttribute("aria-label", el.dataset.tex);
  });
}

/** Formata número para exibição: inteiro, ou até 4 casas, com vírgula decimal. */
export function num(v, casas = 4) {
  if (v === Infinity) return "∞";
  if (v === -Infinity) return "−∞";
  if (typeof v !== "number") return String(v);
  const r = Math.round(v * 10 ** casas) / 10 ** casas + 0;
  return String(r).replace(".", ",").replace("-", "−");
}

/** Fração ou número em TeX. */
export function texValor(v) {
  if (v && typeof v.latex === "function") return v.latex();
  return num(v).replace("−", "-");
}
