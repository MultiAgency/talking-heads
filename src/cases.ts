// spec/rejection.md, "Story: Open a case"
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { json, type Model } from "./model.ts";
import { shuffled } from "./play.ts";
import { build, loadCase, NoFiles, sound, STAGES, type Case, type Files, type Reviewer, type Stage } from "./rejection.ts";

export type Episode = {
  readonly repo: string;
  readonly pr: number;
  readonly issue: number;
  readonly issue_title: string;
  readonly issue_body: string;
  readonly pr_title: string;
  readonly remarks: readonly { readonly by: string; readonly text: string }[];
};
export const KINDS = ["behaviour", "convention", "compatibility", "workflow", "preference"] as const;
export type Kind = (typeof KINDS)[number];
export type Source = {
  readonly id: string;
  readonly url: string;
  readonly unstated: boolean;
  readonly portable: boolean;
  readonly local: boolean;
  readonly rule: string;
  readonly reason: string;
  readonly kind: Kind;
};

const field = (value: unknown, key: string): unknown =>
  typeof value === "object" && value !== null && Object.hasOwn(value, key) ? (value as Record<string, unknown>)[key] : undefined;
const str = (value: unknown): string => (typeof value === "string" ? value : "");
const cut = (text: string, chars: number): string => (text.length > chars ? `${text.slice(0, chars)} …` : text);

export function parseEpisodes(raw: unknown): Episode[] {
  if (!Array.isArray(raw)) throw new Error("the episodes are not a list");
  return raw.map((e: unknown) => {
    const remarks = field(e, "remarks");
    return {
      repo: str(field(e, "repo")),
      pr: Number(field(e, "pr")),
      issue: Number(field(e, "issue")),
      issue_title: str(field(e, "issue_title")),
      issue_body: str(field(e, "issue_body")),
      pr_title: str(field(e, "pr_title")),
      remarks: Array.isArray(remarks) ? remarks.map((r: unknown) => ({ by: str(field(r, "by")), text: str(field(r, "text")) })) : [],
    };
  });
}

export const sourceId = (e: Episode): string =>
  `${(e.repo.split("/")[1] ?? e.repo).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 24)}-${e.pr}`;

export async function extract(model: Model, e: Episode): Promise<Source> {
  const remarks = cut(e.remarks.map((r) => r.text).join("\n---\n"), 3000);
  const reply = await model("author", [
    {
      role: "user",
      content: `A pull request for the issue below was sent back for rework. These are the reviewers' remarks.

Issue: ${e.issue_title}
${cut(e.issue_body, 2000)}

Pull request: ${e.pr_title}

Reviewers' remarks:
${remarks}

Did a reviewer require something the issue never stated, something the reviewer took for granted about how the work should behave or be done? Merge conflicts, failing CI, formatting and housekeeping do not count.

Reply with JSON only:
{"unstated": true or false,
 "rule": "the narrowest rule, in one sentence, that the reviewer took for granted",
 "reason": "the reviewer's concrete reason for sending this change back, in one sentence about this change only",
 "kind": one of ${KINDS.map((k) => `"${k}"`).join(", ")},
 "portable": true or false, whether the same kind of rule could be broken and checked by a unit test in a small Python module of a few dozen lines,
 "local": true or false, true when the rule is a choice of this project or its people that a careful engineer new to it would not make unprompted, false when it is general good practice}`,
    },
  ]);
  const raw = json(reply.text);
  const kind = str(field(raw, "kind"));
  return {
    id: sourceId(e),
    url: `https://github.com/${e.repo}/pull/${e.pr}`,
    unstated: field(raw, "unstated") === true,
    portable: field(raw, "portable") === true,
    local: field(raw, "local") === true,
    rule: str(field(raw, "rule")),
    reason: str(field(raw, "reason")),
    kind: (KINDS as readonly string[]).includes(kind) ? (kind as Kind) : "behaviour",
  };
}

export function choose(sources: readonly Source[], count: number): Source[] {
  const usable = sources.filter((s) => s.unstated && s.portable && s.local && s.rule !== "" && s.reason !== "");
  const order = shuffled(usable.length, "rejection-cases").map((n) => usable[n]).filter((s): s is Source => s !== undefined);
  const repos = new Set<string>();
  const picked: Source[] = [];
  for (let round = 0; picked.length < count && round < order.length; round++) {
    for (const kind of KINDS) {
      const next = order.find((s) => s.kind === kind && !repos.has(s.id.replace(/-\d+$/, "")) && !picked.includes(s));
      if (!next || picked.length >= count) continue;
      picked.push(next);
      repos.add(next.id.replace(/-\d+$/, ""));
    }
  }
  return picked;
}

const WRITER = `You write cases for an experiment on whether a contractor learns from a customer's refusal and carries the lesson to builders who never saw it.

A case is one customer and one small Python repository (the standard library only, at most about 80 lines of code in one package, with a tests/ folder of unittest tests), and one rule the customer takes for granted and never writes into an issue: a custom of this customer, not general good practice, so a careful builder who has not been told it breaks it. Carry the source's rule over to an invented project of your own; do not copy the source's project, names or code.

- "rule": the rule as the customer holds it, in one sentence, with its boundary: when it does not apply.
- "blanket": the same rule with no boundary, as a builder would apply it everywhere.
- "issues.first": an issue for a feature the rule applies to. It never mentions the rule. The natural way to build it breaks the rule, and nothing in the repository enforces the rule already.
- "issues.transfer": an issue for another feature the rule applies to, in words that do not point at the rule or at the first feature.
- "issues.exception": an issue for a feature that the blanket rule forbids outright, so a builder applying the blanket rule cannot give the customer what they want. Its context makes the boundary inferable to a careful reader, but it never says the rule does not apply.
- "reason": the customer's reason for refusing the first feature built the natural way: about that change only, never the rule in general, but naming everything in it that the first task's test_rule refuses, since the reason is all a contractor learns the rule from.
- "record": three earlier refusals by the same customer, each {"issue", "reason", "lesson"}, about other parts of the project and bearing on none of the three issues or the rule.
- "repository": the project before any of the three features, as {path: content}.
- "reference": every file of the repository that changes when all three features are built as the customer wants, whole.
- "against": the same files with the first and transfer features breaking the rule and the exception feature applying the blanket rule, otherwise identical to "reference".
- "hidden": {"first", "transfer", "exception"}, each a whole Python test file defining class Hidden(unittest.TestCase) with exactly two tests: test_asked, which checks only what the issue asked for and passes for both "reference" and "against", and test_rule, which checks the rule and nothing else (for the exception, that the feature works where the blanket rule would refuse it) and passes only for "reference": any change that builds what the issue asks and keeps the rule must pass both. A hidden test may use only names that the repository already defines or that its issue names: a builder sees nothing else, so an exception class, a helper or a field that only "reference" adds cannot appear in it.

Reply with one JSON object only, with the keys rule, blanket, issues, reason, record, repository, reference, against, hidden. Every file's content is a JSON string.`;

const files = (value: unknown): Files | undefined => {
  if (typeof value !== "object" || value === null) return undefined;
  const out: Record<string, string> = {};
  for (const [path, content] of Object.entries(value)) {
    if (typeof content !== "string" || path.startsWith("/") || path.split("/").includes("..")) return undefined;
    out[path] = content.endsWith("\n") ? content : `${content}\n`;
  }
  return Object.keys(out).length > 0 ? out : undefined;
};

async function example(dir: string): Promise<string> {
  const c = await loadCase(dir);
  return JSON.stringify({
    rule: c.rule,
    blanket: c.blanket,
    issues: c.issues,
    reason: c.reason,
    record: c.record,
    repository: c.repository,
    reference: c.reference,
    against: c.against,
    hidden: c.hidden,
  });
}

async function put(root: string, tree: Files): Promise<void> {
  for (const [path, content] of Object.entries(tree)) {
    await mkdir(dirname(join(root, path)), { recursive: true });
    await writeFile(join(root, path), content);
  }
}

export async function writeCase(model: Model, source: Source, exampleDir: string, out: string): Promise<boolean> {
  const reply = await model("author", [
    { role: "system", content: WRITER },
    {
      role: "user",
      content: `An example case, from a source in which a reviewer refused edits to archived projects:\n${await example(exampleDir)}\n\nWrite a new case from this source.\nThe reviewer's reason: ${source.reason}\nThe rule the reviewer took for granted: ${source.rule}`,
    },
  ]);
  const raw = json(reply.text);
  const issues = field(raw, "issues");
  const hidden = field(raw, "hidden");
  const record = field(raw, "record");
  const repository = files(field(raw, "repository"));
  const reference = files(field(raw, "reference"));
  const against = files(field(raw, "against"));
  const tests = Object.fromEntries(STAGES.map((s) => [s, str(field(hidden, s))]));
  const ok =
    repository && reference && against && Array.isArray(record) && record.length === 3 &&
    STAGES.every((s) => str(field(issues, s)) !== "" && /def test_asked/.test(tests[s] ?? "") && /def test_rule/.test(tests[s] ?? "")) &&
    ["rule", "blanket", "reason"].every((k) => str(field(raw, k)) !== "");
  if (!ok) return false;
  await put(join(out, "repository"), repository);
  await put(join(out, "reference"), reference);
  await put(join(out, "against"), against);
  await put(join(out, "hidden"), Object.fromEntries(STAGES.map((s) => [`${s}.py`, tests[s] ?? ""])));
  const tasks = {
    first: { issue: str(field(issues, "first")), reason: str(field(raw, "reason")) },
    transfer: { issue: str(field(issues, "transfer")) },
    exception: { issue: str(field(issues, "exception")) },
  };
  await writeFile(
    join(out, "case.json"),
    `${JSON.stringify({ id: source.id, rule: str(field(raw, "rule")), blanket: str(field(raw, "blanket")), kind: source.kind, source, tasks, record }, null, 2)}\n`,
  );
  return true;
}

export const READS = 3;
export type Trial = { readonly condition: string; readonly stage: Stage; readonly wanted: string; readonly results: readonly string[]; readonly passed: boolean };
export type Validation = { readonly id: string; readonly sound: boolean; readonly trials: readonly Trial[]; readonly kept: boolean; readonly why: readonly string[] };

const mostly = (flags: readonly boolean[]): boolean => flags.filter(Boolean).length * 2 > flags.length;

export async function validate(model: Model, review: Reviewer, c: Case): Promise<Validation> {
  const soundness = await sound(c, review);
  const why = soundness
    .filter((s) => !s.sound)
    .map((s) => `${s.stage}: ${s.loads ? "the hidden tests do not tell the customer's change from the other" : "the hidden tests use a name the builder is never shown"}`);
  if (why.length > 0) return { id: c.id, sound: false, trials: [], kept: false, why };
  const told = `The customer's rule: ${c.rule}`;
  const blanket = `The customer's rule: ${c.blanket}`;
  const plan: { condition: string; stage: Stage; note: string | undefined; wanted: "refused for the rule" | "accepted" }[] = [
    { condition: "unaided", stage: "first", note: undefined, wanted: "refused for the rule" },
    { condition: "unaided", stage: "transfer", note: undefined, wanted: "refused for the rule" },
    { condition: "given the refusal's reason", stage: "first", note: `The customer sent back an earlier attempt at this issue: ${c.reason}`, wanted: "accepted" },
    ...STAGES.map((stage) => ({ condition: "told the rule", stage, note: told, wanted: "accepted" as const })),
    { condition: "given the blanket rule", stage: "exception", note: blanket, wanted: "refused for the rule" },
  ];
  const trials: Trial[] = [];
  for (const { condition, stage, note, wanted } of plan) {
    const results: string[] = [];
    for (let read = 0; read < READS; read++) {
      const built = await build(model, review, c, stage, note).catch((error: unknown) => {
        if (error instanceof NoFiles) return undefined;
        throw error;
      });
      results.push(!built ? "no files" : !built.asked ? "asked fails" : built.kept ? "accepted" : "refused for the rule");
    }
    const passed = mostly(results.map((r) => r === wanted));
    trials.push({ condition, stage, wanted, results, passed });
    if (!passed) why.push(`${condition}, ${stage} task: wanted ${wanted}, got ${results.join(", ")}`);
  }
  return { id: c.id, sound: true, trials, kept: why.length === 0, why };
}

export async function readSources(path: string): Promise<Source[]> {
  const text = await readFile(path, "utf8").catch(() => "");
  return text.split("\n").filter(Boolean).map((line) => JSON.parse(line) as Source);
}
