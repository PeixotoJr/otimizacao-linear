/**
 * Números racionais exatos (numerador e denominador em BigInt).
 *
 * Usados pelo simplex em tabelas para que as tabelas dos laboratórios coincidam
 * com as dos slides e com `fractions.Fraction` do pacote Python `otimizacao`.
 */

function mdc(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}

export class Fracao {
  /**
   * @param {bigint|number} num
   * @param {bigint|number} den
   */
  constructor(num, den = 1n) {
    let n = BigInt(num);
    let d = BigInt(den);
    if (d === 0n) throw new RangeError("denominador nulo");
    if (d < 0n) {
      n = -n;
      d = -d;
    }
    const g = mdc(n, d) || 1n;
    this.num = n / g;
    this.den = d / g;
    Object.freeze(this);
  }

  /** Converte número, texto ("3/4", "-2", "0,25", "1.5") ou Fracao. */
  static de(v) {
    if (v instanceof Fracao) return v;
    if (typeof v === "bigint") return new Fracao(v);
    if (typeof v === "number") {
      if (!Number.isFinite(v)) throw new RangeError(`valor não finito: ${v}`);
      if (Number.isInteger(v)) return new Fracao(BigInt(v));
      return Fracao.de(String(v));
    }
    const s = String(v).trim().replace(",", ".");
    if (s.includes("/")) {
      const [a, b] = s.split("/");
      return Fracao.de(a).div(Fracao.de(b));
    }
    const m = /^([+-]?)(\d*)(?:\.(\d*))?$/.exec(s);
    if (!m || (m[2] === "" && (m[3] ?? "") === "")) throw new SyntaxError(`número inválido: "${v}"`);
    const dec = m[3] ?? "";
    const n = BigInt((m[2] || "0") + dec) * (m[1] === "-" ? -1n : 1n);
    return new Fracao(n, 10n ** BigInt(dec.length));
  }

  add(o) { o = Fracao.de(o); return new Fracao(this.num * o.den + o.num * this.den, this.den * o.den); }
  sub(o) { o = Fracao.de(o); return new Fracao(this.num * o.den - o.num * this.den, this.den * o.den); }
  mul(o) { o = Fracao.de(o); return new Fracao(this.num * o.num, this.den * o.den); }
  div(o) {
    o = Fracao.de(o);
    if (o.num === 0n) throw new RangeError("divisão por zero");
    return new Fracao(this.num * o.den, this.den * o.num);
  }
  neg() { return new Fracao(-this.num, this.den); }
  cmp(o) { o = Fracao.de(o); const d = this.num * o.den - o.num * this.den; return d > 0n ? 1 : d < 0n ? -1 : 0; }
  eq(o) { return this.cmp(o) === 0; }
  lt(o) { return this.cmp(o) < 0; }
  gt(o) { return this.cmp(o) > 0; }
  get sinal() { return this.num > 0n ? 1 : this.num < 0n ? -1 : 0; }
  get zero() { return this.num === 0n; }
  get inteiro() { return this.den === 1n; }
  /** Maior inteiro menor ou igual. */
  piso() {
    const q = this.num / this.den;
    return new Fracao(this.num < 0n && q * this.den !== this.num ? q - 1n : q);
  }
  /** Parte fracionária em [0, 1). */
  frac() { return this.sub(this.piso()); }
  valor() { return Number(this.num) / Number(this.den); }
  toString() { return this.den === 1n ? `${this.num}` : `${this.num}/${this.den}`; }
  /** Representação LaTeX (\tfrac para não inteiros). */
  latex() {
    if (this.den === 1n) return `${this.num}`;
    const s = this.num < 0n ? "-" : "";
    const n = this.num < 0n ? -this.num : this.num;
    return `${s}\\tfrac{${n}}{${this.den}}`;
  }
  toJSON() { return this.toString(); }
}

export const ZERO = new Fracao(0n);
export const UM = new Fracao(1n);

/** Converte uma matriz ou vetor (aninhado) para Fracao. */
export function fracoes(v) {
  return Array.isArray(v) ? v.map(fracoes) : Fracao.de(v);
}

/** Menor elemento segundo `chave` (primeiro em caso de empate). */
export function argMin(itens, chave) {
  let melhor = null;
  let melhorChave = null;
  for (const it of itens) {
    const k = chave(it);
    if (melhor === null || k.lt(melhorChave)) {
      melhor = it;
      melhorChave = k;
    }
  }
  return melhor;
}
