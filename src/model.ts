// spec/index.md, "Story: Set up a trial"
import { setTimeout as wait } from "node:timers/promises";

export const MODELS = {
  deepseek: "deepseek-ai/DeepSeek-V4.1-Flash-1017",
  glm: "z-ai/glm-5.3-flash",
  qwen: "Qwen/Qwen3.8-27B",
  gpt: "openai/gpt-5.5",
  claude: "anthropic/claude-sonnet-5-5",
} as const;
export type Player = keyof typeof MODELS;
export const AUTHOR = MODELS.deepseek;
const NO_REASONING_EFFORT: ReadonlySet<string> = new Set([MODELS.claude]);
const MARKED_CACHE: ReadonlySet<string> = new Set([MODELS.claude]);
const CACHE_MARKS = 3;

export type Role = "author" | "customer" | "interviewer" | "builder" | "contractor";
export type Message = { readonly role: "system" | "user" | "assistant"; readonly content: string | readonly string[] };
export type Reply = { readonly text: string; readonly tokens: number; readonly cached: number; readonly model: string };

export const joined = (content: Message["content"]): string => (typeof content === "string" ? content : content.join(""));

function wire(name: string, messages: readonly Message[]): unknown[] {
  return messages.map(({ role, content }) => {
    if (typeof content === "string" || !MARKED_CACHE.has(name)) return { role, content: joined(content) };
    const parts = content.filter((text) => text !== "");
    return {
      role,
      content: parts.map((text, n) =>
        n >= parts.length - CACHE_MARKS ? { type: "text", text, cache_control: { type: "ephemeral" } } : { type: "text", text },
      ),
    };
  });
}
export type Call = { readonly role: Role; readonly messages: readonly Message[]; readonly reply: Reply };
export type Model = (role: Role, messages: readonly Message[]) => Promise<Reply>;

const ENDPOINT = "https://cloud-api.near.ai/v1/chat/completions";
const ATTEMPTS = 5;
const BACKOFF_MS = 5_000;

function parseReply(body: unknown, model: string): Reply | undefined {
  if (typeof body !== "object" || body === null) return undefined;
  const { choices, usage } = body as { choices?: unknown; usage?: unknown };
  if (!Array.isArray(choices)) return undefined;
  const first: unknown = choices[0];
  if (typeof first !== "object" || first === null) return undefined;
  const message = (first as { message?: unknown }).message;
  if (typeof message !== "object" || message === null) return undefined;
  const content = (message as { content?: unknown }).content;
  if (typeof content !== "string" || content.trim() === "") return undefined;
  const counts = (typeof usage === "object" && usage !== null ? usage : {}) as {
    total_tokens?: unknown;
    prompt_tokens_details?: { cached_tokens?: unknown } | null;
  };
  const total = counts.total_tokens;
  const cached = counts.prompt_tokens_details?.cached_tokens;
  return { text: content.trim(), tokens: typeof total === "number" ? total : 0, cached: typeof cached === "number" ? cached : 0, model };
}

export function near(key: string, send: typeof fetch = fetch, player: Player = "deepseek"): Model {
  return async (role, messages) => {
    const name = role === "author" ? AUTHOR : MODELS[player];
    const effort = NO_REASONING_EFFORT.has(name) ? {} : { reasoning_effort: "low" };
    const failures: string[] = [];
    for (let attempt = 0; attempt < ATTEMPTS; attempt++) {
      if (attempt > 0) await wait(BACKOFF_MS * 2 ** (attempt - 1));
      const response = await send(ENDPOINT, {
        method: "POST",
        headers: { "content-type": "application/json", authorization: `Bearer ${key}` },
        body: JSON.stringify({ model: name, messages: wire(name, messages), ...effort, max_tokens: role === "author" ? 32_768 : 8888 }),
        signal: AbortSignal.timeout(role === "author" ? 600_000 : 180_000),
      }).catch((error: unknown) => error);
      if (!(response instanceof Response)) {
        failures.push(String(response));
        continue;
      }
      const reply = response.ok ? parseReply(await response.json().catch(() => undefined), name) : undefined;
      if (reply) return reply;
      failures.push(`${response.status}`);
    }
    throw new Error(`${name} gave no reply in ${ATTEMPTS} attempts: ${failures.join(", ")}`);
  };
}

export function recorded(model: Model, calls: Call[]): Model {
  return async (role, messages) => {
    const reply = await model(role, messages);
    calls.push({ role, messages, reply });
    return reply;
  };
}

export function json(text: string): unknown {
  const start = text.search(/[[{]/);
  const end = Math.max(text.lastIndexOf("}"), text.lastIndexOf("]"));
  if (start < 0 || end < start) return undefined;
  try {
    return JSON.parse(text.slice(start, end + 1));
  } catch {
    return undefined;
  }
}
