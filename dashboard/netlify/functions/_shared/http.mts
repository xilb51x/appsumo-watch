// JSON responses and query-string checks for the read API. No secrets.

export class HttpError extends Error {
  status: number;

  constructor(status: number, message: string) {
    super(message);
    this.name = "HttpError";
    this.status = status;
  }
}

export function json(status: number, body: unknown, cache: "read" | "none"): Response {
  const headers = new Headers({
    "Content-Type": "application/json; charset=utf-8",
    "Cache-Control": cache === "read" ? "max-age=30" : "no-store",
    "X-Content-Type-Options": "nosniff",
  });
  return new Response(JSON.stringify(body), { status, headers });
}

export function methodNotAllowed(): Response {
  const res = json(405, { error: "Method not allowed" }, "none");
  res.headers.set("Allow", "GET");
  return res;
}

const NAME_RE = /^[a-z0-9_]{1,40}$/;

export type QueryField =
  | { name: string; kind: "int"; min: number; max: number; default: number }
  | { name: string; kind: "enum"; values: readonly string[] }
  | { name: string; kind: "string"; max: number }
  | { name: string; kind: "bool" };

export type QueryValue = number | string | boolean | undefined;

function bad(name: string): HttpError {
  const label = NAME_RE.test(name) ? name : "query";
  return new HttpError(400, `Invalid query parameter: ${label}`);
}

function readOne(params: URLSearchParams, name: string): string | undefined {
  const all = params.getAll(name);
  if (all.length > 1) {
    throw bad(name);
  }
  return all.length === 0 ? undefined : all[0];
}

export function parseQuery(url: URL, fields: readonly QueryField[]): Record<string, QueryValue> {
  const allowed = new Set(fields.map((field) => field.name));
  for (const key of url.searchParams.keys()) {
    if (!allowed.has(key)) {
      throw new HttpError(400, NAME_RE.test(key) ? `Unknown query parameter: ${key}` : "Unknown query parameter");
    }
  }
  const out: Record<string, QueryValue> = {};
  for (const field of fields) {
    const raw = readOne(url.searchParams, field.name);
    if (raw === undefined || raw.trim() === "") {
      if (field.kind === "int") {
        out[field.name] = field.default;
      }
      continue;
    }
    if (/[\u0000-\u001f\u007f]/.test(raw)) {
      throw bad(field.name);
    }
    if (field.kind === "int") {
      if (!/^(0|[1-9][0-9]*)$/.test(raw)) {
        throw bad(field.name);
      }
      const n = Number(raw);
      if (!Number.isSafeInteger(n) || n < field.min || n > field.max) {
        throw bad(field.name);
      }
      out[field.name] = n;
      continue;
    }
    if (field.kind === "bool") {
      if (raw !== "0" && raw !== "1" && raw !== "true" && raw !== "false") {
        throw bad(field.name);
      }
      out[field.name] = raw === "1" || raw === "true";
      continue;
    }
    if (field.kind === "enum") {
      if (!field.values.includes(raw)) {
        throw bad(field.name);
      }
      out[field.name] = raw;
      continue;
    }
    const text = raw.trim();
    if (text.length > field.max) {
      throw bad(field.name);
    }
    out[field.name] = text;
  }
  return out;
}

export function requireGet(req: Request): URL {
  if (req.method !== "GET") {
    throw new HttpError(405, "Method not allowed");
  }
  return new URL(req.url);
}

export function errorResponse(err: unknown): Response {
  if (err instanceof HttpError) {
    if (err.status === 405) {
      return methodNotAllowed();
    }
    return json(err.status, { error: err.message }, "none");
  }
  return json(502, { error: "NCB request failed" }, "none");
}
