// Offline tests for the read API. Fetch is mocked. No live NCB calls.

import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

import { handleDeal } from "../netlify/functions/deal.mts";
import { handleDeals } from "../netlify/functions/deals.mts";
import { handleEvents } from "../netlify/functions/events.mts";
import { handleOwned } from "../netlify/functions/owned.mts";
import { handleRuns } from "../netlify/functions/runs.mts";
import { assertNcbUrl, NcbReader } from "../netlify/functions/_shared/ncb.mts";
import { HttpError } from "../netlify/functions/_shared/http.mts";
import type { Row, TableName } from "../netlify/functions/_shared/shape.mts";

delete process.env.DASHBOARD_PASSCODE;
process.env.DASHBOARD_ALLOW_ANON = "true";

const READ_KEY = "unit-test-read-key-value";
const WRITE_KEY = "unit-test-write-key-val";
const INSTANCE = "unit_instance";
const ENV_NAMES = ["NCB_INSTANCE", "NCB_READ_KEY", "NCB_SECRET_KEY"] as const;

class FakeSource {
  tables: Record<TableName, Row[]>;
  calls: TableName[] = [];

  constructor(tables: Partial<Record<TableName, Row[]>>) {
    this.tables = {
      deals: [],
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
    const rows = this.tables[table];
    if (rows == null) {
      throw new HttpError(502, "unknown table");
    }
    return rows;
  }
}

function get(path: string): Request {
  return new Request("https://dashboard.example" + path);
}

async function read(res: Response): Promise<{ status: number; cache: string | null; allow: string | null; body: string; json: Record<string, unknown> }> {
  const body = await res.text();
  return {
    status: res.status,
    cache: res.headers.get("cache-control"),
    allow: res.headers.get("allow"),
    body,
    json: body === "" ? {} : JSON.parse(body) as Record<string, unknown>,
  };
}

function assertNoSecrets(text: string): void {
  assert.equal(text.includes(READ_KEY), false);
  assert.equal(text.includes(WRITE_KEY), false);
  assert.equal(text.includes(INSTANCE), false);
  assert.equal(/Bearer\s+(?!\[redacted\])\S+/.test(text), false);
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

const sampleDeals: Row[] = [
  { id: 1, slug: "alpha-tool", name: "Alpha Tool", browse_status: "current", price: "59", deadline_iso: "2026-12-20T00:00:00Z", deadline_et: "Dec 19", url: "https://appsumo.com/products/alpha-tool/" },
  { id: 2, slug: "beta-radar", name: "Beta Radar", browse_status: "gone", price: 29, deadline_iso: "2026-12-05T00:00:00Z", url: "https://appsumo.com/products/beta-radar/" },
  { id: 3, slug: "gamma-watch", name: "Gamma", browse_status: "current", price: 49, deadline_iso: null, url: "https://appsumo.com/products/gamma-watch/" },
  { id: 4, slug: "delta-buy", name: "Delta Buy", browse_status: "current", price: 69, deadline_iso: "2026-12-01T00:00:00Z", url: "https://appsumo.com/products/delta-buy/" },
];

const sampleScores: Row[] = [
  { id: 10, slug: "alpha-tool", v7_verdict: "Watch", v7_score: "70.5", v7_grade: "Watch", rank_v7: 4, is_latest: true, scored_at: "2026-12-01T11:00:00Z", run_id: "r1", model: "v7" },
  { id: 11, slug: "alpha-tool", v7_verdict: "Skip", v7_score: 10, is_latest: false, scored_at: "2026-11-01T11:00:00Z", run_id: "r0", model: "v7" },
  { id: 12, slug: "beta-radar", v7_verdict: "Watch", v7_score: 65, rank_v7: 8, is_latest: 1, scored_at: "2026-12-01T11:00:00Z", run_id: "r1", model: "v7" },
  { id: 13, slug: "gamma-watch", v7_verdict: "Watch", v7_score: 59.9, rank_v7: 20, is_latest: "true", scored_at: "2026-12-01T11:00:00Z", run_id: "r1", model: "v7" },
  { id: 14, slug: "delta-buy", v7_verdict: "Buy", v7_score: 88, rank_v7: 1, is_latest: true, scored_at: "2026-12-01T11:00:00Z", run_id: "r1", model: "v7" },
];

function catalog(): FakeSource {
  return new FakeSource({ deals: sampleDeals, scores: sampleScores });
}

test("deals paginates, filters, sorts, and sets a 30s cache", async () => {
  const source = catalog();
  const page = await read(await handleDeals(get("/api/deals?page=1&limit=2&sort=score"), source));
  assert.equal(page.status, 200);
  assert.equal(page.cache, "max-age=30");
  assert.equal(page.json.total, 4);
  const deals = page.json.deals as Row[];
  assert.equal(deals.length, 2);
  assert.equal(deals[0].slug, "delta-buy");
  assert.equal(deals[1].slug, "alpha-tool");
  assert.equal((deals[1].latest_score as Row).v7_score, 70.5);
  assert.equal(deals[0].id, undefined);
  const page2 = await read(await handleDeals(get("/api/deals?page=2&limit=2&sort=score"), source));
  assert.deepEqual((page2.json.deals as Row[]).map((row) => row.slug), ["beta-radar", "gamma-watch"]);
  assertNoSecrets(page.body + page2.body);

  const watch = await read(await handleDeals(get("/api/deals?watch60=1"), source));
  assert.equal(watch.json.total, 2);
  assert.deepEqual((watch.json.deals as Row[]).map((row) => row.slug), ["alpha-tool", "beta-radar"]);
  assert.equal(watch.cache, "max-age=30");

  const verdict = await read(await handleDeals(get("/api/deals?verdict=Buy&min_score=80"), source));
  assert.deepEqual((verdict.json.deals as Row[]).map((row) => row.slug), ["delta-buy"]);

  const gone = await read(await handleDeals(get("/api/deals?status=gone"), source));
  assert.deepEqual((gone.json.deals as Row[]).map((row) => row.slug), ["beta-radar"]);
  const goneFlag = await read(await handleDeals(get("/api/deals?gone=1"), source));
  assert.deepEqual((goneFlag.json.deals as Row[]).map((row) => row.slug), ["beta-radar"]);

  const search = await read(await handleDeals(get("/api/deals?search=ALPHA"), source));
  assert.deepEqual((search.json.deals as Row[]).map((row) => row.slug), ["alpha-tool"]);
  const bySlug = await read(await handleDeals(get("/api/deals?search=radar"), source));
  assert.equal((bySlug.json.deals as Row[])[0].slug, "beta-radar");

  const rank = await read(await handleDeals(get("/api/deals?sort=rank"), source));
  assert.equal((rank.json.deals as Row[])[0].slug, "delta-buy");
  const deadline = await read(await handleDeals(get("/api/deals?sort=deadline"), source));
  assert.deepEqual((deadline.json.deals as Row[]).map((row) => row.slug), ["delta-buy", "beta-radar", "alpha-tool", "gamma-watch"]);
});

test("deals rejects bad query values and non-GET", async () => {
  const source = catalog();
  const cases = [
    "/api/deals?page=0",
    "/api/deals?limit=101",
    "/api/deals?verdict=buy",
    "/api/deals?min_score=101",
    "/api/deals?min_score=9.999",
    "/api/deals?sort=id",
    "/api/deals?drop=1",
    "/api/deals?watch60=1&verdict=Buy",
    "/api/deals?status=current&gone=1",
    "/api/deals?search=" + "a".repeat(81),
  ];
  for (const path of cases) {
    const res = await read(await handleDeals(get(path), source));
    assert.equal(res.status, 400, path);
    assert.equal(res.cache, "no-store");
    assert.equal(typeof res.json.error, "string");
    assertNoSecrets(res.body);
  }
  const posted = await read(await handleDeals(new Request("https://dashboard.example/api/deals", { method: "POST" }), source));
  assert.equal(posted.status, 405);
  assert.equal(posted.allow, "GET");
  assert.equal(posted.cache, "no-store");
  assert.equal(source.calls.length, 0);
});

test("deal returns the row, latest and older scores, details, prices and events", async () => {
  const source = new FakeSource({
    deals: [{ slug: "alpha-tool", name: "Alpha", browse_status: "current", codes: "CODEVALUE123" }],
    scores: [
      { slug: "alpha-tool", v7_verdict: "Skip", v7_score: 10, is_latest: false, scored_at: "2026-12-02T00:00:00Z", run_id: "new" },
      { slug: "alpha-tool", v7_verdict: "Watch", v7_score: 70, is_latest: true, scored_at: "2026-11-01T00:00:00Z", run_id: "old" },
      { slug: "other", v7_verdict: "Buy", v7_score: 90, is_latest: true, scored_at: "2026-12-02T00:00:00Z", run_id: "new" },
    ],
    deal_details: [{ slug: "alpha-tool", v6_why: "because", faq_count: "3", reviews_summary: "ask buyer@secret.example" }],
    price_history: [
      { slug: "alpha-tool", observed_at: "2026-12-01T00:00:00Z", price: 59, run_id: "b" },
      { slug: "alpha-tool", observed_at: "2026-11-01T00:00:00Z", price: 49, run_id: "a" },
    ],
    events: [
      { slug: "alpha-tool", at: "2026-11-01T00:00:00Z", kind: "new_deal", run_id: "a" },
      { slug: "alpha-tool", at: "2026-12-01T00:00:00Z", kind: "price_change", field: "price", old_value: "49", new_value: "59", run_id: "b" },
      { slug: "other", at: "2026-12-01T00:00:00Z", kind: "new_deal", run_id: "b" },
    ],
  });
  const res = await read(await handleDeal(get("/api/deal/alpha-tool"), source));
  assert.equal(res.status, 200);
  assert.equal(res.cache, "max-age=30");
  assert.equal((res.json.deal as Row).slug, "alpha-tool");
  assert.equal((res.json.deal as Row).codes, undefined);
  assert.equal(res.body.includes("CODEVALUE123"), false);
  const latest = res.json.latest_score as Row;
  assert.equal(latest.run_id, "old");
  assert.equal(latest.is_latest, true);
  assert.deepEqual((res.json.scores as Row[]).map((row) => row.run_id), ["new", "old"]);
  assert.equal((res.json.deal_details as Row).faq_count, 3);
  assert.equal((res.json.deal_details as Row).reviews_summary, "ask [redacted]");
  assert.deepEqual((res.json.price_history as Row[]).map((row) => row.price), [49, 59]);
  assert.deepEqual((res.json.events as Row[]).map((row) => row.kind), ["price_change", "new_deal"]);
  assert.equal(res.body.includes("buyer@secret.example"), false);

  const missing = await read(await handleDeal(get("/api/deal/missing-slug"), source));
  assert.equal(missing.status, 404);
  assert.equal(missing.cache, "no-store");
  assert.equal(missing.json.error, "Deal not found");

  for (const path of ["/api/deal/Nope", "/api/deal/has_underscore", "/api/deal/alpha-tool?page=1"]) {
    const bad = await read(await handleDeal(get(path), source));
    assert.equal(bad.status, 400, path);
    assert.equal(bad.cache, "no-store");
  }
  // The URL parser collapses ".." before the handler sees it. The lookup stays a slug read.
  const collapsed = await read(await handleDeal(get("/api/deal/.."), source));
  assert.notEqual(collapsed.status, 200);
  assertNoSecrets(collapsed.body);
  const fromParam = await read(await handleDeal(get("/api/deal/ignored"), source, "alpha-tool"));
  assert.equal((fromParam.json.deal as Row).slug, "alpha-tool");
});

test("events feed is newest first and filterable", async () => {
  const source = new FakeSource({
    events: [
      { slug: "alpha-tool", at: "2026-11-01T00:00:00Z", kind: "new_deal", run_id: "a" },
      { slug: "beta-radar", at: "2026-12-02T00:00:00Z", kind: "ended", run_id: "c" },
      { slug: "alpha-tool", at: "2026-12-01T00:00:00Z", kind: "price_change", field: "plus_price", run_id: "b" },
      { slug: "alpha-tool", at: null, kind: "score_change", run_id: "d" },
    ],
  });
  const all = await read(await handleEvents(get("/api/events?limit=2"), source));
  assert.equal(all.status, 200);
  assert.equal(all.cache, "max-age=30");
  assert.equal(all.json.total, 4);
  assert.deepEqual((all.json.events as Row[]).map((row) => row.kind), ["ended", "price_change"]);
  const filtered = await read(await handleEvents(get("/api/events?slug=alpha-tool&kind=price_change"), source));
  assert.equal(filtered.json.total, 1);
  assert.equal((filtered.json.events as Row[])[0].field, "plus_price");
  const badKind = await read(await handleEvents(get("/api/events?kind=nope"), source));
  assert.equal(badKind.status, 400);
  const badSlug = await read(await handleEvents(get("/api/events?slug=NOPE"), source));
  assert.equal(badSlug.status, 400);
  assert.equal(badSlug.cache, "no-store");
});

test("owned list keeps public columns only", async () => {
  const source = new FakeSource({
    owned_tools: [
      {
        name: "Zed",
        tier_owned: "Tier 2",
        best_use: "mail buyer@secret.example",
        codes: "CODEVALUE123",
        auth: "password-value",
        sign_in_methods: "magic link",
        access_notes: "private note",
        codes_count: "2",
        usefulness_rerated: "4.5",
        slug: "zed",
        forced_2fa: "yes",
      },
      { name: "Alpha", tier_owned: "Tier 1", slug: "alpha", codes_count: 0 },
    ],
  });
  const res = await read(await handleOwned(get("/api/owned?limit=10"), source));
  assert.equal(res.status, 200);
  assert.equal(res.cache, "max-age=30");
  const tools = res.json.owned_tools as Row[];
  assert.deepEqual(tools.map((row) => row.name), ["Alpha", "Zed"]);
  assert.equal(tools[1].codes, undefined);
  assert.equal(tools[1].auth, undefined);
  assert.equal(tools[1].sign_in_methods, undefined);
  assert.equal(tools[1].access_notes, undefined);
  assert.equal(tools[1].forced_2fa, undefined);
  assert.equal(tools[1].codes_count, 2);
  assert.equal(tools[1].usefulness_rerated, 4.5);
  assert.equal(tools[1].best_use, "mail [redacted]");
  assert.equal(res.body.includes("CODEVALUE123"), false);
  assert.equal(res.body.includes("password-value"), false);
  assert.equal(res.body.includes("magic link"), false);
  assert.equal(res.body.includes("private note"), false);
  assert.equal(res.body.includes("buyer@secret.example"), false);
  const extra = await read(await handleOwned(get("/api/owned?search=a"), source));
  assert.equal(extra.status, 400);
});

test("runs use run_trigger and ignore the old trigger column", async () => {
  const source = new FakeSource({
    runs: [
      { run_id: "1", workflow: "appsumo-prefilter-shadow.yml", trigger: "schedule", run_trigger: "backfill", started_at: "2026-12-01T11:00:00Z", finished_at: "2026-12-01T11:02:00Z", ok: true, new_count: "3", changed_count: 1 },
      { run_id: "2", workflow: "investigate.yml", run_trigger: "investigate", started_at: "2026-12-02T11:00:00Z", finished_at: "2026-12-02T11:05:00Z", ok: "false", new_count: 0, changed_count: 0 },
      { run_id: "3", workflow: "appsumo-prefilter-shadow.yml", run_trigger: "schedule", started_at: "2026-11-01T11:00:00Z", finished_at: null, ok: true, new_count: 0, changed_count: 0 },
    ],
  });
  const res = await read(await handleRuns(get("/api/runs"), source));
  assert.equal(res.status, 200);
  assert.equal(res.cache, "max-age=30");
  const runs = res.json.runs as Row[];
  assert.deepEqual(runs.map((row) => row.run_id), ["2", "1", "3"]);
  assert.equal(runs[1].run_trigger, "backfill");
  assert.equal(Object.hasOwn(runs[1], "trigger"), false);
  assert.equal(res.body.includes('"trigger"'), false);
  assert.equal(runs[1].new_count, 3);
  assert.equal(runs[0].ok, false);
  const only = await read(await handleRuns(get("/api/runs?run_trigger=investigate"), source));
  assert.deepEqual((only.json.runs as Row[]).map((row) => row.run_id), ["2"]);
  const bad = await read(await handleRuns(get("/api/runs?trigger=schedule"), source));
  assert.equal(bad.status, 400);
  assert.equal(bad.cache, "no-store");
});

test("missing NCB configuration does not call the network", async () => {
  await withEnv({ NCB_INSTANCE: undefined, NCB_READ_KEY: undefined, NCB_SECRET_KEY: undefined }, async () => {
    let called = false;
    const original = globalThis.fetch;
    globalThis.fetch = (async () => {
      called = true;
      throw new Error("network");
    }) as typeof fetch;
    try {
      const res = await read(await handleDeals(get("/api/deals")));
      assert.equal(res.status, 503);
      assert.equal(res.cache, "no-store");
      assert.equal(res.json.error, "NCB is not configured");
      assert.equal(called, false);
      assertNoSecrets(res.body);
    } finally {
      globalThis.fetch = original;
    }
  });
});

test("NCB client allowlist, pagination, fallback key, and redaction", async () => {
  for (const bad of [
    "http://api.nocodebackend.com/read/deals",
    "https://api.nocodebackend.com.evil.example/read/deals",
    "https://evil.example/read/deals",
    "https://user:pw@api.nocodebackend.com/read/deals",
    "https://api.nocodebackend.com:8443/read/deals",
    "https://api.nocodebackend.com/create/deals",
    "https://api.nocodebackend.com/delete/deals/1",
    "https://api.nocodebackend.com/read/deals/1",
    "https://api.nocodebackend.com/read/%2e%2e/create",
  ]) {
    assert.throws(() => assertNcbUrl(bad), HttpError, bad);
  }
  const ok = assertNcbUrl("https://api.nocodebackend.com/read/deals?Instance=unit_instance");
  assert.equal(ok.hostname, "api.nocodebackend.com");

  const rows = [
    { id: 1, slug: "alpha-tool", name: "has " + READ_KEY },
    { id: 2, slug: "beta-radar", name: "ok" },
    { id: 3, slug: "gamma-watch", name: "mail buyer@secret.example" },
  ];
  const calls: { url: string; redirect: string | undefined; auth: string }[] = [];
  const base = (async (url: string, init?: RequestInit) => {
    const headers = new Headers(init?.headers);
    calls.push({ url, redirect: init?.redirect, auth: headers.get("authorization") ?? "" });
    const parsed = new URL(url);
    assert.equal(parsed.protocol, "https:");
    assert.equal(parsed.hostname, "api.nocodebackend.com");
    assert.equal(parsed.pathname, "/read/deals");
    const page = Number(parsed.searchParams.get("page"));
    const limit = Number(parsed.searchParams.get("limit"));
    assert.equal(parsed.searchParams.get("_limit"), null);
    assert.equal(parsed.searchParams.get("_offset"), null);
    assert.equal(parsed.searchParams.get("_sort"), null);
    assert.equal(parsed.searchParams.get("Instance"), INSTANCE);
    assert.equal(url.includes(READ_KEY), false);
    assert.equal(url.includes(WRITE_KEY), false);
    const start = (page - 1) * limit;
    const slice = rows.slice(start, start + limit);
    return Response.json({ data: slice, metadata: { hasMore: start + limit < rows.length } });
  }) as typeof fetch;

  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY, NCB_SECRET_KEY: WRITE_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, base, 2);
    const got = await reader.readTable("deals");
    assert.equal(got.length, 3);
    assert.deepEqual(calls.map((call) => new URL(call.url).searchParams.get("page")), ["1", "2"]);
    assert.deepEqual(calls.map((call) => new URL(call.url).searchParams.get("limit")), ["2", "2"]);
    assert.deepEqual(calls.map((call) => call.redirect), ["manual", "manual"]);
    assert.deepEqual(calls.map((call) => call.auth), ["Bearer " + READ_KEY, "Bearer " + READ_KEY]);
    assert.equal(got[0].name, "has [redacted]");
    assert.equal(got[2].name, "mail [redacted]");
    assert.equal(JSON.stringify(got).includes(READ_KEY), false);
  });

  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: undefined, NCB_SECRET_KEY: WRITE_KEY }, async () => {
    calls.length = 0;
    const reader = NcbReader.fromEnv(process.env, base, 1000);
    await reader.readTable("deals");
    assert.equal(calls[0].auth, "Bearer " + WRITE_KEY);
  });

  const echoed = `echo ${READ_KEY} ${INSTANCE} Bearer ${READ_KEY}`;
  const failing = (async () => new Response(echoed, { status: 500 })) as typeof fetch;
  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY, NCB_SECRET_KEY: undefined }, async () => {
    const reader = NcbReader.fromEnv(process.env, failing);
    await assert.rejects(reader.readTable("deals"), (err: unknown) => {
      assert.ok(err instanceof HttpError);
      assert.equal(err.status, 502);
      assert.match(err.message, /HTTP 500/);
      assertNoSecrets(err.message);
      return true;
    });
    const res = await read(await handleRuns(get("/api/runs"), reader));
    assert.equal(res.status, 502);
    assert.equal(res.cache, "no-store");
    assertNoSecrets(res.body);
  });

  const redirecting = (async (_url: string, init?: RequestInit) => {
    assert.equal(init?.redirect, "manual");
    return new Response("go", { status: 302, headers: { Location: "https://evil.example/steal?token=" + READ_KEY } });
  }) as typeof fetch;
  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, redirecting);
    await assert.rejects(reader.readTable("events"), (err: unknown) => {
      assert.ok(err instanceof HttpError);
      assert.equal(err.message, "NCB request failed: redirect refused");
      assertNoSecrets(err.message);
      return true;
    });
  });

  const repeating = (async () => Response.json({
    data: [{ id: 1, slug: "alpha-tool" }, { id: 2, slug: "beta-radar" }],
    metadata: { hasMore: true },
  })) as typeof fetch;
  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, repeating, 2);
    await assert.rejects(reader.readTable("deals"), /pagination repeated a page/);
  });

  const onePage = (async (url: string) => {
    const parsed = new URL(url);
    assert.equal(parsed.searchParams.get("limit"), "500");
    assert.equal(parsed.searchParams.get("page"), "1");
    assert.equal(parsed.searchParams.get("_limit"), null);
    return Response.json({ data: [{ id: 9, slug: "alpha-tool", name: "once" }], metadata: { hasMore: false } });
  }) as typeof fetch;
  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, onePage);
    assert.equal(reader.pageLimit, 500);
    const got = await reader.readTable("deals");
    assert.equal(got.length, 1);
    assert.equal(got[0].name, "once");
  });
});

test("scores read maps route_score to ROUTE for the deal API", async () => {
  const pages: string[] = [];
  const base = (async (url: string) => {
    const parsed = new URL(url);
    const table = parsed.pathname.split("/").pop();
    const page = parsed.searchParams.get("page");
    assert.equal(parsed.searchParams.get("limit"), "2");
    assert.equal(parsed.searchParams.get("_limit"), null);
    assert.equal(parsed.searchParams.get("_offset"), null);
    if (table === "scores") {
      pages.push(page ?? "");
      if (page === "1") {
        return Response.json({
          data: [{
            id: 1,
            slug: "alpha-tool",
            route: "api",
            route_score: 5,
            v7_verdict: "Buy",
            v7_score: 80,
            is_latest: true,
            scored_at: "2026-12-01T00:00:00Z",
            run_id: "r1",
          }],
          metadata: { hasMore: true },
        });
      }
      return Response.json({
        data: [{
          id: 2,
          slug: "alpha-tool",
          route: "csv",
          route_score: 3,
          v7_verdict: "Watch",
          v7_score: 60,
          is_latest: false,
          scored_at: "2026-11-01T00:00:00Z",
          run_id: "r0",
        }],
        metadata: { hasMore: false },
      });
    }
    if (table === "deals") {
      return Response.json({
        data: [{ id: 1, slug: "alpha-tool", name: "Alpha" }],
        metadata: { hasMore: false },
      });
    }
    return Response.json({ data: [], metadata: { hasMore: false } });
  }) as typeof fetch;

  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, base, 2);
    const scores = await reader.readTable("scores");
    assert.deepEqual(pages, ["1", "2"]);
    assert.equal(scores[0].ROUTE, 5);
    assert.equal(scores[0].route, "api");
    assert.equal(Object.hasOwn(scores[0], "route_score"), false);
    assert.equal(scores[1].ROUTE, 3);
    assert.equal(scores[1].route, "csv");
    const res = await read(await handleDeal(get("/api/deal/alpha-tool"), reader));
    assert.equal(res.status, 200);
    const latest = res.json.latest_score as Row;
    assert.equal(latest.ROUTE, 5);
    assert.equal(latest.route, "api");
    assert.equal(Object.hasOwn(latest, "route_score"), false);
    const history = res.json.scores as Row[];
    assert.deepEqual(history.map((row) => row.ROUTE), [5, 3]);
    assert.equal(res.body.includes("route_score"), false);
  });
});

test("netlify.toml skips deploys unless dashboard changes and configures functions", () => {
  const toml = readFileSync(new URL("../netlify.toml", import.meta.url), "utf8");
  assert.match(toml, /git diff --quiet \$CACHED_COMMIT_REF \$COMMIT_REF -- dashboard\//);
  assert.match(toml, /directory = "netlify\/functions"/);
  assert.match(toml, /functions = "netlify\/functions"/);
  assert.match(toml, /X-Content-Type-Options = "nosniff"/);
  assert.equal(toml.includes(READ_KEY), false);
  const html = readFileSync(new URL("../public/index.html", import.meta.url), "utf8");
  assert.equal(html.includes("NCB_"), false);
  assert.equal(html.includes("Bearer"), false);
});

function v8Row(slug: string, extra: Row): Row {
  return {
    id: slug.length,
    slug,
    run_id: "r8",
    name: slug,
    v8_verdict: "Watch",
    v8_score: "50.5",
    runtime_model: "cloud",
    credit_model: "monthly_refill",
    delayed_unlock: 0,
    best_own_use_tier: "Tier 1 $59",
    best_resale_tier: null,
    opportunity: "marketplace",
    top_stream: "fiverr_gig_fulfillment",
    is_latest: 1,
    scored_at: "2026-12-01T19:27:11Z",
    model: "v8.1",
    score_sha: "abc",
    ...extra,
  };
}

test("deals joins scores_v8, filters and sorts on v8.1, and runtime never hides a deal", async () => {
  const source = new FakeSource({
    deals: [
      { id: 1, slug: "alpha-tool", name: "Alpha", browse_status: "current" },
      { id: 2, slug: "beta-radar", name: "Beta", browse_status: "current" },
      { id: 3, slug: "local-thing", name: "Local", browse_status: "current" },
      { id: 4, slug: "no-v8", name: "Plain", browse_status: "current" },
    ],
    scores: [
      { id: 1, slug: "alpha-tool", v7_verdict: "Watch", v7_score: 90, is_latest: true },
      { id: 2, slug: "beta-radar", v7_verdict: "Buy", v7_score: 40, is_latest: true },
    ],
    scores_v8: [
      v8Row("alpha-tool", { v8_verdict: "Buy", v8_score: 81.7, best_resale_tier: "License Tier 5 $971.19", opportunity: "smb_whitelabel" }),
      v8Row("alpha-tool", { id: 99, v8_verdict: "Skip", v8_score: 10, is_latest: 0, run_id: "r7" }),
      v8Row("beta-radar", { v8_verdict: "Owned", v8_score: 91.8, credit_model: "monthly_refill+one_time+delayed_unlock", delayed_unlock: 1 }),
      v8Row("local-thing", { v8_verdict: "Test", v8_score: 70.9, runtime_model: "local_only", score_sha: "never-sent" }),
    ],
  });
  const all = await read(await handleDeals(get("/api/deals"), source));
  assert.equal(all.status, 200);
  assert.equal(all.json.v8_available, true);
  const deals = all.json.deals as Row[];
  // Default order is v8.1 verdict then score when scores_v8 is readable; a deal without v8 is still listed.
  assert.deepEqual(deals.map((d) => d.slug), ["alpha-tool", "local-thing", "beta-radar", "no-v8"]);
  const alpha = deals[0].latest_v8 as Row;
  assert.equal(alpha.v8_verdict, "Buy");
  assert.equal(alpha.v8_score, 81.7);
  assert.equal(alpha.is_latest, true);
  assert.equal(Object.hasOwn(alpha, "score_sha"), false);
  assert.equal((deals[2].latest_v8 as Row).delayed_unlock, true);
  assert.equal(deals[3].latest_v8, null);
  assert.equal((deals[1].latest_v8 as Row).v8_verdict, "Test");

  const pick = async (q: string) => ((await read(await handleDeals(get("/api/deals?" + q), source))).json.deals as Row[]).map((d) => d.slug);
  assert.deepEqual(await pick("v8_verdict=Buy"), ["alpha-tool"]);
  assert.deepEqual(await pick("resale=1"), ["alpha-tool"]);
  assert.deepEqual(await pick("delayed_unlock=1"), ["beta-radar"]);
  assert.deepEqual(await pick("stream=smb_whitelabel"), ["alpha-tool"]);
  assert.deepEqual(await pick("runtime=local_only"), ["local-thing"]);
  assert.deepEqual(await pick("sort=score"), ["alpha-tool", "beta-radar", "local-thing", "no-v8"]);
  assert.equal((await read(await handleDeals(get("/api/deals?v8_verdict=Maybe"), source))).status, 400);
  assert.equal((await read(await handleDeals(get("/api/deals?runtime=desktop"), source))).status, 400);

  const one = await read(await handleDeal(get("/api/deal/alpha-tool"), source));
  assert.equal(one.status, 200);
  assert.equal((one.json.latest_v8 as Row).v8_verdict, "Buy");
});

test("deals and deal fall back to v7 when scores_v8 cannot be read", async () => {
  const source = new FakeSource({
    deals: [{ id: 1, slug: "alpha-tool", name: "Alpha" }, { id: 2, slug: "beta-radar", name: "Beta" }],
    scores: [
      { id: 1, slug: "alpha-tool", v7_verdict: "Watch", v7_score: 50, is_latest: true },
      { id: 2, slug: "beta-radar", v7_verdict: "Buy", v7_score: 80, is_latest: true },
    ],
  });
  const res = await read(await handleDeals(get("/api/deals"), source));
  assert.equal(res.status, 200);
  assert.equal(res.json.v8_available, false);
  assert.deepEqual((res.json.deals as Row[]).map((d) => [d.slug, d.latest_v8]), [["beta-radar", null], ["alpha-tool", null]]);
  const one = await read(await handleDeal(get("/api/deal/alpha-tool"), source));
  assert.equal(one.status, 200);
  assert.equal(one.json.latest_v8, null);
});

test("scores_v8 reads keep long stream text and allow the digit in the table name", async () => {
  const long = "white_label_saas_ladder 5: " + "x".repeat(1400) + " ops@vendor.example";
  const base = (async (url: string) => {
    const parsed = new URL(url);
    if (parsed.pathname === "/read/scores_v8") {
      return Response.json({ data: [v8Row("alpha-tool", { potential_streams: long, why: "y".repeat(300) })], metadata: { hasMore: false } });
    }
    return Response.json({ data: [{ id: 1, slug: "alpha-tool", name: "z".repeat(300) }], metadata: { hasMore: false } });
  }) as typeof fetch;
  assert.equal(assertNcbUrl("https://api.nocodebackend.com/read/scores_v8?Instance=x").pathname, "/read/scores_v8");
  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, base, 2);
    const [row] = await reader.readTable("scores_v8");
    assert.equal((row.potential_streams as string).length > 1400, true);
    assert.equal((row.potential_streams as string).includes("ops@vendor.example"), false);
    assert.equal((row.why as string).length, 300);
    const [deal] = await reader.readTable("deals");
    assert.equal((deal.name as string).length, 240);
  });
});
