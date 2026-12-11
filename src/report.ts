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
  readonly claim: boolean;
};

export function outcome(played: readonly Played[]): Outcome {
  const n = played.length;
  const count = (test: (p: Played) => boolean) => played.filter(test).length;
  const b = count((p) => p.pairing === "InterviewOnly");
  const c = count((p) => p.pairing === "WrittenOnly");
  const difference = n === 0 ? 0 : (b - c) / n;
  const spread = n === 0 ? 0 : (1.96 * Math.sqrt(Math.max(0, b + c - (b - c) ** 2 / n))) / n;
  const interval: [number, number] = [difference - spread, difference + spread];
  return {
    trials: n,
    written: count((p) => p.written.accepted),
    interview: count((p) => p.interview.accepted),
    interviewOnly: b,
    writtenOnly: c,
    difference,
    interval,
    claim: n > 0 && (interval[0] > 0 || interval[1] < 0),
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
