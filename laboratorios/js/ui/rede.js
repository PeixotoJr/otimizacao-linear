/**
 * Apoio aos laboratórios de redes: leitura das instâncias de dados/didaticos/
 * (fonte única dos dados) e posicionamento dos nós.
 */

/** Caminho relativo de um módulo (laboratorios/modulos/x/) até dados/didaticos/. */
export const DADOS = new URL("../../../dados/didaticos/", import.meta.url.replace("/js/ui/rede.js", "/modulos/x/"));

export async function carregarInstancia(nome) {
  const resp = await fetch(new URL(`${nome}.json`, DADOS));
  if (!resp.ok) throw new Error(`não foi possível ler dados/didaticos/${nome}.json (HTTP ${resp.status})`);
  return resp.json();
}

export const arcosParaTexto = (arcos) => arcos.map((a) => a.join(" ")).join("\n");

/**
 * Posições dos nós: usa `preset` quando todos os nós estão nele; senão, distribui
 * em camadas pela distância (em arcos) a partir da origem.
 */
export function posicionar(nos, arcos, origem, preset = null, { largura = 640, altura = 360 } = {}) {
  if (preset && nos.every((v) => preset[v])) return preset;
  const nivel = new Map([[origem, 0]]);
  const fila = [origem];
  while (fila.length) {
    const v = fila.shift();
    for (const [i, j] of arcos) {
      if (i === v && !nivel.has(j)) { nivel.set(j, nivel.get(v) + 1); fila.push(j); }
    }
  }
  const maxNivel = Math.max(0, ...nivel.values());
  nos.forEach((v) => { if (!nivel.has(v)) nivel.set(v, maxNivel + 1); });
  const camadas = new Map();
  nos.forEach((v) => { const k = nivel.get(v); camadas.set(k, [...(camadas.get(k) ?? []), v]); });
  const nCam = Math.max(...camadas.keys()) + 1;
  const pos = {};
  camadas.forEach((vs, k) => {
    vs.forEach((v, idx) => {
      pos[v] = [50 + (k / Math.max(1, nCam - 1)) * (largura - 100), ((idx + 1) / (vs.length + 1)) * altura];
    });
  });
  return pos;
}
