// spec/index.md, "Story: Set up a trial"
import { describe, expect, test } from "vitest";
import { joined, type Model } from "../src/model.ts";
import {
  BACKGROUND,
  bears,
  brokenBy,
  candidates,
  customerView,
  held,
  misread,
  parseWants,
  projectFacts,
  READS,
  readBackground,
  readFacts,
  sides,
  type Want,
} from "../src/wants.ts";

const want: Want = {
  id: "w1-1",
  domain: "a school's timetable system",
  want: "Create a parent-facing timetable view.",
  conditions: [
    {
      granted: true,
      options: [
        { text: "Weeks are A and B.", fact: "Your school runs Week A and Week B.", result: "Weeks are labelled A and B." },
        { text: "Weeks are 1 and 2.", fact: "Your school runs Week 1 and Week 2.", result: "Weeks are labelled 1 and 2." },
      ],
    },
    {
      granted: true,
      options: [
        { text: "Teachers by initials.", fact: "Parents know teachers by initials.", result: "Teachers show as initials." },
        { text: "Teachers by surname.", fact: "Parents know teachers by surname.", result: "Teachers show as surnames." },
      ],
    },
    {
      granted: false,
      options: [
        { text: "It fits phones.", result: "The layout fits phones." },
        { text: "It fits tablets.", result: "The layout fits tablets." },
      ],
    },
  ],
  background: Array.from({ length: BACKGROUND }, (_, n) => `Your school has ${n + 2} houses.`),
};

describe("a want's candidates", () => {
  test("are every combination of its options, the customer's own first, with no option in the majority", () => {
    const all = candidates(want);
    expect(all).toHaveLength(8);
    expect(new Set(all).size).toBe(8);
    expect(all[0]).toBe(held(want).map((o) => o.result).join(" "));
    expect(brokenBy(want, 0)).toEqual([]);
    for (const c of want.conditions) {
      for (const o of c.options) expect(all.filter((x) => x.includes(o.result))).toHaveLength(4);
    }
    expect(brokenBy(want, 5)).toEqual([want.conditions[0], want.conditions[2]]);
  });

  test("hold whichever option a coin seeded by the want's id gives the customer, and show it that one alone", () => {
    const seen = new Set(Array.from({ length: 40 }, (_, n) => sides({ ...want, id: `w${n}` }).join("")));
    expect(seen.size).toBeGreaterThan(4);
    const view = customerView(want);
    want.conditions.forEach((c, n) => {
      const mine = c.options[sides(want)[n] ?? 0];
      const other = c.options[1 - (sides(want)[n] ?? 0)];
      expect(view).toContain(mine.fact ?? mine.text);
      expect(view).not.toContain(other.fact ?? other.text);
    });
  });

  test("give the customer its own facts among the background ones, in an order seeded by the want's id", () => {
    const facts = projectFacts(want);
    expect(facts).toHaveLength(2 + BACKGROUND);
    for (const f of [...want.background, ...held(want).flatMap((o) => (o.fact ? [o.fact] : []))]) {
      expect(facts).toContain(f);
      expect(customerView(want)).toContain(`- ${f}`);
    }
    const orders = new Set(Array.from({ length: 20 }, (_, n) => projectFacts({ ...want, id: `w${n}` }).join("|")));
    expect(orders.size).toBeGreaterThan(1);
    expect(() => parseWants([{ ...want, background: want.background.slice(1) }])).toThrow();
  });

  test("are refused when two options describe the same result", () => {
    const [first, ...rest] = want.conditions;
    if (!first) throw new Error("the want has no conditions");
    const same = { ...want, conditions: [{ ...first, options: [first.options[0], { ...first.options[1], result: first.options[0].result }] }, ...rest] };
    expect(() => parseWants([want])).not.toThrow();
    expect(() => parseWants([same])).toThrow();
  });
});

describe("a want's facts", () => {
  test("are each read alone, both options of every condition taken for granted, against the two results", async () => {
    const asked: string[] = [];
    const model: Model = (_role, messages) => {
      const prompt = messages.map((m) => joined(m.content)).join("\n");
      asked.push(prompt);
      return Promise.resolve({ text: '{"pick": 1}', tokens: 1, cached: 0, model: "fake" });
    };
    const readings = await readFacts(model, want);
    expect(asked).toHaveLength(4 * READS);
    expect(asked.some((a) => a.includes("phones"))).toBe(false);
    expect(readings.map((r) => [r.condition, r.option])).toEqual([
      [0, 0],
      [0, 1],
      [1, 0],
      [1, 1],
    ]);
    expect(readings.map(misread)).toEqual([false, true, false, true]);
    expect(misread({ id: "w", condition: 0, option: 1, picks: [1, 0, 1] })).toBe(false);
    expect(misread({ id: "w", condition: 0, option: 1, picks: [1, 0, 0] })).toBe(true);
  });
});

describe("a want's background facts", () => {
  test("are each read alone against all three choices, and pass only when most reads find they decide none", async () => {
    const asked: string[] = [];
    const model: Model = (_role, messages) => {
      asked.push(messages.map((m) => joined(m.content)).join("\n"));
      return Promise.resolve({ text: asked.length % 3 === 0 ? '{"decides": 2}' : '{"decides": 0}', tokens: 1, cached: 0, model: "fake" });
    };
    const asides = await readBackground(model, want);
    expect(asides).toHaveLength(BACKGROUND);
    expect(asked).toHaveLength(BACKGROUND * READS);
    for (const a of asked) for (const c of want.conditions) for (const o of c.options) expect(a).toContain(o.result);
    expect(asides.every((a) => !bears(a))).toBe(true);
    expect(bears({ id: "w", fact: 0, decides: [1, 1, -1] })).toBe(true);
    expect(bears({ id: "w", fact: 0, decides: [-1, null, null] })).toBe(true);
    expect(bears({ id: "w", fact: 0, decides: [-1, -1, null] })).toBe(false);
    const unread = await readBackground(() => Promise.resolve({ text: "no idea", tokens: 1, cached: 0, model: "fake" }), want);
    expect(unread.every((a) => a.decides.every((d) => d === null) && bears(a))).toBe(true);
  });
});
