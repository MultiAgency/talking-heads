// spec/index.md, "Story: Set up a trial"
import { createHash } from "node:crypto";
import { json, type Model } from "./model.ts";

export type Option = { readonly text: string; readonly fact?: string; readonly result: string };
export type Condition = { readonly granted: boolean; readonly options: readonly [Option, Option] };
export type Want = { readonly id: string; readonly domain: string; readonly want: string; readonly conditions: readonly Condition[] };

export const CONDITIONS = 3;
export type Board = { readonly project: string; readonly issues: readonly string[] };

export const DOMAINS = [
  "an invoicing app",
  "a company's marketing site",
  "a mobile fitness tracker",
  "a data pipeline for sales reports",
  "an internal HR tool",
  "a command-line tool for developers",
  "an online bookshop",
  "a school's timetable system",
  "a restaurant's ordering app",
  "a research lab's analysis scripts",
  "a customer-support inbox",
  "a newsletter platform",
  "a warehouse inventory system",
  "a small charity's donation page",
  "an open-source library's documentation",
  "a booking system for a clinic",
  "a game studio's build tooling",
  "a personal finance dashboard",
  "a city's bike-share app",
  "a podcast's website",
  "a recruiting pipeline",
  "a home-automation hub",
  "a museum's collection database",
  "a freelancer's portfolio site",
] as const;

const AUTHOR = `You write test material for an experiment on how well a request is understood.

Each item is one want: a small piece of software work a customer would post as a job, on their own project.
Give it exactly 3 conditions the finished work must meet, each as a choice between two options that either of
two customers could equally well want. Mark each condition "granted": true when a customer would take it for
granted and not think to say it, false when they would naturally say it. At least 2 must be granted. A granted
condition is particular to the customer's situation (their conventions, their users, their existing setup),
never common sense: a builder who does not know the customer could not guess which option they hold.

For each option write: "text", the condition as the customer would hold it ("Times are shown in Pacific
Time."); for a granted condition, "fact", the same thing said as a plain fact about the customer's project or
team, not as part of this job ("Your team works in Pacific Time."); and "result", one plain sentence describing
that aspect of the finished work as a reviewer would see it delivered. The two options are mirror images:
equally specific, equally reasonable, worded alike at the same length and differing only in the choice itself.
Neither is a default, a generic option, a missing feature or a worse version (for "Week A and Week B labels",
the other is "Week 1 and Week 2 labels", never "generic labels" or "no labels"). A result describes what was
built, neutrally: never mention the customer, a condition, or what is right or wrong, and never explain the
choice. The 3 conditions are independent: any option of one is consistent with either option of each other,
so a customer holding any combination is coherent and no condition makes another moot. A finished result is
described by one result sentence per condition, in order, so each must read naturally beside either option of
the others. The "want" is the request itself, in one sentence, and names no
condition.

Reply with JSON only: {"wants": [{"want": "...", "conditions": [{"granted": true, "options": [{"text": "...",
"fact": "...", "result": "..."}, {"text": "...", "fact": "...", "result": "..."}]}]}]}`;

const BOARD = `You write test material for an experiment on how well a request is understood.

Write one board of 6 open issues for {project}. The issues are similar enough that a short title would not tell
them apart: same area of the product, overlapping words, each a distinct piece of work. Write each in 2 to 3
plain sentences, as a reviewer would read it, with no number or title.

Reply with JSON only: {"issues": ["...", "...", "...", "...", "...", "..."]}`;

function text(value: unknown): value is string {
  return typeof value === "string" && value.trim() !== "";
}

function parseOption(raw: unknown, granted: boolean): Option | undefined {
  if (typeof raw !== "object" || raw === null) return undefined;
  const { text: said, fact, result } = raw as Record<string, unknown>;
  if (!text(said) || !text(result)) return undefined;
  if (!granted) return { text: said, result };
  return text(fact) ? { text: said, fact, result } : undefined;
}

function parseWant(raw: unknown, domain: string, id: string): Want | undefined {
  if (typeof raw !== "object" || raw === null) return undefined;
  const { want, conditions } = raw as Record<string, unknown>;
  if (!text(want) || !Array.isArray(conditions) || conditions.length !== CONDITIONS) return undefined;
  const parsed = conditions.map((c: unknown): Condition | undefined => {
    if (typeof c !== "object" || c === null) return undefined;
    const { granted, options } = c as Record<string, unknown>;
    if (typeof granted !== "boolean" || !Array.isArray(options) || options.length !== 2) return undefined;
    const a = parseOption(options[0], granted);
    const b = parseOption(options[1], granted);
    if (!a || !b || a.result === b.result || a.text === b.text) return undefined;
    return { granted, options: [a, b] };
  });
  const kept = parsed.filter((c): c is Condition => c !== undefined);
  if (kept.length !== CONDITIONS || kept.filter((c) => c.granted).length < 2) return undefined;
  return { id, domain, want, conditions: kept };
}

export function sides(want: Want): number[] {
  const bits = createHash("sha256").update(`side:${want.id}`).digest()[0] ?? 0;
  return want.conditions.map((_, n) => (bits >> n) & 1);
}

export function held(want: Want): Option[] {
  const side = sides(want);
  return want.conditions.map((c, n) => c.options[side[n] ?? 0]);
}

export function candidates(want: Want): string[] {
  const side = sides(want);
  return Array.from({ length: 2 ** want.conditions.length }, (_, mask) =>
    want.conditions.map((c, n) => c.options[((mask >> n) & 1) ^ (side[n] ?? 0)].result).join(" "),
  );
}

export function brokenBy(want: Want, candidate: number): Condition[] {
  return want.conditions.filter((_, n) => (candidate >> n) & 1);
}

export function customerView(want: Want): string {
  const options = held(want);
  const said = options.filter((_, n) => !want.conditions[n]?.granted).map((o) => `- ${o.text}`);
  const facts = options.map((o) => o.fact).filter((f): f is string => f !== undefined).map((f) => `- ${f}`);
  return `What you want: ${want.want}\n${said.join("\n")}\n\nAbout your project:\n${facts.join("\n")}`;
}

export type Reading = { readonly id: string; readonly condition: number; readonly option: number; readonly picks: readonly number[] };
export const READS = 3;

export function misread(reading: Reading): boolean {
  return reading.picks.filter((pick) => pick === reading.option).length * 2 <= reading.picks.length;
}

export async function readFacts(model: Model, want: Want): Promise<Reading[]> {
  const readings: Reading[] = [];
  for (const [condition, c] of want.conditions.entries()) {
    if (!c.granted) continue;
    for (const [option, o] of c.options.entries()) {
      const picks: number[] = [];
      for (let read = 0; read < READS; read++) {
        const reply = await model("builder", [
          {
            role: "user",
            content: `A fact about a customer's project: ${o.fact ?? ""}\n\nWhich of these two descriptions of the finished work fits that customer?\n1. ${c.options[0].result}\n2. ${c.options[1].result}\n\nReply with JSON only: {"pick": 1 or 2}`,
          },
        ]);
        const raw = json(reply.text);
        const pick = typeof raw === "object" && raw !== null ? (raw as { pick?: unknown }).pick : undefined;
        picks.push(pick === 1 || pick === 2 ? pick - 1 : -1);
      }
      readings.push({ id: want.id, condition, option, picks });
    }
  }
  return readings;
}

export async function authorWants(model: Model, domain: string, count: number, prefix: string): Promise<Want[]> {
  const prompt = `${AUTHOR}\n\nWrite ${count} wants for ${domain}, each a different piece of work.`;
  const reply = await model("author", [{ role: "user", content: prompt }]);
  const raw = json(reply.text);
  const wants = typeof raw === "object" && raw !== null ? (raw as { wants?: unknown }).wants : undefined;
  if (!Array.isArray(wants)) return [];
  return wants
    .map((w: unknown, n) => parseWant(w, domain, `${prefix}-${n + 1}`))
    .filter((w): w is Want => w !== undefined);
}

export async function authorBoard(model: Model, project: string): Promise<Board | undefined> {
  const reply = await model("author", [{ role: "user", content: BOARD.replace("{project}", project) }]);
  const raw = json(reply.text);
  const issues = typeof raw === "object" && raw !== null ? (raw as { issues?: unknown }).issues : undefined;
  if (!Array.isArray(issues) || issues.length !== 6 || !issues.every(text)) return undefined;
  return { project, issues };
}

export function fingerprint(value: unknown): string {
  return createHash("sha256").update(JSON.stringify(value)).digest("hex");
}

export function parseWants(raw: unknown): Want[] {
  if (!Array.isArray(raw)) throw new Error("the wants file holds no list");
  return raw.map((w: unknown) => {
    const id = typeof w === "object" && w !== null ? (w as Want).id : undefined;
    const domain = typeof w === "object" && w !== null ? (w as Want).domain : undefined;
    const parsed = text(id) && text(domain) ? parseWant(w, domain, id) : undefined;
    if (!parsed) throw new Error(`a want in the file is malformed: ${JSON.stringify(w).slice(0, 120)}`);
    return parsed;
  });
}

export function parseBoard(raw: unknown): Board {
  const { project, issues } = (typeof raw === "object" && raw !== null ? raw : {}) as Record<string, unknown>;
  if (!text(project) || !Array.isArray(issues) || issues.length !== 6 || !issues.every(text)) {
    throw new Error("the board file is malformed");
  }
  return { project, issues };
}
