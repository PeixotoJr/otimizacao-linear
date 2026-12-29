/**
 * Desenho em SVG: plano cartesiano (região factível, retas, curvas de nível) e
 * redes (nós, arcos com rótulos e setas).
 */

const NS = "http://www.w3.org/2000/svg";

export const CORES = {
  regiao: "#87b7fe",
  borda: "#132190",
  anil: "#004af7",
  restricoes: ["#004af7", "#b3261e", "#0b6b3a", "#8a4b00", "#6a1b9a", "#00695c", "#ad1457"],
  nivel: "#132190",
  otimo: "#b3261e",
  caminho: "#004af7",
  cinza: "#8a97b8",
};

export function el(nome, attrs = {}, filhos = []) {
  const e = document.createElementNS(NS, nome);
  for (const [k, v] of Object.entries(attrs)) if (v !== undefined && v !== null) e.setAttribute(k, v);
  for (const f of [].concat(filhos)) e.append(f);
  return e;
}

/** Plano cartesiano com escala automática. */
export class Plano {
  constructor(svg, { xmax = 50, ymax = 50, margem = 46, largura = 560, altura = 460 } = {}) {
    this.svg = svg;
    this.m = margem;
    this.L = largura;
    this.H = altura;
    svg.setAttribute("viewBox", `0 0 ${largura} ${altura}`);
    this.escala(xmax, ymax);
  }

  escala(xmax, ymax) {
    this.xmax = xmax;
    this.ymax = ymax;
  }

  X(x) { return this.m + (x / this.xmax) * (this.L - 1.6 * this.m); }
  Y(y) { return this.H - this.m - (y / this.ymax) * (this.H - 1.6 * this.m); }
  /** Coordenadas do problema a partir de um evento de ponteiro. */
  doEvento(ev) {
    const p = this.svg.createSVGPoint();
    p.x = ev.clientX;
    p.y = ev.clientY;
    const q = p.matrixTransform(this.svg.getScreenCTM().inverse());
    return [((q.x - this.m) / (this.L - 1.6 * this.m)) * this.xmax, ((this.H - this.m - q.y) / (this.H - 1.6 * this.m)) * this.ymax];
  }

  limpar() { this.svg.replaceChildren(); }

  eixos(rotX = "x₁", rotY = "x₂") {
    const g = el("g", { "aria-hidden": "true" });
    const passo = (v) => { const p = 10 ** Math.floor(Math.log10(v / 5)); return [1, 2, 5, 10].map((k) => k * p).find((k) => v / k <= 8); };
    const px = passo(this.xmax);
    const py = passo(this.ymax);
    for (let x = 0; x <= this.xmax + 1e-9; x += px) {
      g.append(el("line", { x1: this.X(x), y1: this.Y(0), x2: this.X(x), y2: this.Y(this.ymax), stroke: "#e6ecf7" }));
      g.append(el("text", { x: this.X(x), y: this.Y(0) + 16, "text-anchor": "middle", "font-size": 11, fill: "#3d4766" }, String(+x.toFixed(6))));
    }
    for (let y = 0; y <= this.ymax + 1e-9; y += py) {
      g.append(el("line", { x1: this.X(0), y1: this.Y(y), x2: this.X(this.xmax), y2: this.Y(y), stroke: "#e6ecf7" }));
      g.append(el("text", { x: this.X(0) - 6, y: this.Y(y) + 4, "text-anchor": "end", "font-size": 11, fill: "#3d4766" }, String(+y.toFixed(6))));
    }
    g.append(el("line", { x1: this.X(0), y1: this.Y(0), x2: this.X(this.xmax), y2: this.Y(0), stroke: "#132190", "stroke-width": 1.5 }));
    g.append(el("line", { x1: this.X(0), y1: this.Y(0), x2: this.X(0), y2: this.Y(this.ymax), stroke: "#132190", "stroke-width": 1.5 }));
    g.append(el("text", { x: this.X(this.xmax), y: this.Y(0) + 32, "text-anchor": "end", "font-size": 13, fill: "#132190" }, rotX));
    g.append(el("text", { x: this.X(0) + 8, y: this.Y(this.ymax) - 8, "font-size": 13, fill: "#132190" }, rotY));
    this.svg.append(g);
  }

  poligono(pts, attrs = {}) {
    if (!pts.length) return null;
    const e = el("polygon", { points: pts.map(([x, y]) => `${this.X(x)},${this.Y(y)}`).join(" "), ...attrs });
    this.svg.append(e);
    return e;
  }

  /** Reta a1 x + a2 y = b recortada à janela. */
  reta(a, b, attrs = {}, rotulo = null) {
    const pts = [];
    const X = this.xmax;
    const Y = this.ymax;
    if (Math.abs(a[1]) > 1e-12) { pts.push([0, b / a[1]], [X, (b - a[0] * X) / a[1]]); }
    if (Math.abs(a[0]) > 1e-12) { pts.push([b / a[0], 0], [(b - a[1] * Y) / a[0], Y]); }
    const dentro = pts.filter(([x, y]) => x >= -1e-9 && x <= X + 1e-9 && y >= -1e-9 && y <= Y + 1e-9);
    const uni = dentro.filter((p, i) => dentro.findIndex((q) => Math.hypot(p[0] - q[0], p[1] - q[1]) < 1e-9) === i);
    if (uni.length < 2) return null;
    const [p, q] = uni;
    const e = el("line", { x1: this.X(p[0]), y1: this.Y(p[1]), x2: this.X(q[0]), y2: this.Y(q[1]), ...attrs });
    this.svg.append(e);
    if (rotulo) {
      // rótulo a 80% do segmento (lado mais alto), mantido dentro da janela
      const [a0, a1] = p[1] >= q[1] ? [p, q] : [q, p];
      const px = this.X(a0[0] + 0.2 * (a1[0] - a0[0]));
      const py = this.Y(a0[1] + 0.2 * (a1[1] - a0[1]));
      const largura = rotulo.length * 6.6;
      const x = Math.min(Math.max(px + 6, this.m + 4), this.L - largura - 6);
      const y = Math.min(Math.max(py - 6, 14), this.H - this.m - 6);
      this.svg.append(el("text", { x, y, "font-size": 12, fill: attrs.stroke, "paint-order": "stroke", stroke: "#fff", "stroke-width": 3 }, rotulo));
    }
    return e;
  }

  ponto([x, y], attrs = {}, rotulo = null, deslocar = [8, -8]) {
    const e = el("circle", { cx: this.X(x), cy: this.Y(y), r: 5, ...attrs });
    this.svg.append(e);
    if (rotulo) this.svg.append(el("text", { x: this.X(x) + deslocar[0], y: this.Y(y) + deslocar[1], "font-size": 12, fill: attrs.fill ?? "#132190", "font-weight": 600 }, rotulo));
    return e;
  }

  seta(de, para, attrs = {}) {
    this.marcador();
    const e = el("line", { x1: this.X(de[0]), y1: this.Y(de[1]), x2: this.X(para[0]), y2: this.Y(para[1]), "marker-end": "url(#seta)", ...attrs });
    this.svg.append(e);
    return e;
  }

  caminho(pts, attrs = {}) {
    if (pts.length < 2) return null;
    this.marcador();
    const e = el("polyline", { points: pts.map(([x, y]) => `${this.X(x)},${this.Y(y)}`).join(" "), fill: "none", ...attrs });
    this.svg.append(e);
    return e;
  }

  marcador() {
    if (this.svg.querySelector("#seta")) return;
    this.svg.prepend(el("defs", {}, el("marker", { id: "seta", viewBox: "0 0 10 10", refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" },
      el("path", { d: "M0,0 L10,5 L0,10 z", fill: "context-stroke" }))));
  }
}

/**
 * Desenha uma rede orientada. `pos` = {no: [x, y]} em coordenadas do viewBox.
 * `estilo(arco)` devolve atributos extras por arco; `rotulo(arco)` o texto.
 */
export function desenharRede(svg, { nos, arcos, pos, estiloNo = () => ({}), rotuloNo = (v) => String(v), estilo = () => ({}), rotulo = (a) => String(a[2]), largura = 640, altura = 360, raio = 18 }) {
  svg.setAttribute("viewBox", `0 0 ${largura} ${altura}`);
  svg.replaceChildren();
  const defs = el("defs");
  const cores = new Set(["#3d4766", CORES.caminho, CORES.otimo, CORES.cinza, "#0b6b3a"]);
  for (const cor of cores) {
    defs.append(el("marker", { id: `ponta-${cor.slice(1)}`, viewBox: "0 0 10 10", refX: 10, refY: 5, markerWidth: 11, markerHeight: 11, markerUnits: "userSpaceOnUse", orient: "auto" },
      el("path", { d: "M0,0 L10,5 L0,10 z", fill: cor })));
  }
  svg.append(defs);
  const pares = new Set(arcos.map(([i, j]) => `${i}|${j}`));
  for (const a of arcos) {
    const [i, j] = a;
    const [x1, y1] = pos[i];
    const [x2, y2] = pos[j];
    const ex = estilo(a);
    const cor = ex.stroke ?? "#3d4766";
    const d = Math.hypot(x2 - x1, y2 - y1);
    const ux = (x2 - x1) / d;
    const uy = (y2 - y1) / d;
    const curva = pares.has(`${j}|${i}`) ? 18 : 0;
    const mx = (x1 + x2) / 2 - uy * curva;
    const my = (y1 + y2) / 2 + ux * curva;
    const sx = x1 + ux * raio;
    const sy = y1 + uy * raio;
    const tx = x2 - ux * (raio + 2);
    const ty = y2 - uy * (raio + 2);
    svg.append(el("path", {
      d: curva ? `M${sx},${sy} Q${mx},${my} ${tx},${ty}` : `M${sx},${sy} L${tx},${ty}`,
      fill: "none", stroke: cor, "stroke-width": ex["stroke-width"] ?? 1.6, "stroke-dasharray": ex["stroke-dasharray"],
      "marker-end": `url(#ponta-${cor.slice(1)})`, opacity: ex.opacity,
    }));
    const lx = curva ? mx : (x1 + x2) / 2 - uy * 12;
    const ly = curva ? my : (y1 + y2) / 2 + ux * 12;
    const txt = rotulo(a);
    if (txt !== "") {
      svg.append(el("rect", { x: lx - 4 - txt.length * 3.4, y: ly - 10, width: txt.length * 6.8 + 8, height: 16, rx: 4, fill: "#fff", opacity: 0.9 }));
      svg.append(el("text", { x: lx, y: ly + 2, "text-anchor": "middle", "font-size": 12, fill: cor, "font-weight": ex["font-weight"] ?? 500 }, txt));
    }
  }
  for (const v of nos) {
    const [x, y] = pos[v];
    const ex = estiloNo(v);
    svg.append(el("circle", { cx: x, cy: y, r: raio, fill: ex.fill ?? "#fff", stroke: ex.stroke ?? "#132190", "stroke-width": ex["stroke-width"] ?? 2 }));
    svg.append(el("text", { x, y: y + 4, "text-anchor": "middle", "font-size": 13, "font-weight": 700, fill: ex.texto ?? "#132190" }, String(v)));
    const r = rotuloNo(v);
    if (r && r !== String(v)) {
      const abaixo = y > altura / 2;
      svg.append(el("text", { x, y: abaixo ? y + raio + 15 : y - raio - 6, "text-anchor": "middle", "font-size": 12, fill: "#0f1733", "font-weight": 600, "paint-order": "stroke", stroke: "#fff", "stroke-width": 3 }, r));
    }
  }
}
