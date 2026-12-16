// Server-side NCB read client. Used only by Netlify Functions.
//
// Credentials come from process.env at request time:
//   NCB_INSTANCE (required)
//   NCB_READ_KEY (preferred)
//   NCB_SECRET_KEY is used only when NCB_READ_KEY is unset.
// Values are never logged, never returned, and never written into source.

import { HttpError } from "./http.mts";
import { isTable, projectScoreV8, scrubText, type Row, type TableName } from "./shape.mts";

const API_ORIGIN = "https://api.nocodebackend.com";
const API_HOST = "api.nocodebackend.com";
const PAGE_LIMIT = 500;
const MAX_PAGES = 60;

const INSTANCE_RE = /^[A-Za-z0-9_-]{1,80}$/;

export type FetchLike = (url: string, init: RequestInit) => Promise<Response>;

/** Column equality filters sent to NCB (?slug=x, ?is_latest=1). Callers still filter rows themselves. */
export type TableFilter = Record<string, string>;

const FILTER_KEY_RE = /^[a-z_]{1,40}$/;
const FILTER_VALUE_RE = /^[A-Za-z0-9_.-]{1,80}$/;

export interface TableSource {
  readTable(table: TableName, filter?: TableFilter): Promise<Row[]>;
}

function cleanFilter(filter?: TableFilter): [string, string][] {
  if (!filter) return [];
  return Object.entries(filter).filter(([k, v]) => FILTER_KEY_RE.test(k) && typeof v === "string" && FILTER_VALUE_RE.test(v));
}

function parseNcbUrl(raw: string): URL {
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new HttpError(502, "refusing NCB URL: host is not allowed");
  }
  const portOk = url.port === "" || url.port === "443";
  if (url.protocol !== "https:" || url.hostname !== API_HOST || !portOk || url.username !== "" || url.password !== "") {
    throw new HttpError(502, "refusing NCB URL: host is not allowed");
  }
  return url;
}

export function assertNcbUrl(raw: string): URL {
  const url = parseNcbUrl(raw);
  if (!/^\/read\/[a-z0-9_]+$/.test(url.pathname)) {
    throw new HttpError(502, "refusing NCB URL: path is not allowed");
  }
  return url;
}

export function assertNcbCreateEventUrl(raw: string): URL {
  const url = parseNcbUrl(raw);
  if (url.pathname !== "/create/events") {
    throw new HttpError(502, "refusing NCB URL: path is not allowed");
  }
  return url;
}

// Long v8.1 text (potential_streams is up to ~1,500 chars) keeps more than the 240-char default.
// deals: tagline (300) and overview (500) are longer than the default.
const LONG_TEXT_TABLES = new Set(["scores_v8", "deals"]);
const LONG_TEXT_MAX = 2000;

export function redact(text: string, secret: string, instance: string, max = 240): string {
  let out = scrubText(text);
  if (secret) {
    out = out.split(secret).join("[redacted]");
  }
  if (instance) {
    out = out.split(instance).join("[redacted]");
  }
  out = out.replace(/Bearer\s+\S+/gi, "Bearer [redacted]");
  return out.replace(/\n/g, " ").slice(0, max);
}

export function createNcbFetch(base: typeof fetch): FetchLike {
  return async (url, init) => {
    const method = (init?.method || "GET").toUpperCase();
    if (method === "POST") {
      assertNcbCreateEventUrl(url);
    } else {
      assertNcbUrl(url);
    }
    let res: Response;
    try {
      res = await base(url, { ...init, redirect: "manual" });
    } catch {
      throw new HttpError(502, "NCB request failed: network error");
    }
    if (res.status >= 300 && res.status < 400) {
      await res.arrayBuffer().catch(() => undefined);
      throw new HttpError(502, "NCB request failed: redirect refused");
    }
    return res;
  };
}

function envValue(env: NodeJS.ProcessEnv, name: string): string {
  const value = env[name];
  return typeof value === "string" ? value.trim() : "";
}

export function readCredentials(env: NodeJS.ProcessEnv = process.env): { instance: string; key: string } {
  const instance = envValue(env, "NCB_INSTANCE");
  const readKey = envValue(env, "NCB_READ_KEY");
  const key = readKey || envValue(env, "NCB_SECRET_KEY");
  if (!instance || !key || !INSTANCE_RE.test(instance)) {
    throw new HttpError(503, "NCB is not configured");
  }
  return { instance, key };
}

function pageHasMore(payload: unknown): boolean {
  if (payload == null || typeof payload !== "object" || Array.isArray(payload)) {
    return false;
  }
  const metadata = (payload as Row).metadata;
  if (metadata == null || typeof metadata !== "object" || Array.isArray(metadata)) {
    return false;
  }
  return Boolean((metadata as Row).hasMore);
}

// NCB MySQL lowercases column names, so the v7 ROUTE number is stored as route_score.
// The read API still exposes it as ROUTE. The route string stays on route.
function exposeRouteScore(row: Row): Row {
  if (!Object.prototype.hasOwnProperty.call(row, "route_score")) {
    return row;
  }
  const out: Row = { ...row, ROUTE: row.route_score };
  delete out.route_score;
  return out;
}

function asRows(payload: unknown, depth = 0): unknown[] {
  if (payload == null) {
    return [];
  }
  if (Array.isArray(payload)) {
    return payload;
  }
  if (typeof payload === "object" && depth < 4) {
    const record = payload as Row;
    for (const key of ["data", "records", "rows", "result"]) {
      if (key in record) {
        return asRows(record[key], depth + 1);
      }
    }
    if ("id" in record) {
      return [record];
    }
  }
  throw new HttpError(502, "NCB response was not a list of rows");
}

function scrubRow(row: Row, secret: string, instance: string, max = 240): Row {
  const out: Row = {};
  for (const [key, value] of Object.entries(row)) {
    if (key === "codes" || key === "auth" || key === "sign_in_methods" || key === "access_notes") {
      continue;
    }
    if (typeof value === "string") {
      out[key] = redact(value, secret, instance, max);
    } else {
      out[key] = value;
    }
  }
  return out;
}

export class NcbReader implements TableSource {
  instance: string;
  key: string;
  fetchImpl: FetchLike;
  pageLimit: number;

  constructor(instance: string, key: string, fetchImpl: FetchLike, pageLimit = PAGE_LIMIT) {
    this.instance = instance;
    this.key = key;
    this.fetchImpl = fetchImpl;
    this.pageLimit = pageLimit;
  }

  static fromEnv(env: NodeJS.ProcessEnv = process.env, base: typeof fetch = globalThis.fetch, pageLimit = PAGE_LIMIT): NcbReader {
    const creds = readCredentials(env);
    return new NcbReader(creds.instance, creds.key, createNcbFetch(base), pageLimit);
  }

  async readTable(table: TableName, filter?: TableFilter): Promise<Row[]> {
    if (!isTable(table)) {
      throw new HttpError(502, "unknown table");
    }
    const rows: Row[] = [];
    const seen = new Set<string>();
    for (let page = 1; page <= MAX_PAGES; page += 1) {
      const { batch, hasMore } = await this.readPage(table, page, filter);
      let fresh = 0;
      for (const raw of batch) {
        if (raw == null || typeof raw !== "object" || Array.isArray(raw)) {
          throw new HttpError(502, "NCB response was not a list of rows");
        }
        const scrubbed = scrubRow(raw as Row, this.key, this.instance, LONG_TEXT_TABLES.has(table) ? LONG_TEXT_MAX : 240);
        const row = table === "scores" ? exposeRouteScore(scrubbed) : scrubbed;
        const ident = row.id == null ? "" : String(row.id);
        if (ident !== "") {
          if (seen.has(ident)) {
            continue;
          }
          seen.add(ident);
        }
        rows.push(row);
        fresh += 1;
      }
      if (batch.length > 0 && fresh === 0) {
        throw new HttpError(502, "NCB pagination repeated a page");
      }
      if (batch.length === 0 || !hasMore) {
        return rows;
      }
    }
    throw new HttpError(502, "NCB pagination ran too long");
  }

  async createEvent(fields: Row): Promise<void> {
    const params = new URLSearchParams();
    params.set("Instance", this.instance);
    const url = assertNcbCreateEventUrl(`${API_ORIGIN}/create/events?${params.toString()}`);
    const res = await this.fetchImpl(url.toString(), {
      method: "POST",
      headers: {
        Authorization: "Bearer " + this.key,
        Accept: "application/json",
        "Content-Type": "application/json",
      },
      body: JSON.stringify(fields),
      redirect: "manual",
    });
    const body = await res.text();
    if (res.status >= 300 && res.status < 400) {
      throw new HttpError(502, "NCB request failed: redirect refused");
    }
    if (res.status < 200 || res.status >= 300) {
      throw new HttpError(502, `NCB /create/events failed: HTTP ${res.status} ${redact(body, this.key, this.instance)}`.trim());
    }
  }

  private async readPage(table: TableName, page: number, filter?: TableFilter): Promise<{ batch: unknown[]; hasMore: boolean }> {
    const params = new URLSearchParams();
    params.set("Instance", this.instance);
    for (const [key, value] of cleanFilter(filter)) params.set(key, value);
    params.set("limit", String(this.pageLimit));
    params.set("page", String(page));
    const url = assertNcbUrl(`${API_ORIGIN}/read/${table}?${params.toString()}`);
    const res = await this.fetchImpl(url.toString(), {
      method: "GET",
      headers: {
        Authorization: "Bearer " + this.key,
        Accept: "application/json",
      },
      redirect: "manual",
    });
    const body = await res.text();
    if (res.status < 200 || res.status >= 300) {
      throw new HttpError(502, `NCB /read/${table} failed: HTTP ${res.status} ${redact(body, this.key, this.instance)}`.trim());
    }
    if (body.trim() === "") {
      return { batch: [], hasMore: false };
    }
    try {
      const payload = JSON.parse(body) as unknown;
      return { batch: asRows(payload), hasMore: pageHasMore(payload) };
    } catch (err) {
      if (err instanceof HttpError) {
        throw err;
      }
      throw new HttpError(502, "NCB request failed: invalid json");
    }
  }
}

/**
 * Short-lived read cache for a warm function instance. NCB changes once a day (the daily scan),
 * so repeat clicks within CACHE_MS reuse the last read instead of paging NCB again.
 */
const CACHE_MS = 60_000;
const CACHE_MAX = 200;

export class CachedSource implements TableSource {
  inner: TableSource;
  now: () => number;
  private memo = new Map<string, { at: number; rows: Promise<Row[]> }>();

  constructor(inner: TableSource, now: () => number = Date.now) {
    this.inner = inner;
    this.now = now;
  }

  readTable(table: TableName, filter?: TableFilter): Promise<Row[]> {
    const key = table + "?" + cleanFilter(filter).map(([k, v]) => k + "=" + v).sort().join("&");
    const hit = this.memo.get(key);
    if (hit && this.now() - hit.at < CACHE_MS) return hit.rows;
    const rows = this.inner.readTable(table, filter);
    if (this.memo.size >= CACHE_MAX) this.memo.clear();
    this.memo.set(key, { at: this.now(), rows });
    rows.catch(() => { if (this.memo.get(key)?.rows === rows) this.memo.delete(key); });
    return rows;
  }
}

let shared: { inner: NcbReader; cached: CachedSource } | null = null;

export function ncbFromEnv(): TableSource {
  const reader = NcbReader.fromEnv();
  // Reuse the cache only while the credentials are the same.
  if (!shared || shared.inner.instance !== reader.instance || shared.inner.key !== reader.key) {
    shared = { inner: reader, cached: new CachedSource(reader) };
  }
  return shared.cached;
}

/**
 * A filtered read, with a full read as the fallback when NCB rejects the filter or returns nothing.
 * Rows are always filtered again by the caller, so an ignored filter is still correct.
 */
export async function readFiltered(ncb: TableSource, table: TableName, filter: TableFilter, allowEmpty = false): Promise<Row[]> {
  try {
    const rows = await ncb.readTable(table, filter);
    if (rows.length > 0 || allowEmpty) return rows;
  } catch {
    // fall through to the full read
  }
  return ncb.readTable(table);
}

/**
 * scores_v8 is optional: a missing table or a failed read falls back to v7-only cards.
 * Lists need only the latest row per deal (about 1,400 rows instead of the full 8,000+ history).
 */
export async function readV8(ncb: TableSource, filter: TableFilter = { is_latest: "1" }): Promise<{ rows: Row[]; available: boolean }> {
  try {
    const rows = (await readFiltered(ncb, "scores_v8", filter)).map(projectScoreV8);
    return { rows, available: rows.length > 0 };
  } catch {
    return { rows: [], available: false };
  }
}
