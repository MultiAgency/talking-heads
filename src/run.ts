// spec/index.md, "Story: Set up a trial"
import { appendFile, mkdir, readFile, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { MODELS, near, type Model, type Player } from "./model.ts";
import { blind, play, shuffled, words, type Blind, type Played, type Setup } from "./play.ts";
import { aboveChance, broken, cardLengthsByRound, outcome } from "./report.ts";
import {
  DOMAINS,
  authorBoard,
  authorWants,
  candidates,
  customerView,
  fingerprint,
  parseBoard,
  parseWants,
  bears,
  misread,
  readBackground,
  readFacts,
  READS,
  BACKGROUND,
  type Board,
  type Aside,
  type Reading,
  type Want,
} from "./wants.ts";

const ROOT = join(import.meta.dirname, "..");
const PER_DOMAIN = 5;
const DEV_DOMAINS: readonly string[] = ["a team's wiki", "a shop's returns process"];
const PARALLEL = 6;
const ROUNDS = 6;

type Paths = { readonly wants: string; readonly board: string; readonly runs: string };
const paths = (set: "main" | "dev"): Paths => ({
  wants: join(ROOT, "wants", set === "dev" ? "dev-wants.json" : "wants.json"),
  board: join(ROOT, "wants", set === "dev" ? "dev-board.json" : "board.json"),
  runs: join(ROOT, "runs", set),
});
const FROZEN = join(ROOT, "wants", "frozen.json");

function say(line: string): void {
  process.stdout.write(`${line}\n`);
}

async function readJson(path: string): Promise<unknown> {
  return JSON.parse(await readFile(path, "utf8"));
}

async function writeJson(path: string, value: unknown): Promise<void> {
  await mkdir(dirname(path), { recursive: true });
  await writeFile(path, `${JSON.stringify(value, null, 2)}\n`);
}

async function pool<T, R>(items: readonly T[], work: (item: T) => Promise<R>): Promise<R[]> {
  const results: R[] = [];
  let next = 0;
  const lane = async (): Promise<void> => {
    for (let item = items[next++]; item !== undefined; item = items[next++]) results.push(await work(item));
  };
  await Promise.all(Array.from({ length: PARALLEL }, lane));
  return results;
}

async function author(model: Model, set: "main" | "dev"): Promise<void> {
  const domains: readonly string[] = set === "dev" ? DEV_DOMAINS : DOMAINS;
  const drafts = join(dirname(paths(set).wants), `${set}-drafts`);
  await pool(domains, async (domain) => {
    const prefix = `w${domains.indexOf(domain) + 1}`;
    const path = join(drafts, `${prefix}.json`);
    if (await readFile(path).then(() => true, () => false)) return;
    for (let attempt = 0; attempt < 5; attempt++) {
      const got = await authorWants(model, domain, PER_DOMAIN, prefix).catch((error: unknown) => {
        say(`${domain}: ${String(error)}`);
        return [];
      });
      say(`${domain}: attempt ${attempt + 1}, ${got.length} of ${PER_DOMAIN} well-formed`);
      if (got.length === PER_DOMAIN) return writeJson(path, got);
    }
    say(`${domain}: no ${PER_DOMAIN} well-formed wants in 5 attempts; run author again to retry it`);
  });
  const all = await assemble(set);
  if (!(await readFile(paths(set).board).then(() => true, () => false))) {
    const board = await authorBoard(model, set === "dev" ? "a team's wiki" : "an invoicing app");
    if (!board) throw new Error("the board was not well-formed: run author again");
    await writeJson(paths(set).board, board);
  }
  say(`wrote ${all.length} wants to wants/, with a board of 6 issues`);
}

const draftsOf = (set: "main" | "dev") => join(dirname(paths(set).wants), `${set}-drafts`);
const domainsOf = (set: "main" | "dev"): readonly string[] => (set === "dev" ? DEV_DOMAINS : DOMAINS);

async function assemble(set: "main" | "dev"): Promise<Want[]> {
  const domains = domainsOf(set);
  const all: Want[] = [];
  for (const domain of domains) {
    const got = await readJson(join(draftsOf(set), `w${domains.indexOf(domain) + 1}.json`)).catch(() => undefined);
    if (got === undefined) throw new Error(`no wants yet for ${domain}: run author again`);
    all.push(...parseWants(got));
  }
  await writeJson(paths(set).wants, all);
  return all;
}

async function rewrite(model: Model, set: "main" | "dev", player: Player, named: readonly string[]): Promise<void> {
  for (let round = 1; round <= 5; round++) {
    const checked = misreadIds(await lines<Reading>(runPath(set, "facts", player)), await lines<Aside>(runPath(set, "background", player)));
    const failing = [...new Set([...(round === 1 ? named : []), ...checked])];
    if (failing.length === 0) return say("every want passes the fact and background checks");
    say(`round ${round}: writing again ${failing.join(", ")}`);
    const domains = domainsOf(set);
    for (const id of failing) {
      const prefix = id.split("-")[0] ?? "";
      const path = join(draftsOf(set), `${prefix}.json`);
      const drafts = parseWants(await readJson(path));
      const domain = domains[Number(prefix.slice(1)) - 1] ?? "";
      const others = drafts.filter((w) => w.id !== id).map((w) => w.want);
      const old = drafts.find((w) => w.id === id);
      if (!old) throw new Error(`${id}: no such want in ${prefix}.json`);
      let fresh: Want | undefined;
      for (let attempt = 0; attempt < 5 && !fresh; attempt++) {
        fresh = (await authorWants(model, domain, 1, prefix, others).catch(() => []))[0];
      }
      if (!fresh) throw new Error(`${id}: no well-formed want in 5 attempts; run rewrite again`);
      await appendFile(join(ROOT, "runs", "dev", "rewritten", `${set}.jsonl`), `${JSON.stringify(old)}\n`);
      await writeJson(path, drafts.map((w) => (w.id === id ? { ...fresh, id } : w)));
    }
    await assemble(set);
    await checkFacts(model, set, player, new Set(failing));
    await playBlind(model, set, player, new Set(failing));
  }
  throw new Error("wants still fail after 5 rounds of writing again");
}

async function merge<T extends { readonly id: string }>(path: string, only: ReadonlySet<string> | undefined, fresh: readonly T[]): Promise<T[]> {
  const kept = only ? (await lines<T>(path)).filter((r) => !only.has(r.id)) : [];
  const all = [...kept, ...fresh];
  await mkdir(dirname(path), { recursive: true });
  await writeFile(path, all.map((r) => JSON.stringify(r)).join("\n") + "\n");
  return all;
}

async function load(set: "main" | "dev"): Promise<{ wants: Want[]; board: Board }> {
  const wants = parseWants(await readJson(paths(set).wants));
  const board = parseBoard(await readJson(paths(set).board));
  if (set === "main") {
    const frozen = (await readJson(FROZEN)) as { wants?: unknown; board?: unknown };
    if (frozen.wants !== fingerprint(wants) || frozen.board !== fingerprint(board)) {
      throw new Error("wants/ no longer matches wants/frozen.json: the main run plays only the frozen set");
    }
  }
  return { wants, board };
}

async function freeze(): Promise<void> {
  const wants = parseWants(await readJson(paths("main").wants));
  const board = parseBoard(await readJson(paths("main").board));
  const picks = await lines<Blind>(runPath("main", "blind", "deepseek"));
  if (new Set(picks.map((p) => p.id)).size !== wants.length) {
    throw new Error("freeze needs a blind pick of every want first: pnpm game blind");
  }
  const readings = await lines<Reading>(runPath("main", "facts", "deepseek"));
  const asides = await lines<Aside>(runPath("main", "background", "deepseek"));
  const facts = wants.reduce((sum, w) => sum + 2 * w.conditions.filter((c) => c.granted).length, 0);
  const wrong = misreadIds(readings, asides);
  if (readings.length !== facts || asides.length !== wants.length * BACKGROUND || wrong.length > 0) {
    throw new Error(`freeze needs every fact read as its own option: pnpm game facts${wrong.length > 0 ? `; misread in ${wrong.join(", ")}` : ""}`);
  }
  const blindHits = picks.filter((p) => p.pick === p.target).length;
  const chance = picks.reduce((sum, p) => sum + 1 / p.shown.length, 0);
  const p = aboveChance(blindHits, picks.length, chance / picks.length);
  if (p < 0.05) throw new Error(`blind picks hit ${blindHits}, above chance ${chance.toFixed(1)} (p = ${p.toFixed(3)}): not frozen`);
  await writeJson(FROZEN, { wants: fingerprint(wants), board: fingerprint(board), count: wants.length, blindHits, chance, p });
  say(`froze ${wants.length} wants and the board; blind picks hit ${blindHits}, chance ${chance.toFixed(1)}, p = ${p.toFixed(3)}`);
}

function misreadIds(readings: readonly Reading[], asides: readonly Aside[]): string[] {
  return [...new Set([...readings.filter(misread), ...asides.filter(bears)].map((r) => r.id))];
}

async function checkFacts(model: Model, set: "main" | "dev", player: Player, only?: ReadonlySet<string>): Promise<void> {
  const wants = parseWants(await readJson(paths(set).wants)).filter((w) => !only || only.has(w.id));
  const readings = await merge(runPath(set, "facts", player), only, (await pool(wants, (want) => readFacts(model, want))).flat());
  const asides = await merge(runPath(set, "background", player), only, (await pool(wants, (want) => readBackground(model, want))).flat());
  const wrong = misreadIds(readings, asides);
  say(
    `facts read as their own option by most of ${READS} reads: ${readings.length - readings.filter(misread).length} of ${readings.length}; background facts read as deciding none: ${asides.length - asides.filter(bears).length} of ${asides.length}; to write again: ${wrong.length > 0 ? wrong.join(", ") : "none"}`,
  );
}

async function playBlind(model: Model, set: "main" | "dev", player: Player, only?: ReadonlySet<string>): Promise<void> {
  const wants = parseWants(await readJson(paths(set).wants)).filter((w) => !only || only.has(w.id));
  const picks = await merge(runPath(set, "blind", player), only, await pool(wants, (want) => blind(model, doneSetup(want))));
  const hits = picks.filter((p) => p.pick === p.target).length;
  const chance = picks.reduce((sum, p) => sum + 1 / p.shown.length, 0);
  say(`blind picks with no card: ${hits} of ${picks.length} hit the target; chance ${chance.toFixed(1)}`);
}

async function lines<T>(path: string): Promise<T[]> {
  const text = await readFile(path, "utf8").catch(() => "");
  return text
    .split("\n")
    .filter(Boolean)
    .map((line) => JSON.parse(line) as T);
}

const done = (path: string): Promise<Played[]> => lines<Played>(path);

function doneSetup(want: Want): Setup {
  return { id: want.id, kind: "Done", customer: customerView(want), candidates: candidates(want), target: 1 };
}

const runPath = (set: "main" | "dev", game: "done" | "reference" | "blind" | "facts" | "background", player: Player) =>
  join(paths(set).runs, player, `${game}.jsonl`);

async function playDone(model: Model, set: "main" | "dev", player: Player): Promise<void> {
  const { wants } = await load(set);
  const path = runPath(set, "done", player);
  await mkdir(dirname(path), { recursive: true });
  const finished = new Set((await done(path)).map((p) => p.id));
  await pool(
    wants.filter((w) => !finished.has(w.id)),
    async (want) => {
      const played = await play(model, doneSetup(want)).catch((error: unknown) => {
        say(`${want.id}: not played, run again to retry: ${String(error)}`);
        return undefined;
      });
      if (!played) return;
      await appendFile(path, `${JSON.stringify(played)}\n`);
      say(`${want.id}: ${played.pairing}`);
    },
  );
}

async function playReference(model: Model, set: "main" | "dev", player: Player): Promise<void> {
  const { board } = await load(set);
  const path = runPath(set, "reference", player);
  await mkdir(dirname(path), { recursive: true });
  const rounds = await done(path);
  const schedule = Array.from({ length: ROUNDS }, (_, round) =>
    shuffled(board.issues.length, `round-${round + 1}`).map((issue) => ({ round, issue })),
  ).flat();
  for (const { round, issue } of schedule.slice(rounds.length)) {
    const setup: Setup = {
      id: `r${round + 1}-i${issue + 1}`,
      kind: "Reference",
      customer: board.issues.map((text, n) => `${n + 1}. ${text}`).join("\n"),
      candidates: board.issues,
      target: issue + 1,
    };
    const played = await play(model, setup, rounds);
    rounds.push(played);
    await appendFile(path, `${JSON.stringify(played)}\n`);
    say(`${setup.id}: ${played.pairing}`);
  }
}

async function report(set: "main" | "dev"): Promise<void> {
  const { wants, board } = await load(set);
  const summary: Record<string, unknown> = {};
  for (const player of Object.keys(MODELS) as Player[]) {
    const played = await done(runPath(set, "done", player));
    const reference = await done(runPath(set, "reference", player));
    if (played.length === 0 && reference.length === 0) continue;
    summary[player] = {
      model: MODELS[player],
      done: {
        ...outcome(played),
        brokenWritten: broken(played, wants, "written"),
        brokenInterview: broken(played, wants, "interview"),
        cardWords: played.reduce((sum, p) => sum + words(p.card), 0) / Math.max(1, played.length),
        questions: played.reduce((sum, p) => sum + p.exchanges.length, 0) / Math.max(1, played.length),
        tokens: played.reduce((sum, p) => sum + p.tokens, 0),
      },
      reference: { ...outcome(reference), cardWordsByRound: cardLengthsByRound(reference, board.issues.length) },
    };
  }
  await writeJson(join(paths(set).runs, "summary.json"), summary);
  say(JSON.stringify(summary, null, 2));
}

const [command, game] = process.argv.slice(2);
const set = process.argv.includes("--dev") ? "dev" : "main";
const key = process.env["NEAR_API_KEY"] ?? "";
if (key === "" && ["author", "blind", "facts", "rewrite", "play"].includes(command ?? "")) throw new Error("set NEAR_API_KEY, in the environment or in .env (see .env.example)");
const named = process.argv.includes("--model") ? process.argv[process.argv.indexOf("--model") + 1] : "deepseek";
if (named === undefined || !(named in MODELS)) throw new Error(`--model is one of ${Object.keys(MODELS).join(", ")}`);
const player = named as Player;
const model = near(key, fetch, player);
if (command === "author") await author(model, set);
else if (command === "freeze") await freeze();
else if (command === "blind") await playBlind(model, set, player);
else if (command === "facts") await checkFacts(model, set, player);
else if (command === "rewrite") await rewrite(model, set, player, process.argv.slice(3).filter((a) => /^w\d+-\d+$/.test(a)));
else if (command === "play" && game === "done") await playDone(model, set, player);
else if (command === "play" && game === "reference") await playReference(model, set, player);
else if (command === "report") await report(set);
else say("usage: pnpm run game author|facts|rewrite [ids]|blind|freeze|play done|play reference|report [--model deepseek|glm|qwen|gpt|claude] [--dev]");
