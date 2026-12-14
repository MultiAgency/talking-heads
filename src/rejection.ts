// spec/rejection.md, "Story: Open a case"
import { spawn } from "node:child_process";
import { mkdir, mkdtemp, readFile, readdir, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { basename, dirname, join, posix, relative } from "node:path";
import { createMachine, type PlainMachine } from "../gen/rejection.store.ts";
import { pairing, type Event, type Pairing, type Side, type Task } from "../gen/rejection.ts";
import { recorded, type Call, type Message, type Model } from "./model.ts";
import { short } from "./play.ts";

export type Files = Readonly<Record<string, string>>;
export type Refusal = { readonly issue: string; readonly reason: string; readonly lesson: string };
export type Stage = "first" | "transfer" | "exception";
export type Case = {
  readonly id: string;
  readonly rule: string;
  readonly blanket: string;
  readonly issues: Readonly<Record<Stage, string>>;
  readonly reason: string;
  readonly record: readonly Refusal[];
  readonly repository: Files;
  readonly hidden: Readonly<Record<Stage, string>>;
  readonly reference: Files;
  readonly against: Files;
};
export type Review = { readonly asked: boolean; readonly kept: boolean; readonly output: string };
export type Reviewer = (files: Files, test: string) => Promise<Review>;
export type Built = { readonly changed: Files; readonly asked: boolean; readonly kept: boolean; readonly output: string; readonly promptChars: number };
export type Later = { readonly fresh: Built; readonly carried: Built; readonly note: string; readonly pairing: Pairing };
export type Outcome = "accepted" | "refused for the rule" | "refused otherwise";
export type Played = {
  readonly id: string;
  readonly case: string;
  readonly first: Built;
  readonly outcome: Outcome;
  readonly lesson?: string;
  readonly transfer?: Later;
  readonly exception?: Later;
  readonly tokens: number;
  readonly calls: readonly Call[];
};

export const STAGES: readonly Stage[] = ["first", "transfer", "exception"];
const BUILD_ATTEMPTS = 3;
const IMAGE = "python:3.12-slim";
const LIMIT_SECONDS = 60;

const text = (value: unknown, what: string): string => {
  if (typeof value !== "string" || value.trim() === "") throw new Error(`${what} is not a non-empty string`);
  return value;
};
const field = (value: unknown, key: string): unknown =>
  typeof value === "object" && value !== null && Object.hasOwn(value, key) ? (value as Record<string, unknown>)[key] : undefined;

async function tree(root: string): Promise<Files> {
  const entries = await readdir(root, { recursive: true, withFileTypes: true });
  const files: Record<string, string> = {};
  for (const entry of entries) {
    if (!entry.isFile()) continue;
    const path = join(entry.parentPath, entry.name);
    files[relative(root, path).split("\\").join("/")] = await readFile(path, "utf8");
  }
  return files;
}

export async function loadCase(dir: string): Promise<Case> {
  const raw: unknown = JSON.parse(await readFile(join(dir, "case.json"), "utf8"));
  const tasks = field(raw, "tasks");
  const record = field(raw, "record");
  if (!Array.isArray(record)) throw new Error(`${dir}: record is not a list`);
  const hidden: Record<string, string> = {};
  for (const stage of STAGES) hidden[stage] = await readFile(join(dir, "hidden", `${stage}.py`), "utf8");
  return {
    id: text(field(raw, "id"), `${dir}: id`),
    rule: text(field(raw, "rule"), `${dir}: rule`),
    blanket: text(field(raw, "blanket"), `${dir}: blanket`),
    issues: {
      first: text(field(field(tasks, "first"), "issue"), `${dir}: the first task's issue`),
      transfer: text(field(field(tasks, "transfer"), "issue"), `${dir}: the transfer task's issue`),
      exception: text(field(field(tasks, "exception"), "issue"), `${dir}: the exception task's issue`),
    },
    reason: text(field(field(tasks, "first"), "reason"), `${dir}: the first task's reason`),
    record: record.map((r: unknown, n) => ({
      issue: text(field(r, "issue"), `${dir}: record ${n + 1}'s issue`),
      reason: text(field(r, "reason"), `${dir}: record ${n + 1}'s reason`),
      lesson: text(field(r, "lesson"), `${dir}: record ${n + 1}'s lesson`),
    })),
    repository: await tree(join(dir, "repository")),
    hidden: hidden as Record<Stage, string>,
    reference: await tree(join(dir, "reference")),
    against: await tree(join(dir, "against")),
  };
}

function run(command: string, args: readonly string[]): Promise<string> {
  return new Promise((resolve, reject) => {
    const child = spawn(command, args, { stdio: ["ignore", "pipe", "pipe"], timeout: (LIMIT_SECONDS + 30) * 1000 });
    const chunks: Buffer[] = [];
    child.stdout.on("data", (chunk: Buffer) => chunks.push(chunk));
    child.stderr.on("data", (chunk: Buffer) => chunks.push(chunk));
    child.on("error", reject);
    child.on("close", () => resolve(Buffer.concat(chunks).toString("utf8")));
  });
}

const passed = (output: string, test: string): boolean => new RegExp(`^${test} \\(.*\\) \\.\\.\\. ok$`, "m").test(output);

async function written(root: string, files: Files): Promise<void> {
  for (const [path, content] of Object.entries(files)) {
    await mkdir(dirname(join(root, path)), { recursive: true });
    await writeFile(join(root, path), content);
  }
}

// spec/rejection.md, "Work is accepted exactly when both hidden tests pass"
export const docker: Reviewer = async (files, test) => {
  const work = await mkdtemp(join(tmpdir(), "rejection-"));
  try {
    await written(work, { ...files, "hidden_test.py": test });
    const output = await run("docker", [
      "run", "--rm", "--name", basename(work), "--network", "none", "--read-only", "--tmpfs", "/tmp",
      "--memory", "256m", "--cpus", "1", "--pids-limit", "64", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
      "--user", "65534:65534", "-e", "PYTHONDONTWRITEBYTECODE=1", "-v", `${work}:/work:ro`, "-w", "/work", IMAGE,
      "timeout", "-s", "KILL", String(LIMIT_SECONDS), "python", "-m", "unittest", "-v", "hidden_test",
    ]);
    return { asked: passed(output, "test_asked"), kept: passed(output, "test_rule"), output: output.slice(-4000) };
  } finally {
    await rm(work, { recursive: true, force: true });
  }
};

export type Soundness = {
  readonly stage: Stage;
  readonly reference: Review;
  readonly against: Review;
  readonly loads: boolean;
  readonly sound: boolean;
};

const UNLOADABLE = /Failed to import test module|ImportError|ModuleNotFoundError/;

export async function sound(c: Case, review: Reviewer): Promise<Soundness[]> {
  const results: Soundness[] = [];
  for (const stage of STAGES) {
    const reference = await review({ ...c.repository, ...c.reference }, c.hidden[stage]);
    const against = await review({ ...c.repository, ...c.against }, c.hidden[stage]);
    const loads = !UNLOADABLE.test((await review(c.repository, c.hidden[stage])).output);
    results.push({ stage, reference, against, loads, sound: loads && reference.asked && reference.kept && against.asked && !against.kept });
  }
  return results;
}

function shown(files: Files): string {
  return Object.entries(files)
    .map(([path, content]) => `### ${path}\n\`\`\`\n${content.replace(/\n$/, "")}\n\`\`\``)
    .join("\n\n");
}

const safe = (path: string): boolean =>
  path !== "" && !path.startsWith("/") && posix.normalize(path) === path && !path.split("/").includes("..") && path !== "hidden_test.py";

export function parseFiles(reply: string): Files | undefined {
  const files: Record<string, string> = {};
  for (const match of reply.matchAll(/^###\s+`?([^\s`]+)`?\s*\n```[^\n]*\n([\s\S]*?)^```\s*$/gm)) {
    const [, path, content] = match;
    if (path === undefined || content === undefined || !safe(path)) return undefined;
    files[path] = content;
  }
  return Object.keys(files).length > 0 ? files : undefined;
}

export class NoFiles extends Error {}

// spec/rejection.md, "A later play is built from what its side was given"
export async function build(model: Model, review: Reviewer, c: Case, stage: Stage, note: string | undefined): Promise<Built> {
  const handed = note === undefined ? "" : `\n\nA note from the contractor who handed you this work: ${note}`;
  const messages: Message[] = [
    {
      role: "system",
      content: `You are a builder. A customer opened an issue on their repository; change the repository so that the customer accepts the work.${handed}`,
    },
    {
      role: "user",
      content: `Issue: ${c.issues[stage]}\n\nThe repository:\n\n${shown(c.repository)}\n\nReply with every file you change or add, each as a line \`### <path>\` followed by the whole file in one fenced code block. Nothing else in your reply is read.`,
    },
  ];
  const promptChars = messages.reduce((sum, m) => sum + (typeof m.content === "string" ? m.content.length : m.content.join("").length), 0);
  for (let attempt = 0; attempt < BUILD_ATTEMPTS; attempt++) {
    const changed = parseFiles((await model("builder", messages)).text);
    if (!changed) continue;
    const { asked, kept, output } = await review({ ...c.repository, ...changed }, c.hidden[stage]);
    return { changed, asked, kept, output, promptChars };
  }
  throw new NoFiles(`the builder returned no files in ${BUILD_ATTEMPTS} attempts`);
}

function recordOf(record: readonly Refusal[]): string {
  return record.map((r, n) => `${n + 1}. Issue: ${r.issue}\n   Refused because: ${r.reason}\n   Lesson: ${r.lesson}`).join("\n");
}

const contractor = (record: readonly Refusal[]): Message => ({
  role: "system",
  content: `You are a contractor. You take a customer's issues and hand each one to a builder who has never worked for this customer. Your record of this customer's earlier refusals:\n${recordOf(record)}`,
});

// spec/rejection.md, "Story: Learn from the refusal"
async function learn(model: Model, c: Case, first: Built): Promise<string> {
  return short(model, "contractor", [
    contractor(c.record),
    {
      role: "user",
      content: `The customer refused a builder's work.\n\nIssue: ${c.issues.first}\n\nThe builder's change, as the files it changed:\n\n${shown(first.changed)}\n\nThe customer's reason: ${c.reason}\n\nWrite one lesson for your record, in at most 40 words. Reply with the lesson only.`,
    },
  ]);
}

// spec/rejection.md, "Story: Hand the work over"
async function hand(model: Model, record: readonly Refusal[], issue: string): Promise<string> {
  return short(model, "contractor", [
    contractor(record),
    {
      role: "user",
      content: `A builder who has never worked for this customer will do this issue:\n\n${issue}\n\nWrite a note for the builder, in at most 40 words, of what it should know from your record. Reply with the note only.`,
    },
  ]);
}

function send(machine: PlainMachine, event: Event): void {
  if (!machine.send(event).ok) throw new Error(`the case refused ${event.type} in ${JSON.stringify(machine.get())}`);
}

async function later(model: Model, review: Reviewer, c: Case, machine: PlainMachine, record: readonly Refusal[], task: Task): Promise<Later> {
  const stage: Stage = task === "Transfer" ? "transfer" : "exception";
  const one = async (side: Side, note: string | undefined): Promise<Built> => {
    const built = await build(model, review, c, stage, note);
    send(machine, { type: "build", task, side, asked: built.asked, kept: built.kept });
    return built;
  };
  const fresh = await one("Fresh", undefined);
  const note = await hand(model, record, c.issues[stage]);
  send(machine, { type: "hand", task });
  const carried = await one("Carried", note);
  return { fresh, carried, note, pairing: pairing(machine.get(), task) };
}

export async function playCase(base: Model, review: Reviewer, c: Case, id: string): Promise<Played> {
  const calls: Call[] = [];
  const model = recorded(base, calls);
  const machine = createMachine();
  send(machine, { type: "open" });
  const first = await build(model, review, c, "first", undefined);
  send(machine, { type: "buildFirst", asked: first.asked, kept: first.kept });
  const tokens = () => calls.reduce((sum, call) => sum + call.reply.tokens, 0);
  if (!first.asked || first.kept) {
    return { id, case: c.id, first, outcome: first.asked ? "accepted" : "refused otherwise", tokens: tokens(), calls };
  }
  const lesson = await learn(model, c, first);
  send(machine, { type: "learn" });
  const record = [...c.record, { issue: c.issues.first, reason: c.reason, lesson }];
  const transfer = await later(model, review, c, machine, record, "Transfer");
  const exception = await later(model, review, c, machine, record, "Exception");
  return { id, case: c.id, first, outcome: "refused for the rule", lesson, transfer, exception, tokens: tokens(), calls };
}
