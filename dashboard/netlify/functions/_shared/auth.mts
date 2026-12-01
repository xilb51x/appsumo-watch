// Passcode gate for the dashboard API.
// DASHBOARD_PASSCODE is read from the process environment at request time.
// It is never hardcoded, never written to a log, and never copied into a response.
// A valid session is an HMAC-SHA256 cookie. Comparisons use crypto.timingSafeEqual.

import { createHash, createHmac, timingSafeEqual } from "node:crypto";

import { json } from "./http.mts";

export const SESSION_COOKIE = "aw_session";
export const SESSION_TTL_SECONDS = 12 * 60 * 60;

const TOKEN_RE = /^v1\.(\d{1,12})\.([A-Za-z0-9_-]{43})$/;

export function configuredPasscode(env: NodeJS.ProcessEnv): string | null {
  const value = env.DASHBOARD_PASSCODE;
  if (typeof value !== "string" || value.length === 0) {
    return null;
  }
  return value;
}

export function anonOverride(env: NodeJS.ProcessEnv): boolean {
  return env.DASHBOARD_ALLOW_ANON === "true";
}

export function passcodeEqual(submitted: string, expected: string): boolean {
  const left = createHash("sha256").update(submitted, "utf8").digest();
  const right = createHash("sha256").update(expected, "utf8").digest();
  return timingSafeEqual(left, right);
}

function macEqual(expected: Buffer, actual: Buffer): boolean {
  if (expected.length !== actual.length) {
    return false;
  }
  return timingSafeEqual(expected, actual);
}

function sign(payload: string, passcode: string): string {
  return createHmac("sha256", passcode).update(payload, "utf8").digest("base64url");
}

export function sessionToken(passcode: string, nowMs: number = Date.now()): string {
  const exp = Math.floor(nowMs / 1000) + SESSION_TTL_SECONDS;
  const payload = `v1.${exp}`;
  return `${payload}.${sign(payload, passcode)}`;
}

export function sessionCookieHeader(token: string): string {
  return `${SESSION_COOKIE}=${token}; HttpOnly; Secure; SameSite=Strict; Path=/; Max-Age=${SESSION_TTL_SECONDS}`;
}

export function clearSessionCookieHeader(): string {
  return `${SESSION_COOKIE}=; HttpOnly; Secure; SameSite=Strict; Path=/; Max-Age=0`;
}

export function readCookie(header: string | null, name: string): string | null {
  if (header == null || header === "") {
    return null;
  }
  let found: string | null = null;
  for (const part of header.split(";")) {
    const trimmed = part.trim();
    const eq = trimmed.indexOf("=");
    if (eq <= 0) {
      continue;
    }
    if (trimmed.slice(0, eq) === name) {
      found = trimmed.slice(eq + 1);
    }
  }
  return found;
}

export function sessionValid(token: string | null, passcode: string, nowMs: number = Date.now()): boolean {
  if (token == null || token.length > 200) {
    return false;
  }
  const match = TOKEN_RE.exec(token);
  if (match == null) {
    return false;
  }
  const exp = Number(match[1]);
  if (!Number.isSafeInteger(exp) || exp * 1000 <= nowMs) {
    return false;
  }
  const payload = `v1.${match[1]}`;
  const expected = Buffer.from(sign(payload, passcode));
  let actual: Buffer;
  try {
    actual = Buffer.from(match[2]);
  } catch {
    return false;
  }
  return macEqual(expected, actual);
}

export function notConfigured(): Response {
  return json(503, { error: "dashboard passcode not configured" }, "none");
}

export function unauthorized(): Response {
  return json(401, { error: "Authentication required" }, "none");
}

export function accessGate(req: Request, env: NodeJS.ProcessEnv = process.env, nowMs: number = Date.now()): Response | null {
  const passcode = configuredPasscode(env);
  if (passcode == null) {
    if (anonOverride(env)) {
      return null;
    }
    return notConfigured();
  }
  const token = readCookie(req.headers.get("cookie"), SESSION_COOKIE);
  if (!sessionValid(token, passcode, nowMs)) {
    return unauthorized();
  }
  return null;
}
