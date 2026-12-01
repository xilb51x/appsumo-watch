// Offline tests for the passcode gate. No live NCB call and no live GitHub dispatch.

import assert from "node:assert/strict";
import { test } from "node:test";

import { handleAuth } from "../netlify/functions/auth.mts";
import {
  SESSION_COOKIE,
  SESSION_TTL_SECONDS,
  sessionToken,
} from "../netlify/functions/_shared/auth.mts";
import { handleDeal } from "../netlify/functions/deal.mts";
import { handleDeals } from "../netlify/functions/deals.mts";
import { handleEvents } from "../netlify/functions/events.mts";
import { handleInvestigate } from "../netlify/functions/investigate.mts";
import { handleOwned } from "../netlify/functions/owned.mts";
import { handleRuns } from "../netlify/functions/runs.mts";
import type { Row, TableName } from "../netlify/functions/_shared/shape.mts";

const PASSCODE = "pw-phase6-sentry-value";
const WRONG = "pw-phase6-wrong-value";
const ENV_NAMES = ["DASHBOARD_PASSCODE", "DASHBOARD_ALLOW_ANON"] as const;

class FakeSource {
  tables: Record<TableName, Row[]>;
  calls: TableName[] = [];

  constructor(tables: Partial<Record<TableName, Row[]>> = {}) {
    this.tables = {
      deals: [{ slug: "alpha-tool", name: "Alpha", browse_status: "current" }],
      deal_details: [],
      scores: [],
      price_history: [],
      events: [],
      owned_tools: [],
      runs: [],
      ...tables,
    };
  }

  async readTable(table: TableName): Promise<Row[]> {
    this.calls.push(table);
    return this.tables[table];
  }
}

class Store extends FakeSource {
  created: Row[] = [];

  async createEvent(fields: Row): Promise<void> {
    this.created.push(fields);
  }
}

async function withEnv(values: Record<string, string | undefined>, fn: () => Promise<void>): Promise<void> {
  const prev = new Map<string, string | undefined>();
  for (const name of ENV_NAMES) {
    prev.set(name, process.env[name]);
    const next = values[name];
    if (next === undefined) {
      delete process.env[name];
    } else {
      process.env[name] = next;
    }
  }
  try {
    await fn();
  } finally {
    for (const [name, value] of prev) {
      if (value === undefined) {
        delete process.env[name];
      } else {
        process.env[name] = value;
      }
    }
  }
}

async function read(res: Response): Promise<{ status: number; cache: string | null; cookie: string; body: string; json: Record<string, unknown> }> {
  const body = await res.text();
  return {
    status: res.status,
    cache: res.headers.get("cache-control"),
    cookie: res.headers.get("set-cookie") ?? "",
    body,
    json: body === "" ? {} : JSON.parse(body) as Record<string, unknown>,
  };
}

function request(path: string, method: string, cookie?: string, payload?: unknown): Request {
  const headers = new Headers();
  if (cookie) headers.set("cookie", cookie);
  if (payload !== undefined) headers.set("content-type", "application/json");
  return new Request("https://dashboard.example" + path, {
    method,
    headers,
    body: payload === undefined ? undefined : JSON.stringify(payload),
  });
}

function assertLockedCookie(cookie: string): void {
  assert.match(cookie, new RegExp(`${SESSION_COOKIE}=`));
  assert.match(cookie, /HttpOnly/);
  assert.match(cookie, /Secure/);
  assert.match(cookie, /SameSite=Strict/);
  assert.match(cookie, /Path=\//);
}

function tokenFrom(cookie: string): string {
  const first = cookie.split(";")[0] ?? "";
  const eq = first.indexOf("=");
  return first.slice(eq + 1);
}

const consoleMethods = ["log", "info", "warn", "error", "debug"] as const;

async function captureLogs(fn: () => Promise<void>): Promise<string> {
  const chunks: string[] = [];
  const prev = new Map<string, (...args: unknown[]) => void>();
  for (const name of consoleMethods) {
    prev.set(name, console[name]);
    console[name] = (...args: unknown[]) => {
      chunks.push(args.map((item) => String(item)).join(" "));
    };
  }
  try {
    await fn();
  } finally {
    for (const [name, value] of prev) {
      console[name] = value as never;
    }
  }
  return chunks.join("\n");
}

test("read APIs stay public when the passcode is unset, and auth still fails closed without the anon override", async () => {
  await withEnv({ DASHBOARD_PASSCODE: undefined, DASHBOARD_ALLOW_ANON: undefined }, async () => {
    const source = new FakeSource();
    const deals = await read(await handleDeals(request("/api/deals", "GET"), source));
    assert.equal(deals.status, 200);
    assert.equal(source.calls.includes("deals"), true);
    const auth = await read(await handleAuth(request("/api/auth", "GET")));
    assert.equal(auth.status, 503);
    assert.equal(auth.json.error, "dashboard passcode not configured");
    const posted = await read(await handleAuth(request("/api/auth", "POST", undefined, { passcode: PASSCODE })));
    assert.equal(posted.status, 503);
    assert.equal(posted.cookie, "");
    const investigate = await read(await handleInvestigate(request("/api/investigate", "POST", undefined, { slug: "alpha-tool" }), {
      env: {},
      store: new Store(),
      dispatch: async () => { throw new Error("should not dispatch"); },
    }));
    assert.equal(investigate.status, 503);
    assert.equal(investigate.json.error, "dashboard passcode not configured");
  });
  await withEnv({ DASHBOARD_PASSCODE: "", DASHBOARD_ALLOW_ANON: "false" }, async () => {
    const deals = await read(await handleDeals(request("/api/deals", "GET"), new FakeSource()));
    assert.equal(deals.status, 200);
    const investigate = await read(await handleInvestigate(request("/api/investigate", "POST", undefined, { slug: "alpha-tool" }), {
      env: {},
      store: new Store(),
      dispatch: async () => { throw new Error("should not dispatch"); },
    }));
    assert.equal(investigate.status, 503);
  });
  await withEnv({ DASHBOARD_PASSCODE: undefined, DASHBOARD_ALLOW_ANON: "true" }, async () => {
    const source = new FakeSource();
    const deals = await read(await handleDeals(request("/api/deals", "GET"), source));
    assert.equal(deals.status, 200);
    assert.equal(source.calls.includes("deals"), true);
    const auth = await read(await handleAuth(request("/api/auth", "GET")));
    assert.equal(auth.status, 200);
    assert.equal(auth.json.authenticated, true);
    assert.equal(auth.cache, "no-store");
  });
});

test("the wrong passcode is 401 and the right passcode sets a signed cookie", async () => {
  await withEnv({ DASHBOARD_PASSCODE: PASSCODE, DASHBOARD_ALLOW_ANON: undefined }, async () => {
    const logs = await captureLogs(async () => {
      const missing = await read(await handleAuth(request("/api/auth", "GET")));
      assert.equal(missing.status, 200);
      assert.equal(missing.json.authenticated, false);
      assert.equal(missing.cache, "no-store");
      assert.equal(missing.body.includes(PASSCODE), false);

      const wrong = await read(await handleAuth(request("/api/auth", "POST", undefined, { passcode: WRONG })));
      assert.equal(wrong.status, 401);
      assert.equal(wrong.json.error, "Authentication required");
      assert.equal(wrong.cookie, "");
      assert.equal(wrong.body.includes(WRONG), false);
      assert.equal(wrong.body.includes(PASSCODE), false);

      const junk = await read(await handleAuth(request("/api/auth", "POST", undefined, { passcode: PASSCODE, extra: true })));
      assert.equal(junk.status, 401);
      assert.equal(junk.body.includes(PASSCODE), false);

      const ok = await read(await handleAuth(request("/api/auth", "POST", undefined, { passcode: PASSCODE })));
      assert.equal(ok.status, 200);
      assert.equal(ok.json.authenticated, true);
      assert.equal(ok.cache, "no-store");
      assert.equal(ok.body.includes(PASSCODE), false);
      assertLockedCookie(ok.cookie);
      assert.match(ok.cookie, new RegExp(`Max-Age=${SESSION_TTL_SECONDS}`));
      const token = tokenFrom(ok.cookie);
      assert.equal(token.includes(PASSCODE), false);

      const authed = await read(await handleAuth(request("/api/auth", "GET", `${SESSION_COOKIE}=${token}`)));
      assert.equal(authed.json.authenticated, true);
    });
    assert.equal(logs.includes(PASSCODE), false);
    assert.equal(logs.includes(WRONG), false);
  });
});

test("read APIs are public without a cookie, and investigate still requires a valid session", async () => {
  await withEnv({ DASHBOARD_PASSCODE: PASSCODE, DASHBOARD_ALLOW_ANON: "true" }, async () => {
    const source = new FakeSource();
    const open = await read(await handleDeals(request("/api/deals", "GET"), source));
    assert.equal(open.status, 200);
    assert.equal(open.cache, "max-age=30");
    assert.equal(source.calls.includes("deals"), true);
    assert.equal(JSON.stringify(open.json).includes(PASSCODE), false);

    const now = Date.now();
    const token = sessionToken(PASSCODE, now);
    const cookie = `${SESSION_COOKIE}=${token}`;

    const handlers: Array<[string, (req: Request, source?: FakeSource) => Promise<Response>, string]> = [
      ["deal", (req, src) => handleDeal(req, src), "/api/deal/alpha-tool"],
      ["events", (req, src) => handleEvents(req, src), "/api/events"],
      ["owned", (req, src) => handleOwned(req, src), "/api/owned"],
      ["runs", (req, src) => handleRuns(req, src), "/api/runs"],
    ];
    for (const [name, fn, path] of handlers) {
      const allowed = await read(await fn(request(path, "GET"), new FakeSource()));
      assert.equal(allowed.status, 200, name);
      assert.equal(JSON.stringify(allowed.json).includes(PASSCODE), false, name);
    }

    const store = new Store();
    let dispatched = 0;
    const investigateDenied = await read(await handleInvestigate(request("/api/investigate", "POST", undefined, { slug: "alpha-tool" }), {
      env: {
        NCB_INSTANCE: "unit_instance",
        NCB_READ_KEY: "unit-test-read-key-value",
        GH_DISPATCH_TOKEN: "unit-test-dispatch-token-value",
        GH_REPO: "example/appsumo-watch",
      },
      store,
      now: () => new Date(now),
      dispatch: async () => { dispatched += 1; },
    }));
    assert.equal(investigateDenied.status, 401);
    assert.equal(dispatched, 0);
    assert.equal(store.created.length, 0);

    const investigateOk = await read(await handleInvestigate(request("/api/investigate", "POST", cookie, { slug: "alpha-tool" }), {
      env: {
        NCB_INSTANCE: "unit_instance",
        NCB_READ_KEY: "unit-test-read-key-value",
        GH_DISPATCH_TOKEN: "unit-test-dispatch-token-value",
        GH_REPO: "example/appsumo-watch",
      },
      store,
      now: () => new Date(now),
      dispatch: async () => { dispatched += 1; },
      requestId: () => "req-auth",
    }));
    assert.equal(investigateOk.status, 202);
    assert.equal(dispatched, 1);
    assert.equal(store.created.length, 1);
    assert.equal(investigateOk.body.includes(PASSCODE), false);

    const flipped = token.slice(0, -1) + (token.endsWith("a") ? "b" : "a");
    const tampered = await read(await handleInvestigate(request("/api/investigate", "POST", `${SESSION_COOKIE}=${flipped}`, { slug: "alpha-tool" }), {
      env: { NCB_INSTANCE: "unit_instance", NCB_READ_KEY: "unit-test-read-key-value", GH_DISPATCH_TOKEN: "unit-test-dispatch-token-value", GH_REPO: "example/appsumo-watch" },
      store: new Store(),
      dispatch: async () => { throw new Error("should not dispatch"); },
    }));
    assert.equal(tampered.status, 401);

    const other = sessionToken(WRONG, now);
    const resigned = await read(await handleInvestigate(request("/api/investigate", "POST", `${SESSION_COOKIE}=${other}`, { slug: "alpha-tool" }), {
      env: { NCB_INSTANCE: "unit_instance", NCB_READ_KEY: "unit-test-read-key-value", GH_DISPATCH_TOKEN: "unit-test-dispatch-token-value", GH_REPO: "example/appsumo-watch" },
      store: new Store(),
      dispatch: async () => { throw new Error("should not dispatch"); },
    }));
    assert.equal(resigned.status, 401);

    const expired = sessionToken(PASSCODE, now - (SESSION_TTL_SECONDS + 60) * 1000);
    const stale = await read(await handleInvestigate(request("/api/investigate", "POST", `${SESSION_COOKIE}=${expired}`, { slug: "alpha-tool" }), {
      env: { NCB_INSTANCE: "unit_instance", NCB_READ_KEY: "unit-test-read-key-value", GH_DISPATCH_TOKEN: "unit-test-dispatch-token-value", GH_REPO: "example/appsumo-watch" },
      store: new Store(),
      dispatch: async () => { throw new Error("should not dispatch"); },
    }));
    assert.equal(stale.status, 401);

    const stillPublic = await read(await handleDeals(request("/api/deals", "GET", `${SESSION_COOKIE}=${flipped}`), new FakeSource()));
    assert.equal(stillPublic.status, 200);
  });
});

test("logout clears the cookie; reads stay public and investigate stays gated", async () => {
  await withEnv({ DASHBOARD_PASSCODE: PASSCODE, DASHBOARD_ALLOW_ANON: undefined }, async () => {
    const logs = await captureLogs(async () => {
      const signed = await read(await handleAuth(request("/api/auth", "POST", undefined, { passcode: PASSCODE })));
      const token = tokenFrom(signed.cookie);
      const goodbye = await read(await handleAuth(request("/api/auth", "DELETE", `${SESSION_COOKIE}=${token}`)));
      assert.equal(goodbye.status, 200);
      assert.equal(goodbye.json.authenticated, false);
      assert.equal(goodbye.cache, "no-store");
      assertLockedCookie(goodbye.cookie);
      assert.match(goodbye.cookie, /Max-Age=0/);
      assert.equal(tokenFrom(goodbye.cookie), "");
      assert.equal(goodbye.body.includes(PASSCODE), false);

      const after = await read(await handleDeals(request("/api/deals", "GET"), new FakeSource()));
      assert.equal(after.status, 200);
      const still = await read(await handleAuth(request("/api/auth", "GET")));
      assert.equal(still.json.authenticated, false);
      const investigate = await read(await handleInvestigate(request("/api/investigate", "POST", undefined, { slug: "alpha-tool" }), {
        env: { NCB_INSTANCE: "unit_instance", NCB_READ_KEY: "unit-test-read-key-value", GH_DISPATCH_TOKEN: "unit-test-dispatch-token-value", GH_REPO: "example/appsumo-watch" },
        store: new Store(),
        dispatch: async () => { throw new Error("should not dispatch"); },
      }));
      assert.equal(investigate.status, 401);
    });
    assert.equal(logs.includes(PASSCODE), false);
  });
});
