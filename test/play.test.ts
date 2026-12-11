// spec/index.md, "Story: Write the card"
// spec/index.md, "Story: Interview the customer"
// spec/index.md, "Story: Build"
// spec/index.md, "Story: Review"
import { describe, expect, test } from "vitest";
import { MODELS, near, type Message } from "../src/model.ts";
import { play, type Played, type Setup } from "../src/play.ts";
import { aboveChance, outcome } from "../src/report.ts";

type Seen = { readonly model: string; readonly messages: readonly Message[]; readonly reasoning_effort?: string };
type Seat = "customer" | "interviewer" | "builder";

const text = (s: Seen) => s.messages.map((m) => m.content).join("\n");

function seat(s: Seen): Seat {
  const all = text(s);
  if (all.includes("You are a builder")) return "builder";
  if (all.includes("Reply with your next question")) return "interviewer";
  return "customer";
}

function fakeNear(seen: Seen[]): typeof fetch {
  let asked = 0;
  return (_url, init) => {
    const body = JSON.parse(typeof init?.body === "string" ? init.body : "{}") as Seen;
    seen.push(body);
    const last = body.messages.at(-1)?.content ?? "";
    const reply = (): string => {
      if (seat(body) === "builder") {
        const lines = (last.split("The candidates:\n")[1] ?? "").split("\n").filter((l) => /^\d+\. /.test(l));
        const target = lines.findIndex((l) => l.includes("TARGET")) + 1;
        return `{"pick": ${last.includes("ANSWER") ? target : target === 1 ? 2 : 1}}`;
      }
      if (seat(body) === "interviewer") return asked++ % 3 === 2 ? "DONE" : `QUESTION-${asked}`;
      if (last.startsWith("Write the card")) return `CARD: ${"please build the thing ".repeat(12)}`;
      if (last.startsWith("That has")) return text(body).includes("Write the card") ? "CARD: shorter" : "ANSWER short";
      return `ANSWER ${"and more detail ".repeat(15)}`;
    };
    const content = reply();
    return Promise.resolve(
      new Response(JSON.stringify({ choices: [{ message: { content } }], usage: { total_tokens: 10 } })),
    );
  };
}

const done: Setup = {
  id: "w1-1",
  kind: "Done",
  customer: "What you want: result TARGET\n\nAbout your project:\n- secret detail",
  candidates: ["result TARGET, secret detail", "result MISS one", "result MISS two", "result MISS three"],
  target: 1,
};

const at = (seen: readonly Seen[], s: Seat) => seen.filter((x) => seat(x) === s).map(text);

describe("a done-game trial", () => {
  test("keeps each role to what it may see, and scores the pairing from the picks", async () => {
    const seen: Seen[] = [];
    const played = await play(near("test", fakeNear(seen)), done);
    expect(played.card).toBe("CARD: shorter");
    expect(played.exchanges.length).toBe(2);
    expect(played.exchanges.map((e) => e.answer)).toEqual(["ANSWER short", "ANSWER short"]);
    expect(played.pairing).toBe("InterviewOnly");
    const interviewer = at(seen, "interviewer");
    expect(interviewer.length).toBeGreaterThan(0);
    for (const all of interviewer) expect(all).not.toMatch(/TARGET|MISS|secret/);
    const builders = at(seen, "builder");
    expect(builders.length).toBe(2);
    expect(builders.filter((all) => all.includes("ANSWER")).length).toBe(1);
    for (const all of builders) expect(all).not.toMatch(/You are a customer|About your project/);
    for (const all of at(seen, "customer")) expect(all).not.toMatch(/MISS/);
  });

  test("reads a difference only when its interval excludes zero", () => {
    const of = (pairing: Played["pairing"]) =>
      ({ pairing, written: { accepted: false }, interview: { accepted: true } }) as Played;
    expect(outcome(Array.from({ length: 30 }, () => of("InterviewOnly"))).claim).toBe(true);
    expect(outcome([of("InterviewOnly"), of("WrittenOnly"), of("Both")]).claim).toBe(false);
  });

  test("passes the blind gate only when blind picks are not significantly above chance", () => {
    expect(aboveChance(20, 120, 1 / 8)).toBeGreaterThan(0.05);
    expect(aboveChance(38, 120, 1 / 8)).toBeLessThan(0.001);
    expect(aboveChance(0, 10, 1 / 8)).toBeCloseTo(1);
  });
});

describe("a reference-game round", () => {
  test("gives the written builder its own rounds and never the interview's answers", async () => {
    const seen: Seen[] = [];
    const board = ["issue TARGET a", "issue b", "issue c"];
    const setup = (target: number, id: string): Setup => ({
      id,
      kind: "Reference",
      customer: board.map((t, n) => `${n + 1}. ${t}`).join("\n"),
      candidates: board,
      target,
    });
    const model = near("test", fakeNear(seen));
    const first = await play(model, setup(1, "r1-i1"));
    seen.length = 0;
    await play(model, setup(1, "r2-i1"), [first]);
    const builders = at(seen, "builder");
    expect(builders.every((all) => all.includes("Your earlier rounds"))).toBe(true);
    const written = builders.find((all) => !all.includes("The customer answered"));
    expect(written).toBeDefined();
    expect(written).not.toMatch(/ANSWER|QUESTION/);
    const interviewer = at(seen, "interviewer");
    expect(interviewer.length).toBeGreaterThan(0);
    for (const all of interviewer) expect(all).not.toMatch(/picked|Accepted|Sent back|issue b/);
  });
});

describe("a trial played by another model", () => {
  test("puts that model in every seat, and Claude without reasoning_effort", async () => {
    const seen: Seen[] = [];
    const played = await play(near("test", fakeNear(seen), "claude"), done);
    expect(seen.length).toBeGreaterThan(0);
    for (const s of seen) expect([s.model, s.reasoning_effort]).toEqual([MODELS.claude, undefined]);
    expect(played.calls.every((c) => c.reply.model === MODELS.claude)).toBe(true);
    seen.length = 0;
    await play(near("test", fakeNear(seen), "glm"), done);
    for (const s of seen) expect([s.model, s.reasoning_effort]).toEqual([MODELS.glm, "low"]);
  });
});
