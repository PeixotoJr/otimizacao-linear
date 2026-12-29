/**
 * Geometria da otimização linear em duas variáveis (Seção 2.5).
 * Restrições: a1 x1 + a2 x2 (<=|>=|=) b, e x1, x2 >= 0.
 * Cálculo em ponto flutuante com tolerância (só para desenho e vértices).
 */

export const TOL = 1e-9;

/** Satisfaz a restrição? */
export function satisfaz([x, y], r, tol = 1e-7) {
  const v = r.a[0] * x + r.a[1] * y;
  if (r.tipo === "<=") return v <= r.b + tol;
  if (r.tipo === ">=") return v >= r.b - tol;
  return Math.abs(v - r.b) <= tol;
}

export const naoNegatividade = [
  { a: [1, 0], tipo: ">=", b: 0, nome: "x1 >= 0" },
  { a: [0, 1], tipo: ">=", b: 0, nome: "x2 >= 0" },
];

function intersecao(r, s) {
  const det = r.a[0] * s.a[1] - r.a[1] * s.a[0];
  if (Math.abs(det) < TOL) return null;
  return [(r.b * s.a[1] - r.a[1] * s.b) / det, (r.a[0] * s.b - r.b * s.a[0]) / det];
}

const arred = (v) => Math.round(v * 1e9) / 1e9 + 0;

/** Vértices da região factível (com x >= 0), em ordem anti-horária. */
export function vertices(restricoes) {
  const todas = [...restricoes, ...naoNegatividade];
  const pts = [];
  for (let i = 0; i < todas.length; i++) {
    for (let j = i + 1; j < todas.length; j++) {
      const p = intersecao(todas[i], todas[j]);
      if (p && todas.every((r) => satisfaz(p, r))) {
        const q = p.map(arred);
        if (!pts.some((o) => Math.hypot(o[0] - q[0], o[1] - q[1]) < 1e-7)) pts.push(q);
      }
    }
  }
  return ordenarAntiHorario(pts);
}

export function ordenarAntiHorario(pts) {
  if (pts.length < 3) return pts;
  const cx = pts.reduce((s, p) => s + p[0], 0) / pts.length;
  const cy = pts.reduce((s, p) => s + p[1], 0) / pts.length;
  return [...pts].sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
}

/**
 * Recorta a caixa [0, X] x [0, Y] pelos semiplanos (Sutherland-Hodgman).
 * Devolve o polígono desenhável da região factível (vazio se infactível na caixa).
 * Restrições de igualdade produzem segmentos (polígono degenerado).
 */
export function regiaoNaJanela(restricoes, X, Y) {
  let poli = [[0, 0], [X, 0], [X, Y], [0, Y]];
  const semiplanos = [];
  for (const r of restricoes) {
    if (r.tipo === "=") {
      semiplanos.push({ ...r, tipo: "<=" }, { ...r, tipo: ">=" });
    } else semiplanos.push(r);
  }
  for (const r of semiplanos) {
    const dentro = (p) => satisfaz(p, r, 1e-9);
    const saida = [];
    for (let i = 0; i < poli.length; i++) {
      const p = poli[i];
      const q = poli[(i + 1) % poli.length];
      const dp = dentro(p);
      const dq = dentro(q);
      if (dp) saida.push(p);
      if (dp !== dq) {
        const vp = r.a[0] * p[0] + r.a[1] * p[1] - r.b;
        const vq = r.a[0] * q[0] + r.a[1] * q[1] - r.b;
        const t = vp / (vp - vq);
        saida.push([p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]);
      }
    }
    poli = saida;
    if (!poli.length) break;
  }
  return poli;
}

/** Restrições ativas num ponto. */
export function ativas([x, y], restricoes, tol = 1e-7) {
  return restricoes.map((r, i) => i).filter((i) => {
    const r = restricoes[i];
    return Math.abs(r.a[0] * x + r.a[1] * y - r.b) <= tol;
  });
}

/**
 * Classifica o problema 2D: "otimo" (único ou múltiplos), "ilimitado" ou
 * "infactivel", testando vértices e as direções extremas da região.
 */
export function resolverGrafico(c, restricoes, sentido = "max") {
  const v = vertices(restricoes);
  if (!v.length) return { status: "infactivel", vertices: v };
  const s = sentido === "max" ? 1 : -1;
  // direções de recessão: x >= 0 com A d <= 0 (<=), A d >= 0 (>=), A d = 0 (=)
  const dirs = [];
  const candidatos = [[1, 0], [0, 1]];
  for (const r of restricoes) candidatos.push([r.a[1], -r.a[0]], [-r.a[1], r.a[0]]);
  for (const d of candidatos) {
    const nd = Math.hypot(...d);
    if (nd < TOL) continue;
    const u = [d[0] / nd, d[1] / nd];
    if (u[0] < -TOL || u[1] < -TOL) continue;
    const ok = restricoes.every((r) => {
      const ad = r.a[0] * u[0] + r.a[1] * u[1];
      return r.tipo === "<=" ? ad <= TOL : r.tipo === ">=" ? ad >= -TOL : Math.abs(ad) <= TOL;
    });
    if (ok) dirs.push(u);
  }
  if (dirs.some((u) => s * (c[0] * u[0] + c[1] * u[1]) > TOL)) return { status: "ilimitado", vertices: v, direcoes: dirs };
  const valores = v.map((p) => c[0] * p[0] + c[1] * p[1]);
  const z = sentido === "max" ? Math.max(...valores) : Math.min(...valores);
  const otimos = v.filter((_, i) => Math.abs(valores[i] - z) <= 1e-7 * Math.max(1, Math.abs(z)));
  const raioOtimo = dirs.some((u) => Math.abs(c[0] * u[0] + c[1] * u[1]) <= TOL);
  return {
    status: "otimo",
    vertices: v,
    valores,
    x: otimos[0],
    z: arred(z),
    otimosMultiplos: otimos.length > 1 || raioOtimo,
    verticesOtimos: otimos,
  };
}
