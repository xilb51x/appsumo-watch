// POST /api/investigate {slug}
// Checks the slug, counts investigate_requested rows in NCB events, writes an
// audit row, then dispatches .github/workflows/investigate.yml.
// Hosts: api.nocodebackend.com and api.github.com only. Redirects are refused.
// Tokens are never logged and never copied into a response.

import { accessGate } from "./_shared/auth.mts";
import { HttpError, json } from "./_shared/http.mts";
import {
  NcbReader,
  readCredentials,
  redact,
  type TableSource,
} from "./_shared/ncb.mts";
import { SLUG_RE, type Row } from "./_shared/shape.mts";

export const SLUG_WINDOW_MS = 10 * 60 * 1000;
export const DAY_WINDOW_MS = 24 * 60 * 60 * 1000;
export const DAY_CAP = 20;
export const GH_REPO_RE = /^[A-Za-z0-9_.-]{1,80}\/[A-Za-z0-9_.-]{1,80}$/;
const GH_HOST = "api.github.com";
const DISPATCH_REF = "main";

export interface InvestigateStore extends TableSource {
  createEvent(fields: Row): Promise<void>;
}

export interface DispatchInput {
  repo: string;
  slug: string;
  token: string;
}

export type DispatchFn = (input: DispatchInput) => Promise<void>;

export interface RateLimitHit {
  scope: "slug" | "day";
  retryAfterSeconds: number;
}

export interface InvestigateDeps {
  env: NodeJS.ProcessEnv;
  store?: InvestigateStore;
  dispatch?: DispatchFn;
  now?: () => Date;
  requestId?: () => string;
}

function envValue(env: NodeJS.ProcessEnv, name: string): string {
  const value = env[name];
  return typeof value === "string" ? value.trim() : "";
}

export function redactSecrets(text: string, secrets: readonly string[]): string {
  let out = text;
  for (const secret of secrets) {
    if (secret) {
      out = out.split(secret).join("[redacted]");
    }
  }
  out = out.replace(/Bearer\s+\S+/gi, "Bearer [redacted]");
  return out.replace(/\n/g, " ").slice(0, 240);
}

export function githubDispatchUrl(repo: string): string {
  if (!GH_REPO_RE.test(repo)) {
    throw new HttpError(503, "GH_REPO is not configured");
  }
  const slash = repo.indexOf("/");
  const owner = repo.slice(0, slash);
  const name = repo.slice(slash + 1);
  return `https://api.github.com/repos/${encodeURIComponent(owner)}/${encodeURIComponent(name)}/actions/workflows/investigate.yml/dispatches`;
}

export function assertGithubDispatchUrl(raw: string): URL {
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new HttpError(502, "refusing GitHub URL: host is not allowed");
  }
  const portOk = url.port === "" || url.port === "443";
  const pathOk = /^\/repos\/[A-Za-z0-9_.%-]+\/[A-Za-z0-9_.%-]+\/actions\/workflows\/investigate\.yml\/dispatches$/.test(url.pathname);
  if (url.protocol !== "https:" || url.hostname !== GH_HOST || !portOk || url.username !== "" || url.password !== "" || !pathOk) {
    throw new HttpError(502, "refusing GitHub URL: host is not allowed");
  }
  return url;
}

export function createGithubFetch(base: typeof fetch): (url: string, init: RequestInit) => Promise<Response> {
  return async (url, init) => {
    assertGithubDispatchUrl(url);
    let res: Response;
    try {
      res = await base(url, { ...init, redirect: "manual" });
    } catch {
      throw new HttpError(502, "GitHub dispatch failed: network error");
    }
    if (res.status >= 300 && res.status < 400) {
      await res.arrayBuffer().catch(() => undefined);
      throw new HttpError(502, "GitHub dispatch failed: redirect refused");
    }
    return res;
  };
}

export function parseEventTime(value: unknown): number | null {
  if (typeof value !== "string" || value.trim() === "") {
    return null;
  }
  const ms = Date.parse(value);
  return Number.isFinite(ms) ? ms : null;
}

export function rateLimit(events: readonly Row[], slug: string, nowMs: number): RateLimitHit | null {
  const requested = events.filter((row) => row.kind === "investigate_requested");
  let newestSlug = -1;
  const dayHits: number[] = [];
  for (const row of requested) {
    const at = parseEventTime(row.at);
    if (at == null) {
      continue;
    }
    const age = nowMs - at;
    if (age < 0 || age < DAY_WINDOW_MS) {
      dayHits.push(at);
    }
    if (row.slug === slug && (age < 0 || age < SLUG_WINDOW_MS)) {
      if (at > newestSlug) {
        newestSlug = at;
      }
    }
  }
  if (newestSlug >= 0) {
    const waitMs = Math.max(1000, newestSlug + SLUG_WINDOW_MS - nowMs);
    return { scope: "slug", retryAfterSeconds: Math.ceil(waitMs / 1000) };
  }
  if (dayHits.length >= DAY_CAP) {
    const oldest = Math.min(...dayHits);
    const waitMs = Math.max(1000, oldest + DAY_WINDOW_MS - nowMs);
    return { scope: "day", retryAfterSeconds: Math.ceil(waitMs / 1000) };
  }
  return null;
}

function rateLimitResponse(hit: RateLimitHit): Response {
  const error = hit.scope === "slug"
    ? "This deal was investigated in the last 10 minutes."
    : "Investigate is limited to 20 requests in 24 hours.";
  const res = json(429, {
    error,
    retry_after_seconds: hit.retryAfterSeconds,
    scope: hit.scope,
  }, "none");
  res.headers.set("Retry-After", String(hit.retryAfterSeconds));
  return res;
}

async function readJsonObject(req: Request): Promise<Record<string, unknown>> {
  const raw = await req.text();
  if (raw.length > 4096) {
    throw new HttpError(400, "Invalid request body");
  }
  let parsed: unknown;
  try {
    parsed = JSON.parse(raw);
  } catch {
    throw new HttpError(400, "Invalid request body");
  }
  if (parsed == null || typeof parsed !== "object" || Array.isArray(parsed)) {
    throw new HttpError(400, "Invalid request body");
  }
  return parsed as Record<string, unknown>;
}

function requestId(): string {
  const cryptoRef = globalThis.crypto;
  if (cryptoRef && typeof cryptoRef.randomUUID === "function") {
    return "req-" + cryptoRef.randomUUID();
  }
  return "req-" + Date.now().toString(36);
}

export async function dispatchGithub(input: DispatchInput, base: typeof fetch = globalThis.fetch): Promise<void> {
  const url = assertGithubDispatchUrl(githubDispatchUrl(input.repo));
  const fetchImpl = createGithubFetch(base);
  const res = await fetchImpl(url.toString(), {
    method: "POST",
    headers: {
      Authorization: "Bearer " + input.token,
      Accept: "application/vnd.github+json",
      "Content-Type": "application/json",
      "User-Agent": "appsumo-watch-investigate",
      "X-GitHub-Api-Version": "2022-11-28",
    },
    body: JSON.stringify({ ref: DISPATCH_REF, inputs: { slug: input.slug } }),
    redirect: "manual",
  });
  if (res.status < 200 || res.status >= 300) {
    const body = await res.text();
    throw new HttpError(502, `GitHub dispatch failed: HTTP ${res.status} ${redactSecrets(body, [input.token])}`.trim());
  }
  await res.arrayBuffer().catch(() => undefined);
}

function methodNotAllowed(): Response {
  const res = json(405, { error: "Method not allowed" }, "none");
  res.headers.set("Allow", "POST");
  return res;
}

export async function handleInvestigate(req: Request, deps: InvestigateDeps = { env: process.env }): Promise<Response> {
  const denied = accessGate(req);
  if (denied) return denied;
  const env = deps.env;
  const secrets: string[] = [];
  try {
    if (req.method !== "POST") {
      return methodNotAllowed();
    }
    const body = await readJsonObject(req);
    const slug = body.slug;
    if (typeof slug !== "string" || !SLUG_RE.test(slug)) {
      throw new HttpError(400, "Invalid slug");
    }
    const creds = readCredentials(env);
    secrets.push(creds.key, creds.instance);
    const token = envValue(env, "GH_DISPATCH_TOKEN");
    const repo = envValue(env, "GH_REPO");
    if (token) {
      secrets.push(token);
    }
    if (!token) {
      throw new HttpError(503, "GH_DISPATCH_TOKEN is not configured");
    }
    if (!GH_REPO_RE.test(repo)) {
      throw new HttpError(503, "GH_REPO is not configured");
    }
    const store = deps.store ?? NcbReader.fromEnv(env);
    const deals = await store.readTable("deals");
    if (!deals.some((row) => row.slug === slug)) {
      return json(404, { error: "Deal not found" }, "none");
    }
    const now = (deps.now ?? (() => new Date()))();
    const events = await store.readTable("events");
    const limited = rateLimit(events, slug, now.getTime());
    if (limited) {
      return rateLimitResponse(limited);
    }
    const at = now.toISOString().replace(/\.\d{3}Z$/, "Z");
    const audit: Row = {
      slug,
      at,
      kind: "investigate_requested",
      field: "request",
      old_value: null,
      new_value: "queued",
      run_id: (deps.requestId ?? requestId)(),
      note: "dashboard",
    };
    await store.createEvent(audit);
    const dispatch = deps.dispatch ?? ((input: DispatchInput) => dispatchGithub(input));
    await dispatch({ repo, slug, token });
    return json(202, { ok: true, slug, status: "queued" }, "none");
  } catch (err) {
    if (err instanceof HttpError) {
      if (err.status === 405) {
        return methodNotAllowed();
      }
      const message = redactSecrets(redact(err.message, secrets[0] || "", secrets[1] || ""), secrets);
      return json(err.status, { error: message }, "none");
    }
    return json(502, { error: "Investigate failed" }, "none");
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleInvestigate(req, { env: process.env });
}

export const config = {
  path: "/api/investigate",
  method: "POST",
};
