// GET/POST/DELETE /api/auth
// POST checks the submitted passcode with timingSafeEqual and sets an
// HMAC-signed session cookie. The passcode is never logged and never echoed.

import {
  anonOverride,
  clearSessionCookieHeader,
  configuredPasscode,
  passcodeEqual,
  readCookie,
  SESSION_COOKIE,
  sessionCookieHeader,
  sessionToken,
  sessionValid,
  notConfigured,
  unauthorized,
} from "./_shared/auth.mts";
import { json } from "./_shared/http.mts";

const MAX_BODY = 4096;
const MAX_PASSCODE = 200;

function withCookie(res: Response, cookie: string): Response {
  res.headers.append("Set-Cookie", cookie);
  return res;
}

function methodNotAllowed(): Response {
  const res = json(405, { error: "Method not allowed" }, "none");
  res.headers.set("Allow", "GET, POST, DELETE");
  return res;
}

async function readPasscode(req: Request): Promise<string | null> {
  const raw = await req.text();
  if (raw.length === 0 || raw.length > MAX_BODY) {
    return null;
  }
  let parsed: unknown;
  try {
    parsed = JSON.parse(raw);
  } catch {
    return null;
  }
  if (parsed == null || typeof parsed !== "object" || Array.isArray(parsed)) {
    return null;
  }
  const body = parsed as Record<string, unknown>;
  const keys = Object.keys(body);
  if (keys.length !== 1 || keys[0] !== "passcode") {
    return null;
  }
  const submitted = body.passcode;
  if (typeof submitted !== "string" || submitted.length === 0 || submitted.length > MAX_PASSCODE) {
    return null;
  }
  return submitted;
}

export async function handleAuth(req: Request, env: NodeJS.ProcessEnv = process.env, nowMs: number = Date.now()): Promise<Response> {
  const passcode = configuredPasscode(env);
  if (req.method === "GET") {
    if (passcode == null) {
      if (anonOverride(env)) {
        return json(200, { authenticated: true }, "none");
      }
      return notConfigured();
    }
    const token = readCookie(req.headers.get("cookie"), SESSION_COOKIE);
    return json(200, { authenticated: sessionValid(token, passcode, nowMs) }, "none");
  }
  if (req.method === "DELETE") {
    if (passcode == null && !anonOverride(env)) {
      return notConfigured();
    }
    return withCookie(json(200, { authenticated: false }, "none"), clearSessionCookieHeader());
  }
  if (req.method !== "POST") {
    return methodNotAllowed();
  }
  if (passcode == null) {
    return notConfigured();
  }
  const submitted = await readPasscode(req);
  if (submitted == null || !passcodeEqual(submitted, passcode)) {
    return unauthorized();
  }
  return withCookie(json(200, { authenticated: true }, "none"), sessionCookieHeader(sessionToken(passcode, nowMs)));
}

export default async function handler(req: Request): Promise<Response> {
  return handleAuth(req, process.env);
}

export const config = {
  path: "/api/auth",
};
