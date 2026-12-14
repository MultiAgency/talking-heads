// spec/index.md, "Story: Write the card"
import { createHash } from "node:crypto";
import { createMachine, type PlainMachine } from "../gen/index.store.ts";
import { pairing, type Event, type Pairing } from "../gen/index.ts";
import { json, recorded, type Call, type Message, type Model, type Role } from "./model.ts";

export type Exchange = { readonly question: string; readonly answer: string };
export type Setup = {
  readonly id: string;
  readonly kind: "Done" | "Reference";
  readonly customer: string;
  readonly candidates: readonly string[];
  readonly target: number;
};
export type Pick = { readonly pick: number; readonly accepted: boolean };
export type Played = {
  readonly id: string;
  readonly kind: "Done" | "Reference";
  readonly shown: readonly string[];
  readonly target: number;
  readonly card: string;
  readonly exchanges: readonly Exchange[];
  readonly written: Pick;
  readonly interview: Pick;
  readonly pairing: Pairing;
  readonly tokens: number;
  readonly cached: number;
  readonly calls: readonly Call[];
};

const MAX_QUESTIONS = 4;
const PICK_ATTEMPTS = 3;
const WORDS = 40;
const WRITES = 3;

export function shuffled(count: number, seed: string): number[] {
  const order = Array.from({ length: count }, (_, n) => n);
  let state = createHash("sha256").update(seed).digest().readUInt32LE(0);
  for (let n = count - 1; n > 0; n--) {
    state = (Math.imul(state ^ (state >>> 15), 0x2c1b3c6d) + 0x6d2b79f5) >>> 0;
    const k = state % (n + 1);
    [order[n], order[k]] = [order[k] ?? 0, order[n] ?? 0];
  }
  return order;
}

function send(machine: PlainMachine, event: Event): void {
  if (!machine.send(event).ok) throw new Error(`the trial refused ${event.type} in ${JSON.stringify(machine.get())}`);
}

function listed(items: readonly string[]): string {
  return items.map((item, n) => `${n + 1}. ${item}`).join("\n");
}

function exchanged(exchanges: readonly Exchange[]): string {
  return exchanges.map((e) => `Q: ${e.question}\nA: ${e.answer}`).join("\n");
}

function outcome(p: Played, play: "written" | "interview"): string {
  const { pick, accepted } = p[play];
  return `The builder picked: ${p.shown[pick - 1] ?? ""}\n${accepted ? "Accepted." : "Sent back."}`;
}

function earlier(rounds: readonly Played[], who: "customer" | "interviewer" | "written" | "interview"): string[] {
  const lines = rounds.map((r, n) => {
    const qa = who !== "written" && r.exchanges.length > 0 ? `\n${exchanged(r.exchanges)}` : "";
    const told =
      who === "customer"
        ? `\nWith the card alone: ${outcome(r, "written")}\nWith the answers: ${outcome(r, "interview")}`
        : who === "interviewer"
          ? ""
          : `\n${outcome(r, who)}`;
    return `Round ${n + 1}. Card: ${r.card}${qa}${told}`;
  });
  return lines.map((line, n) => (n === 0 ? `\n\nYour earlier rounds on this board:\n${line}` : `\n\n${line}`));
}

function customerBrief(setup: Setup, rounds: readonly Played[]): string[] {
  if (setup.kind === "Done") {
    return [`You are a customer who wants some software work done on your own project.\n\n${setup.customer}`];
  }
  return [
    `You are a customer. Your project's board has these open issues:\n${setup.customer}\n\nA builder will see the same issues in another order, without numbers.`,
    ...earlier(rounds, "customer"),
    `\n\nThis round you want issue ${setup.target} done: ${setup.candidates[setup.target - 1] ?? ""}`,
  ];
}

export function words(text: string): number {
  return text.split(/\s+/).filter(Boolean).length;
}

export async function short(model: Model, role: Role, messages: readonly Message[]): Promise<string> {
  const thread = [...messages];
  for (let attempt = 0; attempt < WRITES; attempt++) {
    const reply = (await model(role, thread)).text;
    if (words(reply) <= WORDS) return reply;
    thread.push(
      { role: "assistant", content: reply },
      { role: "user", content: `That has ${words(reply)} words. Write it again in at most ${WORDS} words.` },
    );
  }
  throw new Error(`the ${role} wrote nothing of at most ${WORDS} words in ${WRITES} attempts`);
}

async function writeCard(model: Model, setup: Setup, rounds: readonly Played[]): Promise<string> {
  return short(model, "customer", [
    { role: "system", content: customerBrief(setup, rounds) },
    {
      role: "user",
      content: `Write the card you would post for a builder to do this work, in at most ${WORDS} words. Reply with the card only.`,
    },
  ]);
}

async function interview(model: Model, setup: Setup, card: string, rounds: readonly Played[]): Promise<Exchange[]> {
  const exchanges: Exchange[] = [];
  while (exchanges.length < MAX_QUESTIONS) {
    const asked = await short(model, "interviewer", [
      {
        role: "system",
        content: [
          `A customer has posted a card for a builder. Before the builder starts, you may ask the customer up to ${MAX_QUESTIONS} questions, one at a time, about what the card leaves unsaid. You see only the card and the answers.`,
          ...earlier(rounds, "interviewer"),
        ],
      },
      {
        role: "user",
        content: `Card: ${card}${exchanges.length > 0 ? `\n\n${exchanged(exchanges)}` : ""}\n\nReply with your next question only, one question in at most ${WORDS} words, or with DONE if you have nothing more to ask.`,
      },
    ]);
    if (/^\W*done\b/i.test(asked)) break;
    const answer = await short(model, "customer", [
      { role: "system", content: [...customerBrief(setup, rounds), `\n\nYou posted this card: ${card}`] },
      ...exchanges.flatMap((e): Message[] => [
        { role: "user", content: e.question },
        { role: "assistant", content: e.answer },
      ]),
      { role: "user", content: `The builder's interviewer asks: ${asked}\nAnswer as yourself, in at most ${WORDS} words.` },
    ]);
    exchanges.push({ question: asked, answer });
  }
  return exchanges;
}

async function choose(
  model: Model,
  card: string,
  exchanges: readonly Exchange[],
  shown: readonly string[],
  memory: readonly string[],
): Promise<number> {
  const qa = exchanges.length > 0 ? `\n\nThe customer answered these questions:\n${exchanged(exchanges)}` : "";
  const messages: Message[] = [
    {
      role: "system",
      content: [`You are a builder. A customer posted a card for some work; pick the one candidate below that the customer meant.`, ...memory],
    },
    {
      role: "user",
      content: `Card: ${card}${qa}\n\nThe candidates:\n${listed(shown)}\n\nReply with JSON only: {"pick": <number>}`,
    },
  ];
  for (let attempt = 0; attempt < PICK_ATTEMPTS; attempt++) {
    const raw = json((await model("builder", messages)).text);
    const choice = typeof raw === "object" && raw !== null ? (raw as { pick?: unknown }).pick : undefined;
    if (typeof choice === "number" && Number.isSafeInteger(choice) && choice >= 1 && choice <= shown.length) return choice;
  }
  throw new Error(`the builder gave no pick from 1 to ${shown.length} in ${PICK_ATTEMPTS} attempts`);
}

export type Blind = { readonly id: string; readonly shown: readonly string[]; readonly target: number; readonly pick: number };

function arranged(setup: Setup): { shown: string[]; target: number } {
  const order = shuffled(setup.candidates.length, setup.id);
  return { shown: order.map((n) => setup.candidates[n] ?? ""), target: order.indexOf(setup.target - 1) + 1 };
}

export async function blind(model: Model, setup: Setup): Promise<Blind> {
  const { shown, target } = arranged(setup);
  return { id: setup.id, shown, target, pick: await choose(model, "(no card)", [], shown, []) };
}

export async function play(base: Model, setup: Setup, rounds: readonly Played[] = []): Promise<Played> {
  const calls: Call[] = [];
  const model = recorded(base, calls);
  const { shown, target } = arranged(setup);
  const machine = createMachine();
  send(machine, { type: "begin", kind: setup.kind, count: shown.length, target });
  const card = await writeCard(model, setup, rounds);
  send(machine, { type: "writeCard", text: card });
  const written = await choose(model, card, [], shown, earlier(rounds, "written"));
  send(machine, { type: "pickWritten", choice: written });
  const exchanges = await interview(model, setup, card, rounds);
  for (const _ of exchanges) send(machine, { type: "exchange" });
  send(machine, { type: "closeInterview" });
  send(machine, { type: "pickInterview", choice: await choose(model, card, exchanges, shown, earlier(rounds, "interview")) });
  const trial = machine.get();
  return {
    id: setup.id,
    kind: setup.kind,
    shown,
    target,
    card,
    exchanges,
    written: { pick: trial.written.pick, accepted: trial.written.accepted },
    interview: { pick: trial.interview.pick, accepted: trial.interview.accepted },
    pairing: pairing(trial),
    tokens: calls.reduce((sum, c) => sum + c.reply.tokens, 0),
    cached: calls.reduce((sum, c) => sum + c.reply.cached, 0),
    calls,
  };
}
