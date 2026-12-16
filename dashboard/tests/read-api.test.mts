// Offline tests for the read API. Fetch is mocked. No live NCB calls.

import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";

import { handleDeal } from "../netlify/functions/deal.mts";
import { handleDeals } from "../netlify/functions/deals.mts";
import { handleHidden } from "../netlify/functions/hidden.mts";
import { memoryHiddenStore } from "../netlify/functions/_shared/hidden-store.mts";
import { cardDetailFor, cardSummaryFor, signatureSummaryFor, trimAtWord } from "../netlify/functions/_shared/product-facts.mts";
import { handleEvents } from "../netlify/functions/events.mts";
import { handleOwned } from "../netlify/functions/owned.mts";
import { handleRuns } from "../netlify/functions/runs.mts";
import { assertNcbUrl, CachedSource, NcbReader, readFiltered, readV8 } from "../netlify/functions/_shared/ncb.mts";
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
    id: slug.length, slug, run_id: "r1", name: slug, v8_verdict: "Watch", v8_score: 60, is_latest: true,
    scored_at: "2026-12-02T11:00:00Z", model: "v8.2", scoring_version: "v8.2", api_verify_state: "verified",
    api_status: "api", api_score: 4, api_score_100: 80, api_unlock_tier: "Tier 1", api_tier_price: 59,
    api_note: "REST API docs", api_source: "https://vendor.example/docs/api", api_verified_at: "2026-12-02",
    api_ltd_access: "confirmed", api_basis: "vendor_docs", runtime_model: "cloud", credit_model: "monthly_refill",
    best_own_use_tier: "Tier 1 $59", ...extra,
  };
}

function v82Catalog(): FakeSource {
  return new FakeSource({
    deals: [
      ...sampleDeals,
      { id: 5, slug: "pending-one", name: "Pending One", browse_status: "current", price: 39 },
      { id: 6, slug: "old-model", name: "Old Model", browse_status: "current", price: 19 },
      { id: 7, slug: "no-v8", name: "No v8", browse_status: "current", price: 9 },
    ],
    scores: sampleScores,
    scores_v8: [
      v8Row("alpha-tool", { v8_verdict: "Buy", v8_score: "88.4", api_status: "api_and_mcp", api_score: 5, best_own_use_tier: "7 Codes $221.13", best_resale_tier: "Agency $161.19", opportunity: "smb_whitelabel" }),
      v8Row("alpha-tool", { id: 99, run_id: "r0", is_latest: false, v8_verdict: "Skip", scored_at: "2026-12-01T11:00:00Z" }),
      v8Row("beta-radar", { v8_verdict: "Test", v8_score: 81, api_status: "no_api", api_score: 0, api_unlock_tier: null, api_tier_price: null, best_own_use_tier: "Tier 2 $118", credit_model: "monthly_refill+delayed_unlock", delayed_unlock: true }),
      v8Row("gamma-watch", { v8_verdict: "Watch", v8_score: 64, api_status: "webhook_only", api_score: 3, best_own_use_tier: "1 Code $29", runtime_model: "local_only" }),
      v8Row("delta-buy", { v8_verdict: "Test", v8_score: 75, api_status: "mcp", api_score: 4.5, best_own_use_tier: "Plan" }),
      v8Row("pending-one", { v8_verdict: "Watch", api_verify_state: "pending", api_status: null, api_score: null }),
      v8Row("old-model", { model: "v8.1", scoring_version: null, api_status: null, api_verify_state: null }),
    ],
  });
}

test("deals lists only verified v8.2 rows and counts pending ones", async () => {
  const source = v82Catalog();
  const res = await read(await handleDeals(get("/api/deals"), source));
  assert.equal(res.status, 200);
  assert.equal(res.cache, "max-age=30");
  assert.equal(res.json.model, "v8.2");
  const deals = res.json.deals as Row[];
  assert.deepEqual(deals.map((d) => d.slug), ["alpha-tool", "beta-radar", "delta-buy", "gamma-watch"]);
  for (const d of deals) {
    assert.equal("latest_score" in d, false);
    const v8 = d.latest_v8 as Row;
    assert.equal(v8.model, "v8.2");
    assert.equal(v8.api_verify_state, "verified");
    assert.ok(["api_and_mcp", "api", "mcp", "webhook_only", "no_api"].includes(String(v8.api_status)));
  }
  assert.equal((deals[0].latest_v8 as Row).v8_score, 88.4);
  assert.equal((deals[0].latest_v8 as Row).api_verified_at, "2026-12-02");
  const facets = res.json.facets as Record<string, unknown>;
  assert.equal(facets.api_pending, 2);
  assert.deepEqual(facets.v8_verdict, { Buy: 1, Test: 2, Watch: 1 });
  assert.equal(/unknown/i.test(res.body), false);
  assert.equal(source.calls.includes("scores"), false);
});


test("card_summary is a short plain-English blurb from product facts, trimmed at a word, with a v8 fallback", async () => {
  assert.equal(trimAtWord("Track rival ads and turn the evidence into your next campaign."), "Track rival ads and turn the evidence into your next campaign.");
  const cut = trimAtWord("Track rival ads, decode their messaging and turn the evidence into your next campaign plus leftover words", 80);
  assert.equal(cut.length <= 80, true);
  assert.equal(cut.includes("leftover"), false);
  assert.match(cut, /[A-Za-z0-9.]$/);

  const facts = {
    "alpha-tool": {
      overview: "Track rival ads, decode their messaging and turn the evidence into your next campaign. Still checking ad libraries by hand? Alpha Tool writes client-ready reports. TL;DR - ignore this tail",
    },
  };
  const fromFacts = cardSummaryFor("alpha-tool", { name: "Alpha Tool" }, { primary_function: "ad_intel", runtime_model: "cloud" }, facts);
  assert.equal(fromFacts.includes("Track rival ads, decode their messaging"), true);
  assert.equal(fromFacts.includes("Still checking"), false);
  assert.equal(fromFacts.includes("TL;DR"), false);
  assert.equal(fromFacts.length <= 100, true);

  const mashed = cardSummaryFor("structura", { name: "Structura" }, { primary_function: "autoblog_publish", runtime_model: "cloud" }, {
    structura: { overview: "Put your blog on autopilot Keeping a blog alive means keyword research, writing, images, SEO checks and scheduling every week. Structura runs that whole pipeline for your website on its own." },
  });
  assert.equal(mashed, "Put your blog on autopilot. Structura runs that whole pipeline for your website on its own.");
  const hook = cardSummaryFor("robinreach", { name: "RobinReach" }, { primary_function: "social_scheduler", runtime_model: "cloud" }, {
    robinreach: { overview: "You've got an AI that writes social content in minutes, but posting it is still on you. RobinReach gives your AI real access to plan, schedule, and publish a month's worth of content across 13 platforms at once." },
  });
  assert.equal(hook.includes("You've got"), false);
  assert.equal(hook.includes("RobinReach gives your AI"), true);
  assert.equal(hook.length <= 100, true);

  const fallback = cardSummaryFor("missing-slug", { name: "WPAutoBlog" }, { primary_function: "autoblog_publish", runtime_model: "cloud" }, {});
  assert.equal(fallback, "WPAutoBlog is a tool for auto-publishing articles to a blog or site, running as a cloud app.");
  assert.equal(/autoblog_publish/.test(fallback), false);

  const source = v82Catalog();
  const listed = await read(await handleDeals(get("/api/deals"), source, facts));
  assert.equal(listed.status, 200);
  const deals = listed.json.deals as Row[];
  const alpha = deals.find((d) => d.slug === "alpha-tool");
  assert.ok(alpha);
  assert.equal(String(alpha.card_summary).includes("Track rival ads"), true);
  assert.equal(String(alpha.card_summary).includes("white_label") || String(alpha.card_summary).includes("SaaS ladder"), false);
  const beta = deals.find((d) => d.slug === "beta-radar");
  assert.ok(beta);
  assert.equal(typeof beta.card_summary, "string"); // fallback, not the money-angle slug
  assert.equal(/potential_streams|white_label|affiliate_sites/.test(String(beta.card_summary)), false);
  // Default catalog (no injected facts) still returns a string field and never the facts blob.
  const plain = await read(await handleDeals(get("/api/deals"), source, {}));
  assert.equal(typeof (plain.json.deals as Row[])[0].card_summary, "string");
  // deals.tagline is an NCB column (null in this catalog); bundled facts never leak into it.
  assert.equal((plain.json.deals as Row[])[0].tagline ?? null, null);
  assert.equal("overview" in ((plain.json.deals as Row[])[0]), false);
});

test("card_summary prefers AppSumo's own tagline, and the hide signature ignores it", async () => {
  const v8 = { primary_function: "smb_outreach", runtime_model: "cloud" };
  const withTag = cardSummaryFor("bussny", { name: "Bussny", tagline: "  Cold email that books meetings: AI finds, writes, warms up and sends " }, v8, {});
  assert.equal(withTag, "Cold email that books meetings: AI finds, writes, warms up and sends");
  const without = cardSummaryFor("bussny", { name: "Bussny", tagline: null }, v8, {});
  assert.equal(without, "Bussny is a tool for SMB outreach and follow-up, running as a cloud app.");
  assert.equal(signatureSummaryFor("bussny", { name: "Bussny", tagline: "anything" }, v8, {}), without);
  assert.equal(cardSummaryFor("x", { name: "X", tagline: "word ".repeat(40) }, v8, {}).length <= 100, true);

  const source = v82Catalog();
  const before = ((await read(await handleDeals(get("/api/deals"), source, {}))).json.deals as Row[]);
  const tagged = v82Catalog();
  tagged.tables.deals = tagged.tables.deals.map((row) => ({ ...row, tagline: "Says what " + String(row.name) + " does" }));
  const after = ((await read(await handleDeals(get("/api/deals"), tagged, {}))).json.deals as Row[]);
  for (const b of before) {
    const a = after.find((d) => d.slug === b.slug);
    assert.ok(a);
    assert.equal(a.material_sig, b.material_sig);
    assert.equal(a.card_summary, "Says what " + String(a.name) + " does");
  }
});

test("deals filters on api_status, verdict facets ignore the verdict filter, and sorts on v8.2", async () => {
  const source = v82Catalog();
  const pick = async (q: string) => ((await read(await handleDeals(get("/api/deals?" + q), source))).json.deals as Row[]).map((d) => d.slug);
  assert.deepEqual(await pick("api_status=any_api"), ["alpha-tool", "delta-buy", "gamma-watch"]);
  assert.deepEqual(await pick("api_status=no_api"), ["beta-radar"]);
  assert.deepEqual(await pick("api_status=api_and_mcp"), ["alpha-tool"]);
  assert.deepEqual(await pick("api_status=webhook_only"), ["gamma-watch"]);
  assert.deepEqual(await pick("api_status=mcp"), ["delta-buy"]);
  assert.deepEqual(await pick("api_status=api"), []);
  assert.deepEqual(await pick("sort=api"), ["alpha-tool", "delta-buy", "gamma-watch", "beta-radar"]);
  assert.deepEqual(await pick("sort=price"), ["gamma-watch", "beta-radar", "alpha-tool", "delta-buy"]);
  assert.deepEqual(await pick("sort=score"), ["alpha-tool", "beta-radar", "delta-buy", "gamma-watch"]);
  assert.deepEqual(await pick("min_score=70"), ["alpha-tool", "beta-radar", "delta-buy"]);
  assert.deepEqual(await pick("v8_verdict=Buy"), ["alpha-tool"]);
  assert.deepEqual(await pick("resale=1"), ["alpha-tool"]);
  assert.deepEqual(await pick("delayed_unlock=1"), ["beta-radar"]);
  assert.deepEqual(await pick("runtime=local_only"), ["gamma-watch"]);
  assert.deepEqual(await pick("status=current"), ["alpha-tool", "delta-buy", "gamma-watch"]);
  assert.deepEqual(await pick("search=gam"), ["gamma-watch"]);
  assert.deepEqual(await pick("api_verify_state=pending"), ["pending-one"]);
  const verdictOnly = await read(await handleDeals(get("/api/deals?v8_verdict=Buy"), source));
  assert.deepEqual((verdictOnly.json.facets as Record<string, unknown>).v8_verdict, { Buy: 1, Test: 2, Watch: 1 });
  const paged = await read(await handleDeals(get("/api/deals?page=2&limit=3"), source));
  assert.equal(paged.json.total, 4);
  assert.deepEqual((paged.json.deals as Row[]).map((d) => d.slug), ["gamma-watch"]);
  // Old links never error.
  assert.equal((await read(await handleDeals(get("/api/deals?watch60=1"), source))).status, 200);
  assert.equal((await read(await handleDeals(get("/api/deals?verdict=Buy"), source))).status, 200);
});

test("newest sort orders by first_seen_at and puts missing dates last", async () => {
  const source = v82Catalog();
  const seen: Record<string, string> = {
    "alpha-tool": "2026-10-01",
    "beta-radar": "2026-12-11T15:00:00Z",
    "gamma-watch": "",
    "delta-buy": "not-a-date",
  };
  source.tables.deals = source.tables.deals.map((row) => ({ ...row, first_seen_at: seen[String(row.slug)] ?? null }));
  const pick = async (q: string) => ((await read(await handleDeals(get("/api/deals?" + q), source))).json.deals as Row[]).map((d) => d.slug);
  assert.deepEqual(await pick("sort=newest"), ["beta-radar", "alpha-tool", "delta-buy", "gamma-watch"]);
  const bad = await read(await handleDeals(get("/api/deals?sort=latest"), source));
  assert.equal(bad.status, 400);
});

test("hidden deals leave the list and return when the score changes", async () => {
  const source = v82Catalog();
  const store = memoryHiddenStore();
  const open = await read(await handleDeals(get("/api/deals"), source, {}, store));
  assert.equal(open.json.hidden_available, true);
  assert.equal(open.cache, "no-store");
  const alpha = (open.json.deals as Row[]).find((d) => d.slug === "alpha-tool");
  assert.ok(alpha);
  assert.equal(typeof alpha.material_sig, "string");
  const hide = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", {
    method: "POST",
    body: JSON.stringify({ slug: "alpha-tool", action: "hide" }),
  }), store, source));
  assert.equal(hide.status, 200);
  assert.equal(hide.cache, "no-store");
  assert.equal((hide.json.hidden as Row[])[0].signature, alpha.material_sig);
  const after = await read(await handleDeals(get("/api/deals"), source, {}, store));
  assert.equal((after.json.deals as Row[]).some((d) => d.slug === "alpha-tool"), false);
  assert.equal(after.json.hidden_count, 1);
  assert.equal(after.json.total, 3);
  const only = await read(await handleDeals(get("/api/deals?hidden=only"), source, {}, store));
  assert.deepEqual((only.json.deals as Row[]).map((d) => d.slug), ["alpha-tool"]);
  const noise = source.tables.scores_v8.map((row) => (
    row.slug === "alpha-tool" && row.is_latest === true ? { ...row, reviews: 999 } : row
  ));
  source.tables.scores_v8 = noise;
  const still = await read(await handleDeals(get("/api/deals?hidden=only"), source, {}, store));
  assert.deepEqual((still.json.deals as Row[]).map((d) => d.slug), ["alpha-tool"]);
  source.tables.scores_v8 = source.tables.scores_v8.map((row) => (
    row.slug === "alpha-tool" && row.is_latest === true ? { ...row, v8_score: 10, v8_verdict: "Skip", why: "features fp changed" } : row
  ));
  const back = await read(await handleDeals(get("/api/deals"), source, {}, store));
  assert.equal((back.json.deals as Row[]).some((d) => d.slug === "alpha-tool"), true);
  assert.equal(back.json.hidden_count, 0);
  assert.equal((await store.read()).some((rec) => rec.slug === "alpha-tool"), false);
  const unhide = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", {
    method: "POST",
    body: JSON.stringify({ slug: "beta-radar", action: "hide" }),
  }), store, source));
  assert.equal(unhide.status, 200);
  const cleared = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", {
    method: "POST",
    body: JSON.stringify({ slug: "beta-radar", action: "unhide" }),
  }), store, source));
  assert.equal(cleared.json.hidden_count, 0);
  assert.equal((await read(await handleHidden(new Request("https://dashboard.example/api/hidden?x=1"), store, source))).status, 400);
  assert.equal((await read(await handleDeals(get("/api/deals?hidden=all"), source, {}, store))).status, 400);
});

test("deals rejects bad query values and non-GET", async () => {
  const source = v82Catalog();
  for (const q of ["api_status=unknown", "api_status=Unknown", "sort=rank", "sort=score_asc", "v8_verdict=Maybe", "v8_verdict=Verify",
    "runtime=desktop", "min_score=101", "min_score=abc", "page=0", "limit=101", "status=other", "bogus=1"]) {
    const res = await read(await handleDeals(get("/api/deals?" + q), source));
    assert.equal(res.status, 400, q);
  }
  const post = await read(await handleDeals(new Request("https://dashboard.example/api/deals", { method: "POST" }), source));
  assert.equal(post.status, 405);
});

test("deal returns the v8.2 row, details without v6 keys, prices and events, and no v7 scores", async () => {
  const source = v82Catalog();
  source.tables.deal_details = [{ id: 1, slug: "alpha-tool", reviews_summary: "Good", qa_red_flags_json: "[]", v6_why: "old", v6_argue_against: "old" }];
  source.tables.price_history = [{ id: 1, slug: "alpha-tool", observed_at: "2026-12-01T00:00:00Z", price: 59 }];
  source.tables.events = [{ id: 1, slug: "alpha-tool", at: "2026-12-01T00:00:00Z", kind: "price_change" }];
  const one = await read(await handleDeal(get("/api/deal/alpha-tool"), source));
  assert.equal(one.status, 200);
  assert.equal("latest_score" in one.json, false);
  assert.equal("scores" in one.json, false);
  const v8 = one.json.latest_v8 as Row;
  assert.equal(v8.v8_verdict, "Buy");
  assert.equal(v8.api_source, "https://vendor.example/docs/api");
  const details = one.json.deal_details as Row;
  assert.equal(details.reviews_summary, "Good");
  assert.equal(Object.keys(details).some((k) => k.startsWith("v6_")), false);
  assert.equal((one.json.price_history as Row[]).length, 1);
  assert.equal((one.json.events as Row[]).length, 1);
  assert.equal("product" in one.json, false); // no facts for this fixture slug
  assert.equal(source.calls.includes("scores"), false);
  const withFacts = await read(await handleDeal(get("/api/deal/alpha-tool"), source, undefined, {
    "alpha-tool": { tagline: "Tracks rival ads", overview: "Track ads. Write reports.", features: ["Monitors"] },
    "other-deal": { overview: "Should not leak." },
  }));
  assert.equal(withFacts.status, 200);
  assert.deepEqual(withFacts.json.product, { tagline: "Tracks rival ads", overview: "Track ads. Write reports.", features: ["Monitors"] });
  source.tables.deals = source.tables.deals.map((row) => row.slug === "alpha-tool" ? { ...row, tagline: "Spy on rival ads" } : row);
  const tagOnly = await read(await handleDeal(get("/api/deal/alpha-tool"), source));
  assert.deepEqual(tagOnly.json.product, { tagline: "Spy on rival ads" });
  assert.equal(tagOnly.json.card_summary, "Spy on rival ads");
  assert.equal(tagOnly.json.material_sig, one.json.material_sig);
  assert.equal((await read(await handleDeal(get("/api/deal/missing-one"), source))).status, 404);
  assert.equal((await read(await handleDeal(get("/api/deal/alpha-tool?x=1"), source))).status, 400);
});

test("deals lists nothing (and never errors) when scores_v8 cannot be read", async () => {
  const source = new FakeSource({ deals: sampleDeals });
  (source.tables as Record<string, unknown>).scores_v8 = undefined;
  const res = await read(await handleDeals(get("/api/deals"), source));
  assert.equal(res.status, 200);
  assert.equal(res.json.v8_available, false);
  assert.deepEqual(res.json.deals, []);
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
    assert.equal((deal.name as string).length, 300); // deals keep long tagline/overview text too
  });
});

test("hide many deals in one POST, and a tagline never un-hides a deal it was just hidden with", async () => {
  const source = v82Catalog();
  source.tables.deals = source.tables.deals.map((row) => ({ ...row, tagline: "AppSumo one-liner for " + String(row.slug) }));
  const store = memoryHiddenStore();
  const both = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", {
    method: "POST",
    body: JSON.stringify({ slugs: ["alpha-tool", "beta-radar", "alpha-tool"], action: "hide" }),
  }), store, source));
  assert.equal(both.status, 200);
  assert.deepEqual((both.json.hidden as Row[]).map((r) => r.slug).sort(), ["alpha-tool", "beta-radar"]);
  // The stored signature matches the list's signature, so both stay hidden on the next load.
  const after = await read(await handleDeals(get("/api/deals"), source, {}, store));
  assert.equal(after.json.hidden_count, 2);
  assert.equal((after.json.deals as Row[]).some((d) => d.slug === "alpha-tool" || d.slug === "beta-radar"), false);
  const back = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", {
    method: "POST",
    body: JSON.stringify({ slugs: ["alpha-tool", "beta-radar"], action: "unhide" }),
  }), store, source));
  assert.equal(back.json.hidden_count, 0);
  for (const bad of [{ slugs: [], action: "hide" }, { slugs: ["ok", "bad slug"], action: "hide" },
    { slugs: Array.from({ length: 101 }, (_, i) => "s" + i), action: "hide" }]) {
    const res = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", { method: "POST", body: JSON.stringify(bad) }), store, source));
    assert.equal(res.status, 400);
  }
  const missing = await read(await handleHidden(new Request("https://dashboard.example/api/hidden", {
    method: "POST", body: JSON.stringify({ slugs: ["alpha-tool", "no-such-deal"], action: "hide" }),
  }), store, source));
  assert.equal(missing.status, 404);
  assert.equal((await store.read()).length, 0); // all or nothing
});

test("deals default to newest first, and best first stays available as sort=v8", async () => {
  const source = v82Catalog();
  const seen: Record<string, string> = {
    "alpha-tool": "2026-12-10T00:00:00Z", "beta-radar": "2026-12-14T00:00:00Z",
    "gamma-watch": "2026-12-01T00:00:00Z", "delta-buy": "2026-12-05T00:00:00Z",
  };
  source.tables.deals = source.tables.deals.map((row) => ({ ...row, first_seen_at: seen[String(row.slug)] ?? null }));
  const pick = async (q: string) => ((await read(await handleDeals(get("/api/deals" + q), source))).json.deals as Row[]).map((d) => d.slug);
  assert.deepEqual(await pick(""), await pick("?sort=newest"));
  assert.notDeepEqual(await pick("?sort=v8"), await pick(""));
});

test("card detail is the overview opening, skips lines that repeat the tagline, and uses deals.overview for new deals", () => {
  const table = { "alpha-tool": { overview: "Automate indexing on Google and Bing. It submits new pages every day and shows which ones got indexed. Works with any site." } };
  const detail = cardDetailFor("alpha-tool", null, "Automate indexing on Google and Bing, hands off", table);
  assert.equal(detail.startsWith("It submits new pages every day"), true);
  assert.equal(detail.length <= 220, true);
  const fresh = cardDetailFor("new-deal", { overview: "Turns any PDF into an editable document in seconds." }, "", {});
  assert.equal(fresh, "Turns any PDF into an editable document in seconds.");
  assert.equal(cardDetailFor("new-deal", null, "", {}), "");
  const glued = cardDetailFor("x", { overview: "Automate indexing on Google and Bing, hands off IndexCyborg runs sitemap checks on a schedule." },
    "Automate indexing on Google and Bing, hands off", {});
  assert.equal(glued, "IndexCyborg runs sitemap checks on a schedule.");
  const hook = cardDetailFor("y", { name: "Farino PDF", overview: "Managing PDFs should not need five tools. Farino PDF edits, converts and signs PDFs. It runs fully offline on Windows." }, "", {});
  assert.equal(hook, "Farino PDF edits, converts and signs PDFs. It runs fully offline on Windows.");
});

test("NCB reads: lists ask for latest scores only, one deal asks for its own rows, and a refused filter falls back", async () => {
  const urls: string[] = [];
  const base = (async (url: string) => {
    urls.push(url);
    return Response.json({ data: [v8Row("alpha-tool", {})], metadata: { hasMore: false } });
  }) as typeof fetch;
  await withEnv({ NCB_INSTANCE: INSTANCE, NCB_READ_KEY: READ_KEY }, async () => {
    const reader = NcbReader.fromEnv(process.env, base);
    await readV8(reader);
    assert.match(urls[0], /\/read\/scores_v8\?.*is_latest=1/);
    await reader.readTable("events", { slug: "alpha-tool", "bad key": "x", note: "has space" });
    assert.match(urls[1], /slug=alpha-tool/);
    assert.doesNotMatch(urls[1], /bad|space/);
  });
  const calls: string[] = [];
  const picky = {
    async readTable(table: TableName, filter?: Record<string, string>): Promise<Row[]> {
      calls.push(table + (filter ? "?" + JSON.stringify(filter) : ""));
      if (filter) throw new HttpError(502, "filter refused");
      return [{ id: 1, slug: "alpha-tool" }];
    },
  };
  assert.equal((await readFiltered(picky, "deals", { slug: "alpha-tool" })).length, 1);
  assert.deepEqual(calls, ['deals?{"slug":"alpha-tool"}', "deals"]);
  const empty = { async readTable(): Promise<Row[]> { return []; } };
  assert.deepEqual(await readFiltered(empty, "events", { slug: "x" }, true), []);
});

test("the read cache reuses a table read for a minute and drops failed reads", async () => {
  let reads = 0;
  let fail = false;
  let now = 1_000;
  const inner = {
    async readTable(): Promise<Row[]> {
      reads += 1;
      if (fail) throw new HttpError(502, "down");
      return [{ id: reads }];
    },
  };
  const cached = new CachedSource(inner, () => now);
  await cached.readTable("deals");
  await cached.readTable("deals");
  assert.equal(reads, 1);
  await cached.readTable("deals", { slug: "a" });
  assert.equal(reads, 2); // a different filter is a different read
  now += 61_000;
  fail = true;
  await assert.rejects(cached.readTable("deals"));
  fail = false;
  await cached.readTable("deals");
  assert.equal(reads, 4); // the failed read was not cached
});
