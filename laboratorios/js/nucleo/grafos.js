/**
 * Algoritmos em redes (Cap. 4), com o mesmo comportamento que `otimizacao.redes`.
 * Arcos: [i, j, peso]. Nós: números ou textos.
 */

const ordenar = (nos) => [...nos].sort((a, b) => (typeof a === "number" && typeof b === "number" ? a - b : String(a).localeCompare(String(b))));
const nosDe = (arcos, extra = []) => ordenar(new Set([...arcos.flatMap(([i, j]) => [i, j]), ...extra]));

export class CircuitoNegativo extends Error {}

/** Dijkstra; registra, por iteração, o nó tornado permanente e os rótulos temporários. */
export function dijkstra(arcos, origem) {
  if (arcos.some(([, , w]) => w < 0)) throw new RangeError("Dijkstra exige comprimentos não negativos; use ford()");
  const nos = nosDe(arcos, [origem]);
  const suc = new Map(nos.map((v) => [v, []]));
  arcos.forEach(([i, j, w]) => suc.get(i).push([j, w]));
  const d = new Map(nos.map((v) => [v, Infinity]));
  const pred = new Map(nos.map((v) => [v, null]));
  d.set(origem, 0);
  const temp = new Set(nos);
  const iteracoes = [];
  while (temp.size) {
    let k = null;
    for (const v of nos) if (temp.has(v) && (k === null || d.get(v) < d.get(k))) k = v;
    if (d.get(k) === Infinity) break;
    temp.delete(k);
    const atualizados = [];
    for (const [j, w] of suc.get(k)) {
      if (temp.has(j) && d.get(k) + w < d.get(j)) {
        d.set(j, d.get(k) + w);
        pred.set(j, k);
        atualizados.push(j);
      }
    }
    iteracoes.push({
      permanente: k,
      dPermanente: d.get(k),
      atualizados,
      rotulos: Object.fromEntries(nos.filter((v) => temp.has(v)).map((v) => [v, [d.get(v), pred.get(v)]])),
    });
  }
  return { d: Object.fromEntries(d), pred: Object.fromEntries(pred), iteracoes };
}

/** Ford (correção de rótulos); registra cada correção feita. */
export function ford(arcos, origem) {
  const nos = nosDe(arcos, [origem]);
  const d = new Map(nos.map((v) => [v, Infinity]));
  const pred = new Map(nos.map((v) => [v, null]));
  d.set(origem, 0);
  const correcoes = [];
  for (let passagem = 1; passagem < nos.length; passagem++) {
    let mudou = false;
    for (const [i, j, w] of arcos) {
      if (d.get(i) + w < d.get(j)) {
        correcoes.push({ passagem, arco: [i, j], antes: d.get(j), depois: d.get(i) + w });
        d.set(j, d.get(i) + w);
        pred.set(j, i);
        mudou = true;
      }
    }
    if (!mudou) break;
  }
  if (arcos.some(([i, j, w]) => d.get(i) + w < d.get(j))) throw new CircuitoNegativo("a rede contém circuito negativo");
  return { d: Object.fromEntries(d), pred: Object.fromEntries(pred), correcoes };
}

/** Caminho da origem ao destino a partir dos predecessores. */
export function caminho(pred, destino) {
  const seq = [destino];
  const visto = new Set(seq.map(String));
  while (pred[seq[0]] !== null && pred[seq[0]] !== undefined) {
    const p = pred[seq[0]];
    if (visto.has(String(p))) throw new RangeError("predecessores com ciclo");
    visto.add(String(p));
    seq.unshift(p);
  }
  return seq;
}

/** Kruskal; registra cada aresta examinada e se foi aceita. */
export function kruskal(arestas) {
  const pai = new Map();
  const raiz = (v) => { while (pai.get(v) !== v) v = pai.get(v); return v; };
  nosDe(arestas).forEach((v) => pai.set(v, v));
  const ordem = [...arestas].map((a, idx) => [a, idx]).sort((p, q) => p[0][2] - q[0][2] || p[1] - q[1]).map(([a]) => a);
  const arvore = [];
  const passos = [];
  for (const [i, j, w] of ordem) {
    const ri = raiz(i);
    const rj = raiz(j);
    const aceita = ri !== rj;
    if (aceita) { pai.set(ri, rj); arvore.push([i, j, w]); }
    passos.push({ aresta: [i, j, w], aceita });
  }
  return { arvore, custo: arvore.reduce((s, a) => s + a[2], 0), passos };
}

const chave = (i, j) => `${i}\u0000${j}`;

/**
 * Ford-Fulkerson: primeiro os `caminhos` dados, depois busca em largura na
 * rede residual (vizinhos em ordem textual). Registra a rede residual após cada aumento.
 */
export function fordFulkerson(arcos, s, t, caminhos = []) {
  const cap = new Map();
  arcos.forEach(([i, j, u]) => cap.set(chave(i, j), (cap.get(chave(i, j)) ?? 0) + u));
  const res = new Map(cap);
  const adj = new Map();
  const pares = [...cap.keys()].map((k) => k.split("\u0000"));
  const nomes = new Map(arcos.flatMap(([i, j]) => [[String(i), i], [String(j), j]]));
  for (const [a, b] of pares) if (!res.has(chave(b, a))) res.set(chave(b, a), 0);
  for (const k of res.keys()) {
    const [a, b] = k.split("\u0000");
    if (!adj.has(a)) adj.set(a, []);
    adj.get(a).push(b);
  }
  const gargalo = (seq) => Math.min(...seq.slice(1).map((v, k) => res.get(chave(seq[k], v)) ?? 0));
  const aumentar = (seq, delta) => seq.slice(1).forEach((v, k) => {
    res.set(chave(seq[k], v), res.get(chave(seq[k], v)) - delta);
    res.set(chave(v, seq[k]), res.get(chave(v, seq[k])) + delta);
  });
  const bfs = () => {
    const pred = new Map([[String(s), null]]);
    const fila = [String(s)];
    while (fila.length) {
      const v = fila.shift();
      for (const w of [...(adj.get(v) ?? [])].sort()) {
        if (!pred.has(w) && res.get(chave(v, w)) > 0) { pred.set(w, v); fila.push(w); }
      }
    }
    return pred;
  };
  const fotografia = () => Object.fromEntries([...res].map(([k, v]) => [k.replace("\u0000", "->"), v]));
  const aumentos = [];
  for (const seq0 of caminhos) {
    const seq = seq0.map(String);
    const delta = gargalo(seq);
    if (!(delta > 0)) throw new RangeError(`o caminho ${seq.join("-")} não é aumentante`);
    aumentar(seq, delta);
    aumentos.push({ caminho: seq.map((v) => nomes.get(v)), delta, residual: fotografia() });
  }
  for (;;) {
    const pred = bfs();
    if (!pred.has(String(t))) break;
    const seq = [String(t)];
    while (pred.get(seq[0]) !== null) seq.unshift(pred.get(seq[0]));
    const delta = gargalo(seq);
    aumentar(seq, delta);
    aumentos.push({ caminho: seq.map((v) => nomes.get(v)), delta, residual: fotografia() });
  }
  const fluxo = {};
  for (const [k, u] of cap) fluxo[k.replace("\u0000", "->")] = Math.max(0, u - res.get(k));
  const corte = [...bfs().keys()].map((v) => nomes.get(v));
  return { valor: aumentos.reduce((a, x) => a + x.delta, 0), fluxo, aumentos, corte };
}
