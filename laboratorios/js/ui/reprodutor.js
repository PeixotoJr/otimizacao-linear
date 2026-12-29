/**
 * Reprodutor passo a passo: reiniciar, voltar, avançar, executar/pausar e velocidade.
 *
 * Uso:
 *   const r = new Reprodutor(document.querySelector(".controles"), (i, passo) => desenhar(passo));
 *   r.carregar(listaDePassos);
 *
 * Atalhos de teclado (fora de campos de texto): → avança, ← volta, espaço executa/pausa, Home reinicia.
 */

const VELOCIDADES = [2400, 1600, 1000, 600, 300];

export class Reprodutor {
  constructor(container, aoMostrar) {
    this.aoMostrar = aoMostrar;
    this.passos = [];
    this.i = 0;
    this.timer = null;
    container.innerHTML = `
      <button type="button" class="botao botao--sec" data-acao="reiniciar" aria-label="Reiniciar">⏮ Reiniciar</button>
      <button type="button" class="botao botao--sec" data-acao="voltar" aria-label="Passo anterior">◀ Voltar</button>
      <button type="button" class="botao" data-acao="avancar" aria-label="Próximo passo">Avançar ▶</button>
      <button type="button" class="botao botao--sec" data-acao="executar" aria-pressed="false">⏵ Executar</button>
      <span class="velocidade"><label for="vel-${container.id || "r"}">Velocidade</label>
        <input id="vel-${container.id || "r"}" type="range" min="0" max="4" step="1" value="2" aria-valuetext="média"></span>
      <output aria-live="polite"></output>`;
    this.el = Object.fromEntries([...container.querySelectorAll("[data-acao]")].map((b) => [b.dataset.acao, b]));
    this.vel = container.querySelector("input[type=range]");
    this.contador = container.querySelector("output");
    this.el.reiniciar.addEventListener("click", () => this.ir(0));
    this.el.voltar.addEventListener("click", () => this.ir(this.i - 1));
    this.el.avancar.addEventListener("click", () => this.ir(this.i + 1));
    this.el.executar.addEventListener("click", () => (this.timer ? this.pausar() : this.executar()));
    this.vel.addEventListener("input", () => {
      this.vel.setAttribute("aria-valuetext", ["muito lenta", "lenta", "média", "rápida", "muito rápida"][this.vel.value]);
      if (this.timer) { this.pausar(); this.executar(); }
    });
    document.addEventListener("keydown", (e) => {
      if (e.target.closest("input, textarea, select, [contenteditable]")) return;
      if (e.key === "ArrowRight") { e.preventDefault(); this.ir(this.i + 1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); this.ir(this.i - 1); }
      else if (e.key === "Home") { e.preventDefault(); this.ir(0); }
      else if (e.key === " " && e.target === document.body) { e.preventDefault(); this.el.executar.click(); }
    });
  }

  carregar(passos) {
    this.pausar();
    this.passos = passos;
    this.ir(0);
  }

  ir(i) {
    if (!this.passos.length) return;
    this.i = Math.max(0, Math.min(i, this.passos.length - 1));
    this.aoMostrar(this.i, this.passos[this.i]);
    this.contador.textContent = `Passo ${this.i + 1} de ${this.passos.length}`;
    this.el.voltar.disabled = this.i === 0;
    this.el.reiniciar.disabled = this.i === 0;
    this.el.avancar.disabled = this.i === this.passos.length - 1;
    if (this.i === this.passos.length - 1) this.pausar();
  }

  executar() {
    if (this.i === this.passos.length - 1) this.ir(0);
    this.el.executar.textContent = "⏸ Pausar";
    this.el.executar.setAttribute("aria-pressed", "true");
    this.timer = setInterval(() => this.ir(this.i + 1), VELOCIDADES[this.vel.value]);
  }

  pausar() {
    clearInterval(this.timer);
    this.timer = null;
    if (this.el) {
      this.el.executar.textContent = "⏵ Executar";
      this.el.executar.setAttribute("aria-pressed", "false");
    }
  }
}
