// Offline tests for POST /api/investigate and the investigate workflow file.
// Fetch is mocked. No live NCB call and no live GitHub dispatch.

import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

import { handleInvestigate, dispatchGithub, assertGithubDispatchUrl, githubDispatchUrl, rateLimit, DAY_CAP } from "../netlify/functions/investigate.mts";
import { assertNcbCreateEventUrl, assertNcbUrl } from "../netlify/functions/_shared/ncb.mts";
import { HttpError } from "../netlify/functions/_shared/http.mts";
import type { Row, TableName } from "../netlify/functions/_shared/shape.mts";

delete process.env.DASHBOARD_PASSCODE;
process.env.DASHBOARD_ALLOW_ANON = "true";

const TOKEN = "unit-test-dispatch-token-value";
const KEY = "unit-test-read-key-value";
const INSTANCE = "unit_instance";
const REPO = "example/appsumo-watch";
const NOW = new Date("2026-12-01T18:00:00Z");

const ENV_NAMES = ["NCB_INSTANCE", "NCB_READ_KEY", "NCB_SECRET_KEY", "GH_DISPATCH_TOKEN", "GH_REPO"] as const;

function env(extra: Record<string, string | undefined> = {}): NodeJS.ProcessEnv {
  return {
    NCB_INSTANCE: INSTANCE,
    NCB_READ_KEY: KEY,
    GH_DISPATCH_TOKEN: TOKEN,
    GH_REPO: REPO,
    ...extra,
  };
}

class Store {
  deals: Row[];
  events: Row[];
  created: Row[] = [];
  tables: TableName[] = [];

  constructor(deals: Row[], events: Row[]) {
    this.deals = deals;
    this.events = events;
  }

  async readTable(table: TableName): Promise<Row[]> {
    this.tables.push(table);
    if (table === "deals") return this.deals;
    if (table === "events") return this.events;
    return [];
  }

  async createEvent(fields: Row): Promise<void> {
    this.created.push(fields);
  }
}

function post(body: unknown): Request {
  return new Request("https://dashboard.example/api/investigate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
}

async function read(res: Response): Promise<{ status: number; body: string; json: Record<string, unknown>; retry: string | null }> {
  const body = await res.text();
  return {
    status: res.status,
    body,
    json: body === "" ? {} : JSON.parse(body) as Record<string, unknown>,
    retry: res.headers.get("retry-after"),
  };
}

function assertNoSecrets(text: string): void {
  assert.equal(text.includes(TOKEN), false);
  assert.equal(text.includes(KEY), false);
  assert.equal(text.includes(INSTANCE), false);
  assert.equal(/Bearer\s+(?!\[redacted\])\S+/.test(text), false);
}

test("slug validation rejects shell metacharacters before any store call", async () => {
  const store = new Store([{ slug: "alpha-tool" }], []);
  for (const slug of ["Alpha", "alpha_tool", "alpha tool", "alpha;rm", "$(id)", "../alpha", "a".repeat(81), ""]) {
    const res = await read(await handleInvestigate(post({ slug }), { env: {}, store, now: () => NOW }));
    assert.equal(res.status, 400, slug);
    assert.equal(res.json.error, "Invalid slug");
  }
  const missing = await read(await handleInvestigate(post({}), { env: {}, store, now: () => NOW }));
  assert.equal(missing.status, 400);
  const weird = await read(await handleInvestigate(post({ slug: "alpha-tool", extra: true }), { env: env(), store, now: () => NOW, dispatch: async () => {}, requestId: () => "req-1" }));
  assert.equal(weird.status, 202);
  assert.equal(store.tables.includes("deals"), true);
  const badOnly = new Store([{ slug: "alpha-tool" }], []);
  await handleInvestigate(post({ slug: "alpha;rm" }), { env: {}, store: badOnly, now: () => NOW });
  assert.deepEqual(badOnly.tables, []);
  assert.deepEqual(badOnly.created, []);
});

test("an unknown slug is 404 and does not write or dispatch", async () => {
  const store = new Store([{ slug: "other-tool" }], []);
  let dispatched = 0;
  const res = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store,
    now: () => NOW,
    dispatch: async () => { dispatched += 1; },
  }));
  assert.equal(res.status, 404);
  assert.equal(res.json.error, "Deal not found");
  assert.deepEqual(store.created, []);
  assert.equal(dispatched, 0);
});

test("one investigate per slug per 10 minutes and 20 in 24 hours", async () => {
  const recent = new Store(
    [{ slug: "alpha-tool" }],
    [{ slug: "alpha-tool", kind: "investigate_requested", at: "2026-12-01T17:55:00Z" }],
  );
  const limited = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store: recent,
    now: () => NOW,
    dispatch: async () => { throw new Error("should not dispatch"); },
  }));
  assert.equal(limited.status, 429);
  assert.equal(limited.json.scope, "slug");
  assert.equal(limited.json.retry_after_seconds, 300);
  assert.equal(limited.retry, "300");
  assert.match(String(limited.json.error), /10 minutes/);
  assert.deepEqual(recent.created, []);

  const aged = new Store(
    [{ slug: "alpha-tool" }],
    [{ slug: "alpha-tool", kind: "investigate_requested", at: "2026-12-01T17:50:00Z" }, { slug: "alpha-tool", kind: "price_change", at: "2026-12-01T17:59:00Z" }],
  );
  const ok = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store: aged,
    now: () => NOW,
    dispatch: async () => {},
    requestId: () => "req-aged",
  }));
  assert.equal(ok.status, 202);
  assert.equal(aged.created.length, 1);

  const dayEvents: Row[] = [];
  for (let i = 0; i < DAY_CAP; i += 1) {
    dayEvents.push({ slug: "other-" + i, kind: "investigate_requested", at: "2026-12-01T12:00:00Z" });
  }
  const capped = new Store([{ slug: "alpha-tool" }, ...dayEvents.map((row) => ({ slug: row.slug }))], dayEvents);
  const day = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store: capped,
    now: () => NOW,
    dispatch: async () => { throw new Error("should not dispatch"); },
  }));
  assert.equal(day.status, 429);
  assert.equal(day.json.scope, "day");
  assert.match(String(day.json.error), /20 requests/);
  assert.equal(typeof day.json.retry_after_seconds, "number");
  assert.ok((day.json.retry_after_seconds as number) > 0);
  assert.deepEqual(capped.created, []);

  dayEvents.pop();
  const under = new Store([{ slug: "alpha-tool" }], dayEvents);
  const allowed = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store: under,
    now: () => NOW,
    dispatch: async () => {},
    requestId: () => "req-19",
  }));
  assert.equal(allowed.status, 202);
  assert.equal(rateLimit(dayEvents, "alpha-tool", NOW.getTime()), null);
});

test("missing dispatch or NCB configuration fails closed", async () => {
  const store = new Store([{ slug: "alpha-tool" }], []);
  const cases: Array<Record<string, string | undefined>> = [
    { NCB_INSTANCE: undefined, NCB_READ_KEY: undefined, NCB_SECRET_KEY: undefined },
    { GH_DISPATCH_TOKEN: undefined },
    { GH_DISPATCH_TOKEN: "" },
    { GH_REPO: undefined },
    { GH_REPO: "https://evil.example/repo" },
    { GH_REPO: "owner/name;rm" },
  ];
  for (const extra of cases) {
    const res = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
      env: env(extra),
      store,
      now: () => NOW,
      dispatch: async () => { throw new Error("should not dispatch"); },
    }));
    assert.equal(res.status, 503, JSON.stringify(extra));
    assert.equal(typeof res.json.error, "string");
    assertNoSecrets(res.body);
  }
  assert.deepEqual(store.tables, []);
  assert.deepEqual(store.created, []);
  const get = await read(await handleInvestigate(new Request("https://dashboard.example/api/investigate"), { env: env(), store }));
  assert.equal(get.status, 405);
  assert.equal(get.retry, null);
});

test("a known slug writes investigate_requested and dispatches that slug on main", async () => {
  const store = new Store([{ slug: "alpha-tool" }], []);
  const dispatched: Array<{ repo: string; slug: string; token: string }> = [];
  const res = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store,
    now: () => NOW,
    requestId: () => "req-test-1",
    dispatch: async (input) => { dispatched.push(input); },
  }));
  assert.equal(res.status, 202);
  assert.equal(res.json.ok, true);
  assert.equal(res.json.status, "queued");
  assert.equal(res.json.slug, "alpha-tool");
  assert.equal(store.created.length, 1);
  assert.equal(store.created[0].kind, "investigate_requested");
  assert.equal(store.created[0].slug, "alpha-tool");
  assert.equal(store.created[0].field, "request");
  assert.equal(store.created[0].new_value, "queued");
  assert.equal(store.created[0].run_id, "req-test-1");
  assert.equal(store.created[0].at, "2026-12-01T18:00:00Z");
  assert.equal(dispatched.length, 1);
  assert.equal(dispatched[0].repo, REPO);
  assert.equal(dispatched[0].slug, "alpha-tool");
  assert.equal(dispatched[0].token, TOKEN);
  assertNoSecrets(res.body);

  let seen: { url: string; method: string; redirect: string; body: string; auth: string } | null = null;
  const fetchImpl = (async (url: string, init?: RequestInit) => {
    const headers = new Headers(init?.headers);
    seen = {
      url: String(url),
      method: String(init?.method),
      redirect: String(init?.redirect),
      body: String(init?.body),
      auth: headers.get("authorization") || "",
    };
    return new Response(null, { status: 204 });
  }) as typeof fetch;
  await dispatchGithub({ repo: REPO, slug: "alpha-tool", token: TOKEN }, fetchImpl);
  assert.ok(seen);
  assert.equal(seen.url, githubDispatchUrl(REPO));
  assert.equal(seen.method, "POST");
  assert.equal(seen.redirect, "manual");
  assert.deepEqual(JSON.parse(seen.body), { ref: "main", inputs: { slug: "alpha-tool" } });
  assert.equal(seen.auth, "Bearer " + TOKEN);
});

test("tokens are redacted from GitHub and NCB failures and other hosts are refused", async () => {
  const leaking = new Store([{ slug: "alpha-tool" }], []);
  leaking.createEvent = async () => {
    throw new HttpError(502, "NCB /create/events failed: HTTP 500 " + KEY + " " + INSTANCE + " Bearer " + TOKEN);
  };
  const writeFail = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store: leaking,
    now: () => NOW,
    dispatch: async () => { throw new Error("should not dispatch"); },
  }));
  assert.equal(writeFail.status, 502);
  assertNoSecrets(writeFail.body);
  assert.match(writeFail.body, /\[redacted\]/);

  const store = new Store([{ slug: "alpha-tool" }], []);
  const dispatchFail = await read(await handleInvestigate(post({ slug: "alpha-tool" }), {
    env: env(),
    store,
    now: () => NOW,
    requestId: () => "req-redact",
    dispatch: async () => {
      throw new HttpError(502, "GitHub dispatch failed: HTTP 401 " + TOKEN + " Bearer " + TOKEN);
    },
  }));
  assert.equal(dispatchFail.status, 502);
  assert.equal(store.created.length, 1);
  assertNoSecrets(dispatchFail.body);

  await assert.rejects(
    dispatchGithub({ repo: REPO, slug: "alpha-tool", token: TOKEN }, (async () => new Response("denied " + TOKEN, { status: 500 })) as typeof fetch),
    (err: unknown) => {
      assert.ok(err instanceof HttpError);
      assertNoSecrets(err.message);
      assert.match(err.message, /\[redacted\]/);
      return true;
    },
  );
  await assert.rejects(
    dispatchGithub({ repo: REPO, slug: "alpha-tool", token: TOKEN }, (async () => new Response("go", { status: 302, headers: { Location: "https://evil.example/steal" } })) as typeof fetch),
    (err: unknown) => {
      assert.ok(err instanceof HttpError);
      assert.equal(err.message, "GitHub dispatch failed: redirect refused");
      return true;
    },
  );

  assert.throws(() => assertGithubDispatchUrl("https://evil.example/repos/a/b/actions/workflows/investigate.yml/dispatches"), HttpError);
  assert.throws(() => assertGithubDispatchUrl("http://api.github.com/repos/a/b/actions/workflows/investigate.yml/dispatches"), HttpError);
  assert.throws(() => assertGithubDispatchUrl("https://api.github.com/repos/a/b/actions/workflows/other.yml/dispatches"), HttpError);
  assert.equal(
    assertGithubDispatchUrl(githubDispatchUrl(REPO)).hostname,
    "api.github.com",
  );
  assert.throws(() => assertNcbCreateEventUrl("https://api.github.com/create/events"), HttpError);
  assert.throws(() => assertNcbCreateEventUrl("https://api.nocodebackend.com/create/deals?Instance=x"), HttpError);
  assert.throws(() => assertNcbUrl("https://api.nocodebackend.com/create/events"), HttpError);
  assert.equal(assertNcbCreateEventUrl("https://api.nocodebackend.com/create/events?Instance=unit_instance").pathname, "/create/events");
});

test("investigate.yml validates the slug from env and does not push", () => {
  const yaml = readFileSync(new URL("../../.github/workflows/investigate.yml", import.meta.url), "utf8");
  assert.match(yaml, /workflow_dispatch:/);
  assert.match(yaml, /INVESTIGATE_SLUG:\s*\$\{\{\s*inputs\.slug\s*\}\}/);
  assert.match(yaml, /APPSUMO_INVESTIGATE_ENABLED/);
  assert.match(yaml, /!= "true"/);
  assert.match(yaml, /contents:\s*read/);
  assert.equal(yaml.includes("contents: write"), false);
  assert.match(yaml, /APPSUMO_NCB_WRITE/);
  assert.match(yaml, /investigate_run\.sh/);
  const runner = readFileSync(new URL("../../pipeline/investigate_run.sh", import.meta.url), "utf8");
  assert.match(runner, /--trigger investigate/);
  assert.match(runner, /run_v7\.py/);
  assert.match(runner, /fetch_one_deal\.py/);
  const runnerCode = runner.split("\n").filter((line) => !line.trim().startsWith("#")).join("\n");
  assert.equal(runnerCode.includes("git push"), false);
  assert.match(yaml, /git fetch origin appsumo-data/);
  const yamlCode = yaml.split("\n").filter((line) => !line.trim().startsWith("#")).join("\n");
  assert.equal(yamlCode.includes("git push"), false);
  assert.equal(/notte|browseract/i.test(yaml), false);
  const scripts = yaml.split(/\n\s+run:\s*/).slice(1).map((chunk) => chunk.split(/\n\s+- name:/)[0]);
  assert.ok(scripts.length >= 2);
  for (const script of scripts) {
    assert.equal(script.includes("inputs.slug"), false, script);
    assert.equal(script.includes("github.event.inputs"), false);
  }
  assert.ok(scripts.some((script) => script.includes("INVESTIGATE_SLUG")));
  const ci = readFileSync(new URL("../../.github/workflows/dashboard-ci.yml", import.meta.url), "utf8");
  assert.match(ci, /deals deal events owned runs investigate/);
  assert.match(ci, /functions\/\$\{f\}\.mts/);
});
