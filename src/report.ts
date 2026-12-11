// spec/index.md, "Story: Review"
import { words, type Played } from "./play.ts";
import { brokenBy, candidates, type Want } from "./wants.ts";

export type Outcome = {
  readonly trials: number;
  readonly written: number;
  readonly interview: number;
  readonly interviewOnly: number;
  readonly writtenOnly: number;
  readonly difference: number;
  readonly interval: readonly [number, number];
  readonly p: number;
  readonly claim: boolean;
};

const Z = 1.959964;

function wilson(hits: number, n: number): [number, number] {
  const share = hits / n;
  const centre = share + (Z * Z) / (2 * n);
  const spread = Z * Math.sqrt((share * (1 - share)) / n + (Z * Z) / (4 * n * n));
  const scale = 1 + (Z * Z) / n;
  return [(centre - spread) / scale, (centre + spread) / scale];
}

export function mcnemar(b: number, c: number): number {
  const n = b + c;
  if (n === 0) return 1;
  let tail = 0;
  for (let k = 0; k <= Math.min(b, c); k++) {
    let term = n * Math.log(0.5);
    for (let m = 1; m <= k; m++) term += Math.log((n - k + m) / m);
    tail += Math.exp(term);
  }
  return Math.min(1, 2 * tail);
}

export function newcombe(both: number, b: number, c: number, neither: number): [number, number] {
  const n = both + b + c + neither;
  const interview = (both + b) / n;
  const written = (both + c) / n;
  const [l1, u1] = wilson(both + b, n);
  const [l2, u2] = wilson(both + c, n);
  const product = (both + b) * (c + neither) * (both + c) * (b + neither);
  const cross = both * neither - b * c;
  const phi = product === 0 ? 0 : (cross > 0 ? Math.max(cross - n / 2, 0) : cross) / Math.sqrt(product);
  const difference = interview - written;
  const lower = Math.sqrt(Math.max(0, (interview - l1) ** 2 - 2 * phi * (interview - l1) * (u2 - written) + (u2 - written) ** 2));
  const upper = Math.sqrt(Math.max(0, (u1 - interview) ** 2 - 2 * phi * (u1 - interview) * (written - l2) + (written - l2) ** 2));
  return [difference - lower, difference + upper];
}

export function outcome(played: readonly Played[]): Outcome {
  const n = played.length;
  const count = (test: (p: Played) => boolean) => played.filter(test).length;
  const both = count((p) => p.pairing === "Both");
  const b = count((p) => p.pairing === "InterviewOnly");
  const c = count((p) => p.pairing === "WrittenOnly");
  const neither = count((p) => p.pairing === "Neither");
  const p = mcnemar(b, c);
  return {
    trials: n,
    written: count((x) => x.written.accepted),
    interview: count((x) => x.interview.accepted),
    interviewOnly: b,
    writtenOnly: c,
    difference: n === 0 ? 0 : (b - c) / n,
    interval: n === 0 ? [0, 0] : newcombe(both, b, c, neither),
    p,
    claim: n > 0 && p < 0.05,
  };
}

export type Broken = { readonly stated: number; readonly granted: number };

export function broken(played: readonly Played[], wants: readonly Want[], play: "written" | "interview"): Broken {
  const byId = new Map(wants.map((w) => [w.id, w]));
  let stated = 0;
  let granted = 0;
  for (const p of played) {
    const want = byId.get(p.id);
    if (!want || p[play].accepted) continue;
    for (const c of brokenBy(want, candidates(want).indexOf(p.shown[p[play].pick - 1] ?? ""))) {
      if (c.granted) granted++;
      else stated++;
    }
  }
  return { stated, granted };
}

export function cardLengthsByRound(played: readonly Played[], perRound: number): number[] {
  const rounds: number[] = [];
  for (let start = 0; start < played.length; start += perRound) {
    const round = played.slice(start, start + perRound);
    rounds.push(round.reduce((sum, p) => sum + words(p.card), 0) / round.length);
  }
  return rounds;
}

export function aboveChance(hits: number, trials: number, chance: number): number {
  let tail = 0;
  for (let k = hits; k <= trials; k++) {
    let term = Math.log(chance) * k + Math.log(1 - chance) * (trials - k);
    for (let n = 1; n <= k; n++) term += Math.log((trials - k + n) / n);
    tail += Math.exp(term);
  }
  return tail;
}
