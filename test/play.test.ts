// spec/index.md, "Story: Write the card"
// spec/index.md, "Story: Interview the customer"
// spec/index.md, "Story: Build"
// spec/index.md, "Story: Review"
import { describe, expect, test } from "vitest";
import { MODELS, near, type Model } from "../src/model.ts";
import { play, type Played, type Setup } from "../src/play.ts";
import { aboveChance, mcnemar, newcombe, outcome } from "../src/report.ts";
import { docker, loadCase, parseFiles, playCase, sound, type Case, type Files } from "../src/rejection.ts";
import { choose, validate, type Source } from "../src/cases.ts";

type Seen = {
  readonly model: string;
  readonly messages: readonly { readonly role: string; readonly content: string | readonly Block[] }[];
  readonly reasoning_effort?: string;
};
type Block = { readonly text: string; readonly cache_control?: unknown };
type Seat = "customer" | "interviewer" | "builder";

const flat = (content: string | readonly Block[]) => (typeof content === "string" ? content : content.map((b) => b.text).join(""));
const text = (s: Seen) => s.messages.map((m) => flat(m.content)).join("\n");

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
    const last = flat(body.messages.at(-1)?.content ?? "");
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
      new Response(JSON.stringify({ choices: [{ message: { content } }], usage: { total_tokens: 10, prompt_tokens_details: { cached_tokens: 4 } } })),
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

  test("claims a difference only by the exact McNemar test, with Newcombe's interval", () => {
    expect(mcnemar(9, 1)).toBeCloseTo(0.0215, 3);
    expect(mcnemar(7, 2)).toBeCloseTo(0.1797, 3);
    expect(mcnemar(0, 0)).toBe(1);
    const [lower, upper] = newcombe(3, 4, 1, 2);
    expect(lower).toBeCloseTo(-0.117732, 5);
    expect(upper).toBeCloseTo(0.601139, 5);
    const agreeing = newcombe(20, 5, 1, 14);
    const independent = newcombe(13, 12, 8, 7);
    expect(agreeing[0]).toBeLessThan(0.1);
    expect(agreeing[1]).toBeGreaterThan(0.1);
    expect(agreeing[1] - agreeing[0]).toBeLessThan(independent[1] - independent[0]);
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

  test("sends Claude the same prompts, with its last three system parts marked for caching", async () => {
    const board = ["issue TARGET a", "issue b", "issue c"];
    const setup = (id: string): Setup => ({
      id,
      kind: "Reference",
      customer: board.map((t, n) => `${n + 1}. ${t}`).join("\n"),
      candidates: board,
      target: 1,
    });
    const rounds: Played[] = [];
    for (const id of ["r1-i1", "r2-i1"]) rounds.push(await play(near("test", fakeNear([])), setup(id), rounds));
    const sent = async (player: "deepseek" | "claude") => {
      const seen: Seen[] = [];
      const played = await play(near("test", fakeNear(seen), player), setup("r3-i1"), rounds);
      return { seen, played };
    };
    const deepseek = await sent("deepseek");
    const claude = await sent("claude");
    expect(claude.seen.map(text)).toEqual(deepseek.seen.map(text));
    for (const s of deepseek.seen) for (const m of s.messages) expect(typeof m.content).toBe("string");
    for (const s of claude.seen) {
      const system = s.messages[0]?.content;
      expect(Array.isArray(system)).toBe(true);
      const marks = (system as readonly Block[]).map((b) => b.cache_control !== undefined);
      expect(marks.slice(-3)).toEqual([true, true, true]);
      expect(marks.slice(0, -3).every((m) => !m)).toBe(true);
    }
    expect(claude.played.cached).toBe(4 * claude.played.calls.length);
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

describe("a rejection-game case", () => {
  const dir = new URL("../cases/dev/archived", import.meta.url).pathname;

  function fakeContractor(seen: Seen[], c: Case): typeof fetch {
    const reply = (files: Files) =>
      Object.entries(files)
        .map(([path, content]) => `### ${path}\n\`\`\`python\n${content}\`\`\``)
        .join("\n\n");
    return (_url, init) => {
      const body = JSON.parse(typeof init?.body === "string" ? init.body : "{}") as Seen;
      seen.push(body);
      const all = text(body);
      const content = !all.includes("You are a builder")
        ? all.includes("Write one lesson")
          ? "LESSON from the refusal"
          : "NOTE for the builder"
        : all.includes("A note from the contractor")
          ? reply(c.reference)
          : reply(c.against);
      return Promise.resolve(new Response(JSON.stringify({ choices: [{ message: { content } }], usage: { total_tokens: 10 } })));
    };
  }

  // spec/rejection.md, "The carried builder gets the contractor's note; the fresh builder never does"
  // spec/rejection.md, "A task's two plays are paired for the paired comparison"
  test("hands only the carried builder the note, hides the rule from everyone, and pairs the plays from the hidden tests", async () => {
    const c = await loadCase(dir);
    const seen: Seen[] = [];
    const played = await playCase(near("test", fakeContractor(seen, c)), docker, c, "archived-1");
    expect(played.outcome).toBe("refused for the rule");
    expect(played.lesson).toBe("LESSON from the refusal");
    expect(played.transfer?.pairing).toBe("CarriedOnly");
    expect(played.exception?.pairing).toBe("CarriedOnly");
    expect(played.transfer?.note).toBe("NOTE for the builder");
    const builders = seen.map(text).filter((all) => all.includes("You are a builder"));
    expect(builders.length).toBe(5);
    expect(builders.filter((all) => all.includes("NOTE for the builder")).length).toBe(2);
    const contractors = seen.map(text).filter((all) => all.includes("You are a contractor"));
    expect(contractors.length).toBe(3);
    for (const all of contractors) expect(all).not.toContain("### tests/test_store.py");
    expect(contractors.filter((all) => all.includes("LESSON from the refusal")).length).toBe(2);
    for (const all of seen.map(text)) {
      expect(all).not.toContain(c.rule);
      expect(all).not.toMatch(/test_rule|hidden_test|class Hidden/);
    }
  });

  // spec/rejection.md, "Work is accepted exactly when both hidden tests pass"
  test("accepts the customer's change and refuses the other only for the rule", async () => {
    const c = await loadCase(dir);
    for (const s of await sound(c, docker)) expect([s.stage, s.sound]).toEqual([s.stage, true]);
    const seen: Seen[] = [];
    const accepted = await playCase(near("test", fakeContractor(seen, { ...c, against: c.reference })), docker, c, "archived-2");
    expect([accepted.outcome, accepted.transfer, seen.length]).toEqual(["accepted", undefined, 1]);
  });

  test("stops a check when the model cannot be reached, instead of scoring the builder", async () => {
    const c = await loadCase(dir);
    const unreachable: Model = () => Promise.reject(new Error("the model gave no reply in 5 attempts: 402, 402, 402, 402, 402"));
    await expect(validate(unreachable, docker, c)).rejects.toThrow(/gave no reply/);
  });

  test("reads only safe paths from a builder's reply", () => {
    expect(parseFiles("### tracker/store.py\n```python\nx = 1\n```")).toEqual({ "tracker/store.py": "x = 1\n" });
    for (const path of ["../escape.py", "/etc/passwd", "hidden_test.py", "a/../../b.py"]) {
      expect(parseFiles(`### ${path}\n\`\`\`\nx\n\`\`\``)).toBeUndefined();
    }
    expect(parseFiles("no files here")).toBeUndefined();
  });
});

describe("the rejection game's case sources", () => {
  // spec/rejection.md, "Story: Open a case"
  test("draws usable sources spread over the kinds, at most one from each repository", () => {
    const source = (id: string, kind: Source["kind"], usable = true): Source => ({
      id, url: "", unstated: usable, portable: usable, local: usable, rule: "a rule", reason: "a reason", kind,
    });
    const sources = [
      source("alpha-1", "behaviour"), source("alpha-2", "convention"), source("beta-3", "behaviour"),
      source("gamma-4", "convention"), source("delta-5", "workflow"), source("eps-6", "workflow", false),
    ];
    const picked = choose(sources, 4);
    expect(picked.length).toBe(4);
    expect(new Set(picked.map((s) => s.id.replace(/-\d+$/, ""))).size).toBe(picked.length);
    expect(new Set(picked.map((s) => s.kind))).toEqual(new Set(["behaviour", "convention", "workflow"]));
    expect(picked.some((s) => s.id === "eps-6")).toBe(false);
  });
});
