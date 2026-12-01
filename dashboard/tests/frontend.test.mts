// Frontend logic tests. No browser, no network, no live read API.

import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import { test } from "node:test";

import { ApiError, getJson, postJson } from "../public/api.js";
import { bindLogin, setGateOpen } from "../public/login.js";
import { investigateView, retryLabel, runInvestigate } from "../public/investigate.js";
import {
  countdownLabel,
  isNewSinceYesterday,
  meterStep,
  presentDeal,
  presentOwned,
  priceChangeSlugs,
  safeHttpUrl,
} from "../public/format.js";
import { nextPoll, POLL_MS } from "../public/poll.js";
import { renderFilters, renderResults } from "../public/render.js";
import {
  applyPatch,
  dealsPath,
  parseState,
  requestsFor,
  serializeState,
} from "../public/urlstate.js";

const NOW = Date.parse("2026-12-01T18:00:00Z");
const ATTACK = "<img src=x onerror=alert(1)>";

class FakeNode {
  constructor(tag) {
    this.tagName = String(tag).toUpperCase();
    this.className = "";
    this.childNodes = [];
    this.attributes = {};
    this.listeners = {};
    this.disabled = false;
    this.type = "";
    this.name = "";
    this._value = "";
    this._text = "";
  }

  set textContent(value) {
    this._text = String(value);
    this.childNodes = [];
  }

  get textContent() {
    if (this.childNodes.length === 0) return this._text;
    return this.childNodes.map((child) => child.textContent).join("");
  }

  set value(value) { this._value = String(value); }
  get value() { return this._value; }

  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return Object.prototype.hasOwnProperty.call(this.attributes, name) ? this.attributes[name] : null; }
  appendChild(node) { this.childNodes.push(node); return node; }
  removeChild(node) {
    const index = this.childNodes.indexOf(node);
    if (index >= 0) this.childNodes.splice(index, 1);
    return node;
  }
  get firstChild() { return this.childNodes[0] || null; }
  addEventListener(type, fn) {
    if (!this.listeners[type]) this.listeners[type] = [];
    this.listeners[type].push(fn);
  }
}

function fakeDoc() {
  return {
    createElement(tag) { return new FakeNode(tag); },
    createElementNS(_ns, tag) { return new FakeNode(tag); },
  };
}

function walk(node, visit) {
  visit(node);
  for (const child of node.childNodes) walk(child, visit);
}

function tagsOf(node) {
  const tags = [];
  walk(node, (item) => tags.push(item.tagName));
  return tags;
}

test("URL state round-trips filters and drops values the API would reject", () => {
  const raw = "?verdict=Buy&min_score=80&status=current&search=alpha%20tool&sort=deadline&page=2&deal=alpha-tool";
  const state = parseState(raw);
  assert.equal(state.view, "deals");
  assert.equal(state.verdict, "Buy");
  assert.equal(state.minScore, "80");
  assert.equal(state.status, "current");
  assert.equal(state.search, "alpha tool");
  assert.equal(state.sort, "deadline");
  assert.equal(state.page, 2);
  assert.equal(state.deal, "alpha-tool");
  assert.deepEqual(parseState(serializeState(state)), state);
  assert.equal(serializeState(parseState(serializeState(state))), serializeState(state));

  const dropped = parseState("?verdict=buy&min_score=101&sort=id&search=" + "a".repeat(81) + "&deal=Nope&page=0&drop=1&limit=1");
  assert.equal(dropped.verdict, "");
  assert.equal(dropped.minScore, "");
  assert.equal(dropped.sort, "");
  assert.equal(dropped.search, "");
  assert.equal(dropped.deal, "");
  assert.equal(dropped.page, 1);
  assert.equal(serializeState(dropped).includes("drop"), false);
  assert.equal(serializeState(dropped).includes("limit"), false);
});

test("Watch 60+ links omit sort so the API can order by score then deadline", () => {
  const state = parseState("?watch60=1&min_score=70&status=gone&search=radar&page=3&deal=beta-radar");
  assert.equal(state.view, "watch");
  assert.equal(state.minScore, "70");
  assert.equal(state.status, "gone");
  assert.equal(state.deal, "beta-radar");
  assert.deepEqual(parseState(serializeState(state)), state);
  const params = new URL("https://dashboard.example" + dealsPath(parseState("?watch60=1"))).searchParams;
  assert.deepEqual([...params.entries()], [["page", "1"], ["limit", "50"], ["watch60", "1"]]);
  const narrowed = new URL("https://dashboard.example" + dealsPath(state)).searchParams;
  assert.equal(narrowed.get("watch60"), "1");
  assert.equal(narrowed.get("min_score"), "70");
  assert.equal(narrowed.get("status"), "gone");
  assert.equal(narrowed.get("search"), "radar");
  assert.equal(narrowed.get("verdict"), null);
  assert.equal(narrowed.get("sort"), null);
  const blocked = parseState("?watch60=1&verdict=Buy");
  assert.equal(blocked.view, "watch");
  assert.equal(blocked.verdict, "");
  assert.equal(new URL("https://dashboard.example" + dealsPath(blocked)).searchParams.get("verdict"), null);
  const requests = requestsFor(parseState("?watch60=1&deal=alpha-tool"));
  assert.deepEqual(requests.map((item) => item.path), [
    "/api/deals?page=1&limit=50&watch60=1",
    "/api/events?kind=price_change&limit=100&page=1",
    "/api/deal/alpha-tool",
  ]);
});

test("active, gone, owned, and runs queries stay inside the read API", () => {
  const gone = parseState("?gone=1&search=beta");
  assert.equal(gone.status, "gone");
  assert.equal(serializeState(gone).includes("gone="), false);
  assert.match(dealsPath(gone), /status=gone/);
  const conflict = parseState("?status=current&gone=1");
  assert.equal(conflict.status, "");
  assert.equal(dealsPath(conflict).includes("status="), false);

  const owned = parseState("?view=owned&watch60=1&verdict=Buy&page=2");
  assert.equal(owned.view, "owned");
  assert.equal(owned.verdict, "");
  assert.deepEqual(requestsFor(owned).map((item) => item.path), ["/api/owned?page=2&limit=100"]);

  const runs = parseState("?view=runs&run_trigger=backfill&kind=price_change&epage=2");
  assert.equal(runs.runTrigger, "backfill");
  assert.deepEqual(requestsFor(runs).map((item) => item.path), [
    "/api/runs?page=1&limit=50&run_trigger=backfill",
    "/api/events?page=2&limit=50&kind=price_change",
  ]);
  const badTrigger = parseState("?view=runs&run_trigger=cron&kind=nope");
  assert.equal(badTrigger.runTrigger, "");
  assert.equal(badTrigger.kind, "");
});

test("filter edits reset the page and reject a bad min score", () => {
  const state = parseState("?verdict=Watch&page=4");
  const next = applyPatch(state, { search: "alpha", minScore: "60" });
  assert.equal(next.error, null);
  assert.equal(next.state.page, 1);
  assert.equal(next.state.search, "alpha");
  assert.equal(next.state.verdict, "Watch");
  const bad = applyPatch(state, { minScore: "101" });
  assert.match(bad.error, /Min score/);
  assert.equal(bad.state.page, 4);
  const deal = applyPatch(state, { deal: "alpha-tool" });
  assert.equal(deal.state.page, 4);
  assert.equal(deal.state.deal, "alpha-tool");
  assert.equal(applyPatch(state, { deal: "../admin" }).state.deal, "");
});

test("formatting, link checks, badges, and owned fields stay safe", () => {
  assert.equal(safeHttpUrl("https://appsumo.com/products/alpha-tool/"), "https://appsumo.com/products/alpha-tool/");
  assert.equal(safeHttpUrl("http://example.com/vendor"), "http://example.com/vendor");
  assert.equal(safeHttpUrl("javascript:alert(1)"), null);
  assert.equal(safeHttpUrl("data:text/html,hi"), null);
  assert.equal(safeHttpUrl("//appsumo.com/products/alpha"), null);
  assert.equal(safeHttpUrl("https://a:b@appsumo.com/products/alpha"), null);
  assert.equal(safeHttpUrl("https://appsumo.com/a\nb"), null);
  assert.equal(countdownLabel("2026-12-03T18:00:00Z", NOW), "in 2 days");
  assert.equal(countdownLabel(null, NOW), "No deadline");
  assert.equal(isNewSinceYesterday("2026-12-01", NOW), true);
  assert.equal(isNewSinceYesterday("2026-11-29", NOW), false);
  assert.equal(isNewSinceYesterday("2026-12-01T00:00:00Z", NOW), true);
  assert.equal(isNewSinceYesterday("2026-11-30T00:00:00Z", NOW), false);
  assert.equal(meterStep(2.5, 5), 50);
  assert.equal(meterStep(null, 5), 0);

  const slugs = priceChangeSlugs({
    events: [
      { slug: "alpha-tool", kind: "price_change", at: "2026-11-25T18:00:00Z" },
      { slug: "old-tool", kind: "price_change", at: "2026-11-01T18:00:00Z" },
      { slug: "beta-radar", kind: "ended", at: "2026-12-01T18:00:00Z" },
    ],
  }, NOW);
  assert.deepEqual([...slugs], ["alpha-tool"]);

  const presented = presentDeal({
    slug: "alpha-tool",
    name: ATTACK,
    url: "javascript:alert(1)",
    browse_status: "current",
    first_seen_at: "2026-12-01T12:00:00Z",
    price: 59,
    latest_score: { v7_verdict: "Watch", v7_score: 70.5, runtime_note: "needs_local_runtime" },
  }, slugs, NOW);
  assert.equal(presented.name, ATTACK);
  assert.equal(presented.url, null);
  assert.equal(presented.isNew, true);
  assert.equal(presented.priceChanged, true);
  assert.equal(presented.score, "70.5");

  const owned = presentOwned({
    name: "Alpha",
    purchase_date: null,
    refund_by: "",
    codes_count: 2,
    codes: "LEAKCODE",
    auth: "secret-auth",
    sign_in_methods: "magic",
    access_notes: "private note",
  }, NOW);
  assert.equal(owned.purchase_date, "unknown");
  assert.equal(owned.refund_by, "unknown");
  assert.equal(owned.refund_countdown, "unknown");
  assert.equal(owned.codes_count, "2");
  assert.equal(Object.hasOwn(owned, "codes"), false);
  assert.equal(Object.hasOwn(owned, "auth"), false);
  assert.equal(JSON.stringify(owned).includes("LEAKCODE"), false);
  const dated = presentOwned({ name: "Beta", refund_by: "2026-12-11T18:00:00Z", purchase_date: "2026-11-01" }, NOW);
  assert.equal(dated.purchase_date, "2026-11-01");
  assert.match(dated.refund_countdown, /^in /);
});

test("rendered markup puts untrusted text in text nodes and wires Investigate", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {}, investigate() {} };
  const state = parseState("?watch60=1&deal=alpha-tool");
  renderFilters(doc, doc.createElement("div"), state, actions);
  renderResults(doc, root, state, {
    deals: {
      page: 1,
      limit: 50,
      total: 1,
      deals: [{
        slug: "alpha-tool",
        name: ATTACK,
        url: "javascript:alert(1)",
        vendor_url: "https://vendor.example/tool",
        browse_status: "current",
        latest_score: {
          v7_verdict: "Watch",
          v7_score: 70,
          ROUTE: 5,
          H90_0_90d: 80,
          verdict_basis: ATTACK,
        },
      }],
    },
    priceEvents: { events: [] },
    deal: {
      deal: { slug: "alpha-tool", name: ATTACK, url: "javascript:alert(1)", vendor_url: "https://vendor.example/tool" },
      latest_score: { v7_verdict: "Watch", v7_score: 70, ROUTE: 5 },
      scores: [{ scored_at: "2026-12-01T00:00:00Z", run_id: "r1", v7_verdict: "Watch", v7_score: 70, is_latest: true }],
      deal_details: {
        reviews_summary: ATTACK,
        top_reviews_json: JSON.stringify([{ title: ATTACK, rating: 5, text: "ok" }]),
        qa_red_flags_json: JSON.stringify([ATTACK]),
        v6_why: ATTACK,
        v6_argue_against: "because",
      },
      price_history: [{ observed_at: "2026-12-01T00:00:00Z", price: 59, plus_price: 49, run_id: "r1" }],
      events: [{ at: "2026-12-01T00:00:00Z", kind: "price_change", slug: "alpha-tool", note: ATTACK }],
    },
  }, actions);

  assert.equal(root.getAttribute("data-view"), "watch");
  assert.equal(root.textContent.includes("Watch 60+"), true);
  assert.equal(root.textContent.includes(ATTACK), true);
  assert.equal(root.textContent.includes("v7 breakdown"), true);
  assert.equal(root.textContent.includes("Score history"), true);
  assert.equal(root.textContent.includes("Reviews summary"), true);
  assert.equal(root.textContent.includes("Q&A red flags"), true);
  assert.equal(root.textContent.includes("v6 notes"), true);
  assert.equal(root.textContent.includes("Price history"), true);
  assert.equal(root.textContent.includes("Re-fetch this deal from its public AppSumo page."), true);
  assert.equal(root.textContent.includes("Investigate is off until Phase 5."), false);
  const tags = tagsOf(root);
  assert.equal(tags.includes("IMG"), false);
  assert.equal(tags.includes("SCRIPT"), false);
  assert.equal(tags.includes("TABLE"), true);
  assert.equal(tags.includes("ARTICLE"), true);
  let investigate = 0;
  walk(root, (node) => {
    for (const [name, value] of Object.entries(node.attributes)) {
      assert.equal(name.toLowerCase().startsWith("on"), false, name);
      if (name === "style") assert.fail("inline style attribute");
      if (name === "href") assert.match(value, /^https?:\/\//);
    }
    if (node.tagName === "BUTTON" && node.textContent === "Investigate") {
      investigate += 1;
      assert.equal(node.disabled, false);
      assert.equal(node.getAttribute("aria-disabled"), null);
      assert.equal(node.listeners.click.length, 1);
    }
  });
  assert.equal(investigate, 1);
  let vendorHref = false;
  walk(root, (node) => {
    if (node.getAttribute("href") === "https://vendor.example/tool") vendorHref = true;
  });
  assert.equal(vendorHref, true);

  const ownedRoot = doc.createElement("div");
  renderResults(doc, ownedRoot, parseState("?view=owned"), {
    owned: {
      page: 1,
      limit: 100,
      total: 1,
      owned_tools: [{
        name: ATTACK,
        purchase_date: null,
        refund_by: null,
        codes_count: 1,
        codes: "LEAKCODE",
        auth: "secret-auth",
        appsumo_url: "javascript:alert(1)",
      }],
    },
  }, actions);
  assert.equal(ownedRoot.textContent.includes("unknown"), true);
  assert.equal(ownedRoot.textContent.includes("LEAKCODE"), false);
  assert.equal(ownedRoot.textContent.includes("secret-auth"), false);
  assert.equal(ownedRoot.textContent.includes("javascript:"), false);
  walk(ownedRoot, (node) => {
    assert.equal(node.tagName === "A" && node.getAttribute("href") != null && !/^https?:\/\//.test(node.getAttribute("href")), false);
  });

  const runsRoot = doc.createElement("div");
  renderResults(doc, runsRoot, parseState("?view=runs&run_trigger=schedule"), {
    runs: {
      page: 1,
      limit: 50,
      total: 1,
      runs: [{
        run_id: "99",
        workflow: "appsumo-prefilter-shadow.yml",
        run_trigger: "schedule",
        started_at: "2026-12-01T11:00:00Z",
        finished_at: "2026-12-01T11:02:00Z",
        ok: true,
        new_count: 3,
        changed_count: 1,
      }],
    },
    events: {
      page: 1,
      limit: 50,
      total: 1,
      events: [{ at: "2026-12-01T11:02:00Z", kind: "new_deal", slug: "alpha-tool", run_id: "99" }],
    },
  }, actions);
  assert.equal(runsRoot.textContent.includes("schedule"), true);
  assert.equal(runsRoot.textContent.includes("ok"), true);
  assert.equal(runsRoot.textContent.includes("new_deal"), true);
});

test("poll waits 60 seconds and stays idle while paused or hidden", () => {
  assert.equal(POLL_MS, 60000);
  assert.equal(nextPoll({ paused: false, hidden: false }), 60000);
  assert.equal(nextPoll({ paused: true, hidden: false }), null);
  assert.equal(nextPoll({ paused: false, hidden: true }), null);
});

test("the static shell satisfies the page CSP and the card layout", () => {
  const publicDir = new URL("../public/", import.meta.url);
  const html = readFileSync(new URL("index.html", publicDir), "utf8");
  const css = readFileSync(new URL("styles.css", publicDir), "utf8");
  const scripts = html.match(/<script\b[^>]*>/gi) || [];
  assert.deepEqual(scripts, ['<script type="module" src="/app.js">']);
  assert.equal(html.includes("login-gate"), false);
  assert.equal(html.includes("login-form"), false);
  assert.equal(html.includes("login-passcode"), false);
  assert.equal(html.includes("id=\"logout\""), false);
  assert.equal(html.includes("Passcode"), false);
  assert.equal(html.includes("onclick="), false);
  assert.equal(html.includes("<style"), false);
  assert.equal(/\sstyle\s*=/i.test(html), false);
  assert.match(html, /name="viewport"/);
  assert.match(html, /href="\/\?watch60=1"/);
  assert.match(html, /href="\/styles\.css"/);
  assert.equal(html.includes("NCB_"), false);
  assert.equal(html.includes("Bearer"), false);
  assert.equal(/https?:\/\//.test(html), false);

  assert.equal(/@import|url\(\s*['"]?https?:/i.test(css), false);
  const block = css.slice(css.lastIndexOf("@media (max-width: 640px)"));
  assert.match(block, /\.data-table\s*\{[^}]*display:\s*none/);
  assert.match(block, /\.cards\s*\{[^}]*display:\s*grid/);
  assert.match(block, /\.touch\s*\{[^}]*min-height:\s*44px/);

  const names = readdirSync(publicDir).filter((name) => name.endsWith(".js"));
  assert.ok(names.includes("app.js"));
  for (const name of names) {
    const source = readFileSync(new URL(name, publicDir), "utf8");
    assert.equal(/innerHTML|outerHTML|insertAdjacentHTML|document\.write|eval\(|new Function/.test(source), false, name);
    assert.equal(source.includes("NCB_"), false, name);
    assert.equal(source.includes("Bearer"), false, name);
  }
  const app = readFileSync(new URL("app.js", publicDir), "utf8");
  assert.match(app, /visibilitychange/);
  assert.equal(app.includes("login.js"), false);
  assert.equal(app.includes("showLogin"), false);
  assert.equal(app.includes("Enter the dashboard passcode"), false);
  assert.equal(/actions\.investigate|runInvestigate/.test(app), false);
  assert.match(app, /document\.hidden/);
  assert.equal(app.includes("location.reload"), false);
  const api = readFileSync(new URL("api.js", publicDir), "utf8");
  const stateSource = readFileSync(new URL("urlstate.js", publicDir), "utf8");
  assert.match(api, /\/api\//);
  assert.match(stateSource, /\/api\/deals\?/);
  assert.match(stateSource, /watch60/);
});

test("the live actions shape does not render an Investigate button", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  const deal = {
    deal: { slug: "alpha-tool", name: "Alpha", url: "https://appsumo.com/products/alpha-tool/" },
    latest_score: { v7_verdict: "Watch", v7_score: 70 },
    scores: [],
    deal_details: null,
    price_history: [],
    events: [],
  };
  renderResults(doc, root, parseState("?deal=alpha-tool"), { deals: { page: 1, limit: 50, total: 0, deals: [] }, priceEvents: { events: [] }, deal }, actions);
  assert.equal(root.textContent.includes("Investigate"), false);
  assert.equal(root.textContent.includes("Re-fetch this deal from its public AppSumo page."), false);
  let buttons = 0;
  walk(root, (node) => {
    if (node.tagName === "BUTTON" && String(node.textContent).includes("Investigate")) buttons += 1;
  });
  assert.equal(buttons, 0);
});

test("the login overlay uses textContent and does not keep the passcode on screen", async () => {
  const message = { textContent: "" };
  const input = { value: "pw-phase6-sentry-value" };
  let posted = "";
  const original = globalThis.fetch;
  globalThis.fetch = (async (_url, init) => {
    posted = init.body;
    return Response.json({ error: "nope pw-phase6-sentry-value" }, { status: 401 });
  });
  try {
    const form = {
      listeners: {},
      addEventListener(type, fn) { this.listeners[type] = fn; },
    };
    bindLogin(form, { input, message, onSuccess() { throw new Error("should not unlock"); } });
    const event = { defaultPrevented: false, preventDefault() { this.defaultPrevented = true; } };
    await form.listeners.submit(event);
    assert.equal(event.defaultPrevented, true);
    assert.equal(JSON.parse(posted).passcode, "pw-phase6-sentry-value");
    assert.equal(input.value, "");
    assert.equal(message.textContent, "Sign-in was not accepted.");
    assert.equal(message.textContent.includes("pw-phase6-sentry-value"), false);
    const gate = { hidden: true };
    setGateOpen(gate, true);
    assert.equal(gate.hidden, false);
    setGateOpen(gate, false);
    assert.equal(gate.hidden, true);
  } finally {
    globalThis.fetch = original;
  }
});

test("the API client refuses non-API paths and surfaces an error string", async () => {
  await assert.rejects(getJson("https://example.com/api/deals"), /API path/);
  const original = globalThis.fetch;
  globalThis.fetch = (async () => Response.json({ error: "<script>alert(1)</script>" }, { status: 400 })) ;
  try {
    await assert.rejects(getJson("/api/deals?watch60=1"), (err) => {
      assert.ok(err instanceof Error);
      assert.equal(err.message, "<script>alert(1)</script>");
      return true;
    });
  } finally {
    globalThis.fetch = original;
  }
});

function investigateButton(root) {
  let found = null;
  walk(root, (node) => {
    if (node.tagName === "BUTTON" && (node.textContent === "Investigate" || node.textContent === "Investigating\u2026")) {
      found = node;
    }
  });
  return found;
}

test("Investigate button posts the slug and shows pending, success, cooldown, and error as text", async () => {
  const idle = investigateView(null);
  assert.equal(idle.disabled, false);
  assert.equal(idle.label, "Investigate");
  const pendingView = investigateView({ phase: "pending", message: "Investigate requested. Waiting for a fresh fetch." });
  assert.equal(pendingView.disabled, true);
  assert.equal(pendingView.label, "Investigating\u2026");
  assert.match(retryLabel(90), /2 minutes/);

  const doc = fakeDoc();
  const root = doc.createElement("div");
  let posted = null;
  const actions = {
    openDeal() {},
    closeDeal() {},
    setPage() {},
    setEpage() {},
    apply() {},
    investigate(slug, baseline) { posted = { slug, baseline }; },
  };
  const deal = {
    deal: { slug: "alpha-tool", name: "Alpha", url: "https://appsumo.com/products/alpha-tool/", last_fetched_at: "2026-12-01T00:00:00Z" },
    latest_score: { v7_verdict: "Watch", v7_score: 70 },
    scores: [],
    deal_details: null,
    price_history: [],
    events: [],
  };
  renderResults(doc, root, parseState("?deal=alpha-tool"), { deals: { page: 1, limit: 50, total: 0, deals: [] }, priceEvents: { events: [] }, deal }, actions);
  const button = investigateButton(root);
  assert.ok(button);
  assert.equal(button.disabled, false);
  button.listeners.click[0]();
  assert.deepEqual(posted, { slug: "alpha-tool", baseline: "2026-12-01T00:00:00Z" });

  const phases = [];
  let clock = 0;
  const success = await runInvestigate({
    slug: "alpha-tool",
    baseline: "2026-12-01T00:00:00Z",
    timeoutMs: 1000,
    pollMs: 400,
    now: () => clock,
    wait: async (ms) => { clock += ms; },
    post: async (slug) => ({ ok: true, slug }),
    loadDeal: async () => ({ deal: { last_fetched_at: "2026-12-01T01:00:00Z" } }),
    onUpdate: (next) => phases.push(next.phase),
  });
  assert.equal(success, "success");
  assert.deepEqual(phases, ["pending", "success"]);

  const cooled = [];
  const cooldown = await runInvestigate({
    slug: "alpha-tool",
    baseline: "",
    post: async () => { throw new ApiError("This deal was investigated in the last 10 minutes.", 429, 125); },
    loadDeal: async () => { throw new Error("should not poll"); },
    onUpdate: (next) => cooled.push(next),
  });
  assert.equal(cooldown, "cooldown");
  assert.equal(cooled.at(-1).phase, "cooldown");
  assert.match(cooled.at(-1).message, /10 minutes/);
  assert.match(cooled.at(-1).message, /3 minutes/);

  const failed = [];
  const error = await runInvestigate({
    slug: "alpha-tool",
    baseline: "",
    post: async () => { throw new ApiError(ATTACK, 503, null); },
    loadDeal: async () => ({}),
    onUpdate: (next) => failed.push(next),
  });
  assert.equal(error, "error");
  assert.equal(failed.at(-1).message, ATTACK);

  let polls = 0;
  let t = 0;
  const timed = await runInvestigate({
    slug: "alpha-tool",
    baseline: "same",
    timeoutMs: 1000,
    pollMs: 400,
    now: () => t,
    wait: async (ms) => { t += ms; },
    post: async () => ({ ok: true }),
    loadDeal: async () => { polls += 1; return { deal: { last_fetched_at: "same" } }; },
    onUpdate: () => {},
  });
  assert.equal(timed, "timeout");
  assert.ok(polls >= 1);

  const statusRoot = doc.createElement("div");
  renderResults(doc, statusRoot, parseState("?deal=alpha-tool"), {
    deals: { page: 1, limit: 50, total: 0, deals: [] },
    priceEvents: { events: [] },
    deal,
    investigate: { phase: "error", message: ATTACK },
  }, actions);
  assert.equal(statusRoot.textContent.includes(ATTACK), true);
  assert.equal(tagsOf(statusRoot).includes("IMG"), false);
  const busy = investigateButton(statusRoot);
  assert.equal(busy.disabled, false);

  const waitRoot = doc.createElement("div");
  renderResults(doc, waitRoot, parseState("?deal=alpha-tool"), {
    deals: { page: 1, limit: 50, total: 0, deals: [] },
    priceEvents: { events: [] },
    deal,
    investigate: { phase: "pending", message: "Investigate requested. Waiting for a fresh fetch." },
  }, actions);
  const waiting = investigateButton(waitRoot);
  assert.equal(waiting.disabled, true);
  assert.equal(waiting.getAttribute("aria-busy"), "true");
  assert.equal(waiting.listeners.click, undefined);
  assert.equal(waitRoot.textContent.includes("Waiting for a fresh fetch."), true);

  const coolRoot = doc.createElement("div");
  renderResults(doc, coolRoot, parseState("?deal=alpha-tool"), {
    deals: { page: 1, limit: 50, total: 0, deals: [] },
    priceEvents: { events: [] },
    deal,
    investigate: { phase: "cooldown", message: "Try again in 9 minutes." },
  }, actions);
  const cooling = investigateButton(coolRoot);
  assert.equal(cooling.disabled, true);
  assert.equal(coolRoot.textContent.includes("Try again in 9 minutes."), true);

  const original = globalThis.fetch;
  globalThis.fetch = (async (_url, init) => {
    assert.equal(init.method, "POST");
    assert.deepEqual(JSON.parse(init.body), { slug: "alpha-tool" });
    return Response.json({ error: "This deal was investigated in the last 10 minutes.", retry_after_seconds: 30 }, { status: 429 });
  });
  try {
    await assert.rejects(postJson("/api/investigate", { slug: "alpha-tool" }), (err) => {
      assert.ok(err instanceof ApiError);
      assert.equal(err.status, 429);
      assert.equal(err.retryAfterSeconds, 30);
      return true;
    });
    await assert.rejects(postJson("https://example.com/api/investigate", { slug: "alpha-tool" }), /API path/);
  } finally {
    globalThis.fetch = original;
  }
});

test("v8.1 cards show verdict, tiers, credits, Day-60 unlock, stream, and runtime as a label", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const filters = doc.createElement("div");
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  const state = parseState("?v8_verdict=Buy&runtime=local_only&stream=smb_whitelabel&resale=1&delayed_unlock=1&sort=v8&deal=alpha-tool");
  assert.equal(state.v8Verdict, "Buy");
  assert.equal(state.resale, "yes");
  assert.deepEqual(parseState(serializeState(state)), state);
  const path = new URL("https://dashboard.example" + dealsPath(state)).searchParams;
  assert.equal(path.get("v8_verdict"), "Buy");
  assert.equal(path.get("runtime"), "local_only");
  assert.equal(path.get("resale"), "1");
  assert.equal(path.get("delayed_unlock"), "1");
  assert.equal(parseState("?v8_verdict=Maybe&runtime=desktop").v8Verdict, "");
  renderFilters(doc, filters, state, actions);
  for (const label of ["v8.1 verdict", "Stream", "Runtime (label)", "Resale tier", "Day-60 unlock", "v8.1 verdict, then score"]) {
    assert.equal(filters.textContent.includes(label), true, label);
  }
  const v8 = {
    v8_verdict: "Buy",
    v8_score: 81.7,
    confidence: "Proven",
    why: "v8 81.7; FLAG resale",
    best_own_use_tier: "License Tier 3 $193.59",
    best_resale_tier: "License Tier 5 $971.19",
    credit_model: "monthly_refill+one_time+delayed_unlock",
    delayed_unlock: true,
    runtime_model: "local_only",
    top_stream: "white_label_saas_ladder",
    opportunity: "smb_whitelabel",
    potential_streams: "white_label_saas_ladder 5: e.g. $49/mo: white-label | local_rank_and_rent 4.5: rank and rent",
    h90: 80,
    route_score: 4,
  };
  renderResults(doc, root, state, {
    deals: {
      page: 1,
      limit: 50,
      total: 2,
      v8_available: true,
      deals: [
        { slug: "alpha-tool", name: "Alpha", latest_score: { v7_verdict: "Watch", v7_score: 70 }, latest_v8: v8 },
        { slug: "plain-tool", name: "Plain", latest_score: { v7_verdict: "Skip", v7_score: 20 }, latest_v8: { ...v8, best_resale_tier: null, delayed_unlock: false, runtime_model: "cloud", credit_model: "unlimited", v8_verdict: "Verify" } },
      ],
    },
    priceEvents: { events: [] },
    deal: { deal: { slug: "alpha-tool", name: "Alpha" }, latest_score: { v7_verdict: "Watch", v7_score: 70 }, latest_v8: v8, scores: [], price_history: [], events: [] },
  }, actions);
  const text = root.textContent;
  for (const part of ["81.7", "License Tier 3 $193.59", "License Tier 5 $971.19", "Day-60 unlock", "Runs locally", "White label saas ladder", "Smb whitelabel", "Monthly refill + one time", "v8.1 score", "Potential streams", "Local rank and rent 4.5: rank and rent", "Verify", "Unlimited"]) {
    assert.equal(text.includes(part), true, part);
  }
  const cards = [];
  walk(root, (node) => {
    if (node.tagName === "ARTICLE" && node.getAttribute("data-slug")) cards.push(node);
  });
  assert.equal(cards.length, 2);
  assert.equal(cards[0].textContent.includes("Resale tier"), true);
  assert.equal(cards[1].textContent.includes("Resale tier"), false);
  assert.equal(cards[1].textContent.includes("Day-60"), false);
  const pills = [];
  walk(root, (node) => {
    if (typeof node.className === "string" && node.className.startsWith("pill pill-")) pills.push(node.className);
  });
  assert.equal(pills.includes("pill pill-buy"), true);
  assert.equal(pills.includes("pill pill-verify"), true);
  walk(root, (node) => {
    for (const name of Object.keys(node.attributes)) assert.equal(name.toLowerCase().startsWith("on"), false, name);
  });
});
