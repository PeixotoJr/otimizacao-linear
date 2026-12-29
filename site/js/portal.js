/* Portal: menu em telas estreitas e renderização das equações ($...$ e $$...$$) com KaTeX. */
(function () {
  "use strict";
  document.addEventListener("DOMContentLoaded", function () {
    var botao = document.querySelector(".topo__menu");
    var nav = document.querySelector(".topo nav");
    if (botao && nav) {
      botao.addEventListener("click", function () {
        var aberto = nav.classList.toggle("aberto");
        botao.setAttribute("aria-expanded", String(aberto));
      });
    }
    if (typeof window.renderMathInElement === "function") {
      window.renderMathInElement(document.getElementById("conteudo"), {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false },
        ],
        ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"],
        throwOnError: false,
      });
    }
  });
})();
