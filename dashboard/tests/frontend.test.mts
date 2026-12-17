// Frontend logic tests. No browser, no network, no live read API.

import assert from "node:assert/strict";
import { readdirSync, readFileSync } from "node:fs";
import { test } from "node:test";

import { ApiError, getJson, postJson } from "../public/api.js";
import { bindLogin, setGateOpen } from "../public/login.js";
import { investigateView, retryLabel, runInvestigate } from "../public/investigate.js";
import {
  forgetHide,
  materialSignature,
  readHidden,
  reconcileHidden,
  rememberHide,
  writeHidden,
} from "../public/hidden-state.js";
import {
  angleLine,
  apiBadge,
  cardAngle,
  humanize,
  countdownLabel,
  creditChip,
  isListable,
  isNewSinceYesterday,
  parseTier,
  presentDeal,
  presentOwned,
  priceChangeSlugs,
  riskLines,
  safeHttpUrl,
  unlockName,
  unlockText,
  verifyTrail,
  dossierHref,
  whatItDoes,
  clampCardSummary,
  draftQuestion,
  openQuestions,
  parseQa,
  questionsUrl,
} from "../public/format.js";
import { nextPoll, POLL_MS } from "../public/poll.js";
import { renderDealDialog, renderFilterSheet, renderFilters, renderResults } from "../public/render.js";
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


test("poll waits 60 seconds and stays idle while paused or hidden", () => {
  assert.equal(POLL_MS, 60000);
  assert.equal(nextPoll({ paused: false, hidden: false }), 60000);
  assert.equal(nextPoll({ paused: true, hidden: false }), null);
  assert.equal(nextPoll({ paused: false, hidden: true }), null);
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

test("Investigate helpers show pending, success, cooldown, and error as text", async () => {
  const idle = investigateView(null);
  assert.equal(idle.disabled, false);
  assert.equal(idle.label, "Investigate");
  const pendingView = investigateView({ phase: "pending", message: "Investigate requested. Waiting for a fresh fetch." });
  assert.equal(pendingView.disabled, true);
  assert.equal(pendingView.label, "Investigating\u2026");
  assert.match(retryLabel(90), /2 minutes/);

  // The live Detail drawer has no Investigate button (spec v8.2); the helper flow is still tested below.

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
});

function v8(extra = {}) {
  return {
    model: "v8.2", scoring_version: "v8.2", api_verify_state: "verified", v8_verdict: "Buy", v8_score: 88.4,
    api_status: "api_and_mcp", api_score: 4.5, api_unlock_tier: "1 Code", api_tier_price: 49,
    api_note: "REST endpoints on all paid tiers", api_source: "https://vendor.example/docs/api",
    api_verified_at: "2026-12-02", api_ltd_access: "confirmed", runtime_model: "cloud",
    credit_model: "monthly_refill", best_own_use_tier: "7 Codes $221.13", best_resale_tier: "Agency $161.19",
    entry_tier: "1 Code $31.59", best_value_tier: "7 Codes $221.13", minimum_viable_tier: "7 Codes $221.13",
    resale_signal: "weak", potential_streams: "affiliate_sites 4.5: auto-published content with affiliate links | rtm_ops 4: run ops for clients",
    top_stream: "affiliate_sites", opportunity: "rtm_ops", confidence: "Proven", reviews: 172,
    why: "v8 88.4; FLAG vendor has an API/MCP/webhook but the AppSumo page does not say the lifetime deal includes it: ask the founder before buying",
    h90: 80, h12: 70, h36: 60, gap: 4, potential: 4, produce: 3, passive: 4, econ: 3, proof: 4, risk: 4, breadth: 3,
    ...extra,
  };
}

function deal(slug, extra = {}, v8extra = {}) {
  return { slug, name: slug, url: "https://appsumo.com/products/" + slug + "/", browse_status: "current", latest_v8: v8(v8extra), ...extra };
}

test("URL state round-trips v8.2 filters and drops values the API would reject", () => {
  const raw = "?v8_verdict=Buy&api_status=mcp&min_score=80&status=all&search=alpha%20tool&sort=api&page=2&deal=alpha-tool";
  const state = parseState(raw);
  assert.equal(state.view, "deals");
  assert.equal(state.v8Verdict, "Buy");
  assert.equal(state.apiStatus, "mcp");
  assert.equal(state.minScore, "80");
  assert.equal(state.status, "all");
  assert.equal(state.sort, "api");
  assert.equal(state.page, 2);
  assert.equal(state.deal, "alpha-tool");
  assert.deepEqual(parseState(serializeState(state)), state);
  const params = new URL("https://dashboard.example" + dealsPath(state)).searchParams;
  assert.equal(params.get("api_status"), "mcp");
  assert.equal(params.get("status"), null);
  assert.equal(params.get("sort"), "api");
  assert.equal(params.get("limit"), "48");

  const dropped = parseState("?api_status=unknown&sort=rank&min_score=101&search=" + "a".repeat(81) + "&deal=Nope&page=0&drop=1");
  assert.equal(dropped.apiStatus, "");
  assert.equal(dropped.sort, "");
  assert.equal(dropped.minScore, "");
  assert.equal(dropped.search, "");
  assert.equal(dropped.deal, "");
  assert.equal(parseState("?sort=score_asc").sort, "");
  assert.equal(new URL("https://dashboard.example" + dealsPath(dropped)).searchParams.get("status"), "current");
});

test("old v7 links map to v8.2 and never error", () => {
  const watch = parseState("?watch60=1");
  assert.equal(watch.view, "deals");
  assert.equal(watch.v8Verdict, "Watch");
  assert.equal(watch.minScore, "60");
  assert.equal(serializeState(watch).includes("watch60"), false);
  const v7 = parseState("?verdict=Buy");
  assert.equal(serializeState(v7), "");
  assert.deepEqual(requestsFor(parseState("?deal=alpha-tool")).map((r) => r.path), [
    "/api/deals?page=1&limit=48&status=current",
    "/api/events?kind=price_change&limit=100&page=1",
    "/api/hidden",
  ]);
  const mobile = parseState("");
  mobile.limit = 24;
  assert.match(dealsPath(mobile), /limit=24/);
  const owned = parseState("?view=owned&watch60=1&page=2");
  assert.equal(owned.view, "owned");
  assert.deepEqual(requestsFor(owned).map((item) => item.path), ["/api/owned?page=2&limit=100"]);
  const runs = parseState("?view=runs&run_trigger=backfill&kind=price_change&epage=2");
  assert.deepEqual(requestsFor(runs).map((item) => item.path), [
    "/api/runs?page=1&limit=48&run_trigger=backfill",
    "/api/events?page=2&limit=50&kind=price_change",
  ]);
});

test("filter edits reset the page and reject bad values", () => {
  const state = parseState("?v8_verdict=Watch&page=4");
  const next = applyPatch(state, { search: "alpha", minScore: "60", apiStatus: "no_api" });
  assert.equal(next.error, null);
  assert.equal(next.state.page, 1);
  assert.equal(next.state.apiStatus, "no_api");
  assert.equal(next.state.v8Verdict, "Watch");
  assert.match(applyPatch(state, { minScore: "101" }).error, /Min score/);
  assert.ok(applyPatch(state, { apiStatus: "unknown" }).error);
  const deal = applyPatch(state, { deal: "alpha-tool" });
  assert.equal(deal.state.page, 4);
  assert.equal(applyPatch(state, { deal: "../admin" }).state.deal, "");
});

test("v8.2 format helpers: tiers, API badge, credit chips, angle, risks, listability", () => {
  assert.deepEqual(parseTier("7 Codes $221.13"), { name: "7 Codes", price: 221.13 });
  assert.deepEqual(parseTier("Agency $1,161"), { name: "Agency", price: 1161 });
  assert.deepEqual(parseTier("Lifetime plan"), { name: "Lifetime plan", price: null });
  assert.equal(parseTier(null), null);
  const labels = ["api_and_mcp", "api", "mcp", "webhook_only", "no_api"].map((s) => apiBadge(s).label);
  assert.deepEqual(labels, ["API + MCP", "API", "MCP", "Webhooks only", "No API"]);
  for (const junk of ["unknown", "Unknown", "", null, undefined, "api ", 3]) assert.equal(apiBadge(junk), null);
  assert.deepEqual(creditChip("monthly_refill+delayed_unlock"), { label: "Day-60 unlock", tone: "warn" });
  assert.deepEqual(creditChip("expiring_pool"), { label: "Expiring credits", tone: "warn" });
  assert.deepEqual(creditChip("one_time_pool"), { label: "One-time credits", tone: "warn" });
  assert.deepEqual(creditChip("unclear_capacity"), { label: "Credits unclear", tone: "warn" });
  assert.deepEqual(creditChip("monthly_refill+one_time"), { label: "Refill + one-time", tone: "neutral" });
  assert.deepEqual(creditChip("byok"), { label: "Bring your own key", tone: "neutral" });
  for (const quiet of ["monthly_refill", "feature_license", "unlimited", "", null]) assert.equal(creditChip(quiet), null);
  const warn = console.warn;
  let logged = 0;
  console.warn = () => { logged += 1; };
  assert.equal(creditChip("mystery_pool"), null);
  console.warn = warn;
  assert.equal(logged, 1);
  assert.equal(unlockText(v8()), "1 Code, $49");
  assert.equal(unlockText(v8({ api_unlock_tier: "Tier 1 (assumed: page does not state the tier)" })), "Any paid tier");
  assert.equal(unlockText(v8({ api_status: "no_api" })), "");
  assert.equal(angleLine(v8()), "Affiliate sites: auto-published content with affiliate links");
  assert.equal(angleLine(v8({ potential_streams: "", top_stream: null, opportunity: null })), "");
  assert.equal(angleLine(v8({ potential_streams: "", top_stream: "rtm_ops", opportunity: "smb_whitelabel" })), "RTM ops, SMB white label");
  assert.deepEqual(riskLines(v8({ why: "v8 56; also caps Watch: Unproven (0 reviews) -> buy only rec tier inside refund window; cap->Watch: browser/UI-only route; LABEL runtime local" })),
    ["No reviews yet. If you buy, take only the recommended tier and stay inside the refund window.", "Only works through a web page, not an API."]);
  assert.equal(isListable(v8()), true);
  assert.equal(isListable(v8({ model: "v8.1" })), false);
  assert.equal(isListable(v8({ api_verify_state: "pending" })), false);
  assert.equal(isListable(v8({ api_status: "unknown" })), false);
  assert.equal(safeHttpUrl("javascript:alert(1)"), null);
  assert.equal(countdownLabel("2026-12-03T18:00:00Z", NOW), "in 2 days");
  assert.equal(isNewSinceYesterday("2026-12-01", NOW), true);
  const slugs = priceChangeSlugs({ events: [{ slug: "alpha-tool", kind: "price_change", at: "2026-11-25T18:00:00Z" }] }, NOW);
  const presented = presentDeal(deal("alpha-tool", { name: ATTACK, url: "javascript:alert(1)", first_seen_at: "2026-12-01T12:00:00Z" }), slugs, NOW);
  assert.equal(presented.name, ATTACK);
  assert.equal(presented.url, null);
  assert.equal(presented.isNew, true);
  assert.equal(presented.priceChanged, true);
  assert.equal(presented.v8.score, "88.4");
  const owned = presentOwned({ name: "Alpha", purchase_date: null, refund_by: "", codes_count: 2, codes: "LEAKCODE", auth: "x" }, NOW);
  assert.equal(owned.purchase_date, "not recorded");
  assert.equal(Object.hasOwn(owned, "codes"), false);
});

test("cards: only verified v8.2 rows render, with API badge, price, warning, and no v6/v7 text", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const opened = [];
  const actions = { openDeal(s) { opened.push(s); }, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  renderResults(doc, root, parseState(""), {
    deals: {
      page: 1, limit: 48, total: 4, facets: { api_pending: 7 },
      deals: [
        deal("alpha-tool", { name: ATTACK, card_summary: "Tracks rival ads and turns the evidence into your next campaign." }),
        deal("beta-radar", {}, { v8_verdict: "Watch", api_status: "no_api", api_score: 0, api_unlock_tier: null, credit_model: "one_time_pool", best_resale_tier: null }),
        deal("pending-one", {}, { api_verify_state: "pending", api_status: null }),
        deal("old-model", {}, { model: "v8.1" }),
        deal("bad-status", {}, { api_status: "unknown" }), // junk status must stay hidden
      ],
    },
    priceEvents: { events: [] },
  }, actions);
  const text = root.textContent;
  assert.equal(text.includes(ATTACK), true);
  assert.equal(text.includes("Showing 2 of 4 deals"), true);
  assert.equal(text.includes("7 deals waiting for an API check"), true);
  assert.equal(root.childNodes[0] && text.indexOf("waiting for an API check") > text.indexOf("Showing 2 of 4 deals"), true);
  assert.equal(text.includes("API + MCP"), true);
  assert.equal(text.includes("4.5/5"), true);
  assert.equal(text.includes("unlocks at"), false); // the API unlock tier lives in the Detail sheet
  assert.equal(text.includes("No API"), true);
  assert.equal(/\(own use\)/.test(text), false);
  assert.equal(/\)\s*\(/.test(text), false);
  assert.equal(text.includes("$221.13"), true);
  assert.equal(text.includes("Resale:"), false); // resale pricing lives in the Detail sheet
  assert.equal(text.includes("$161.19"), false);
  assert.equal(text.includes("One-time credits"), true);
  assert.equal(text.includes("Tracks rival ads and turns the evidence into your next campaign."), true);
  assert.equal(text.includes("No product summary yet"), true); // beta-radar has no card_summary
  assert.equal(text.includes("White label SaaS ladder"), false);
  assert.equal(text.includes("self-serve"), false);
  assert.equal(/affiliate_sites|white_label_saas_ladder|rtm_ops/.test(text), false);
  assert.equal(text.includes("pending-one"), false);
  assert.equal(text.includes("old-model"), false);
  assert.equal(text.includes("bad-status"), false);
  assert.equal(/\bv6\b|\bv7\b|Watch 60|Rank|Grade|CBDO|Theme/i.test(text), false);
  assert.equal(/unknown/i.test(text), false);
  const tags = tagsOf(root);
  assert.equal(tags.includes("TABLE"), false);
  assert.equal(tags.includes("SCRIPT"), false);
  let links = 0;
  walk(root, (node) => {
    for (const [name, value] of Object.entries(node.attributes)) {
      assert.equal(name.toLowerCase().startsWith("on"), false, name);
      if (name === "style") assert.fail("inline style attribute");
      if (name === "href") assert.match(value, /^\?deal=[a-z0-9-]+$|^https?:\/\//);
    }
    if (node.tagName === "A" && node.className === "card-link") {
      links += 1;
      node.listeners.click[0]({ preventDefault() {} });
    }
  });
  assert.equal(links, 2);
  assert.deepEqual(opened, ["alpha-tool", "beta-radar"]);
});

test("cards: the whole card opens Detail once, the title link does not double fire, and the API row is one line", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const opened = [];
  const actions = { openDeal(s) { opened.push(s); }, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  renderResults(doc, root, parseState(""), {
    deals: { page: 1, limit: 48, total: 1, facets: { api_pending: 0 }, deals: [deal("alpha-tool", {})] },
    priceEvents: { events: [] },
  }, actions);
  let card = null;
  let link = null;
  walk(root, (node) => {
    if (node.tagName === "ARTICLE") card = node;
    if (node.tagName === "A" && node.className === "card-link") link = node;
  });
  assert.ok(card && link);
  // A tap on the card body (target without closest) opens it; a link click stops propagation.
  card.listeners.click[0]({ target: {} });
  assert.deepEqual(opened, ["alpha-tool"]);
  let stopped = 0;
  link.listeners.click[0]({ preventDefault() {}, stopPropagation() { stopped += 1; } });
  assert.equal(stopped, 1);
  assert.deepEqual(opened, ["alpha-tool", "alpha-tool"]);
  card.listeners.click[0]({ target: { closest() { return link; } } });
  assert.equal(opened.length, 2); // inner interactive targets never double trigger
  let space = 0;
  link.listeners.keydown[0]({ key: " ", preventDefault() { space += 1; } });
  assert.equal(space, 1);
  assert.equal(opened.length, 3);
  // One compact facts line: API badge, API score, own-use price and tier.
  let meta = null;
  walk(card, (node) => { if (node.className.includes("card-meta")) meta = node; });
  assert.match(meta.textContent, /^\{ \}API \+ MCP4\.5\/5\$221\.13\d+ Codes?/);
});

test("readable labels: acronyms keep their case, angle lines never start mid-acronym, and card text cuts at a word", () => {
  assert.equal(humanize("ai_run_niche_business"), "AI run niche business");
  assert.equal(humanize("white_label_saas_ladder"), "White label SaaS ladder");
  assert.equal(angleLine(v8({ potential_streams: "ai_run_niche_business 4: AI-run niche business: unlimited AI-run sites" })), "AI-run niche business: unlimited AI-run sites");
  assert.equal(angleLine(v8({ potential_streams: "white_label_saas_ladder 4: SaaS reseller ladder: self-serve" })), "White label SaaS ladder: SaaS reseller ladder: self-serve");
  assert.equal(unlockName(v8()), "1 Code");
  assert.equal(unlockName(v8({ api_unlock_tier: "Tier 1 (assumed: page does not state the tier)" })), "any tier");
  assert.equal(unlockName(v8({ api_status: "no_api" })), "");
  const long = "Affiliate directory sites: programmatic / affiliate / directory sites (auto-published content + affiliate links)";
  const cut = cardAngle(long);
  assert.equal(cut.endsWith("\u2026"), true);
  assert.equal(cut.length <= 91, true);
  assert.equal(/\([^)]*$/.test(cut), false);
  assert.equal(cardAngle("Short angle"), "Short angle");
  assert.equal(cardAngle("Plan e.g. $49/mo unlimited-"), "Plan");
});



test("card summary is clamped at a word boundary and shown instead of the money-angle slug", () => {
  assert.equal(clampCardSummary("Track rival ads and turn the evidence into your next campaign."), "Track rival ads and turn the evidence into your next campaign.");
  const cut = clampCardSummary("Track rival ads, decode their messaging and turn the evidence into your next campaign plus a long leftover tail that should not remain intact", 80);
  assert.equal(cut.length <= 80, true);
  assert.equal(/\s$/.test(cut), false);
  assert.equal(/[A-Za-z0-9]$/.test(cut) || /[.?]$/.test(cut), true);
  assert.equal(cut.includes("intact"), false);
  const presented = presentDeal(deal("rival-ads", { name: "Rival Ads", card_summary: "Track rival ads and turn the evidence into your next campaign." }), null);
  assert.equal(presented.cardSummary, "Track rival ads and turn the evidence into your next campaign.");
  const empty = presentDeal(deal("beta-radar"), null);
  assert.equal(empty.cardSummary, "");
});

test("what it does: real listing sentences and bullets, with a clean v8 fallback and no invented facts", () => {
  const rich = whatItDoes({
    deal: { name: "Rival Ads" },
    v8: v8({ primary_function: "ad_intel" }),
    product: {
      overview: "Track rival ads, decode their messaging and turn the evidence into your next campaign. Still checking ad libraries? Rival Ads tracks competitor ads and writes client-ready reports. TL;DR - ignore this tail",
      features: ["Competitor monitors", "Competitor monitors", "Automatic ad fetching"],
      best_for: ["Marketers", "Agencies"],
      alternatives: ["BigSpy", "AdSpy"],
    },
  });
  assert.equal(rich.summary.includes("Track rival ads, decode their messaging"), true);
  assert.equal(rich.summary.includes("Rival Ads tracks competitor ads"), true);
  assert.equal(rich.summary.includes("Still checking"), false);
  assert.equal(rich.summary.includes("TL;DR"), false);
  assert.deepEqual(rich.bullets.slice(0, 3), ["Competitor monitors", "Automatic ad fetching", "Best for: Marketers and Agencies."]);
  assert.equal(rich.bullets.includes("Alternative to: BigSpy and AdSpy."), true);
  assert.equal(rich.bullets.length <= 5, true);

  const fallback = whatItDoes({ deal: { name: "WPAutoBlog" }, v8: v8({ primary_function: "autoblog_publish", api_status: "webhook_only" }) });
  assert.equal(fallback.summary, "WPAutoBlog is a tool for auto-publishing articles to a blog or site, running as a cloud app.");
  assert.equal(fallback.bullets.includes("Connects over Webhooks only."), true);
  assert.equal(/autoblog_publish|webhook_only|rtm_ops/.test(fallback.summary + fallback.bullets.join(" ")), false);

  const fuse = whatItDoes({
    deal: { name: "FuseBase" },
    v8: v8({ primary_function: "sop_dashboards" }),
    product: {
      tagline: "Automate client collaboration and busywork with AI",
      overview: "Automate client collaboration and busywork with AI Scattered tools and mismanaged tasks waste precious time. FuseBase offers a secure, AI-powered workspace to unite your team, clients, and partners.",
      features: ["{{}} user(s)", "{{}} workspaces", "Client portals with your branding"],
    },
  });
  assert.equal(fuse.summary.startsWith("Automate client collaboration and busywork with AI. FuseBase offers a secure"), true, fuse.summary);
  assert.equal(fuse.summary.includes("Scattered"), false);
  assert.equal(fuse.bullets.some((b) => b.includes("{{")), false);
  assert.equal(fuse.bullets.includes("Client portals with your branding"), true);

  const empty = whatItDoes({});
  assert.deepEqual(empty, { summary: "", bullets: [] });
  const other = whatItDoes({ deal: { name: "Odd Tool" }, v8: v8({ primary_function: "other", runtime_model: "cloud" }), product: { category: "Paid Ads & Retargeting" } });
  assert.equal(other.summary, "Odd Tool is a Paid Ads & Retargeting tool that runs as a cloud app.");
  assert.equal(other.summary.includes("other"), false);
});

test("detail dialog is v8.2 only with a clickable API source, date, tiers and score breakdown", () => {
  const doc = fakeDoc();
  const dialog = doc.createElement("dialog");
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  renderDealDialog(doc, dialog, parseState("?deal=alpha-tool"), {
    deal: {
      deal: { slug: "alpha-tool", name: ATTACK, url: "https://appsumo.com/products/alpha-tool/", vendor_url: "javascript:alert(1)", refundable_days: 60, price: 59 },
      latest_v8: v8(),
      deal_details: { reviews_summary: ATTACK, top_reviews_json: JSON.stringify([{ title: "Great", rating: 5 }]), qa_red_flags_json: JSON.stringify(["Slow support"]), v6_why: "old v6" },
      price_history: [{ observed_at: "2026-12-01T00:00:00Z", price: 59 }],
      events: [{ at: "2026-12-01T00:00:00Z", kind: "price_change", note: ATTACK }],
    },
  }, actions);
  const text = dialog.textContent;
  for (const want of ["What it does", "What to buy", "API integration", "Tier comparison", "Ways to earn with it", "Credits",
    "Risks and notes", "v8.2 score breakdown", "Deal facts", "Price and change history", "What buyers say",
    "Open on AppSumo", "API score 4.5 / 5", "Unlocked by 1 Code, $49", "Source: ", "vendor.example", "Checked Dec 2 2026",
    "Recommended for own use", "Resale pick", "Slow support", "Refund window: 60 days", "Proof: Proven, 172 reviews"]) {
    assert.equal(text.includes(want), true, want);
  }
  assert.equal(/\bv6\b|\bv7\b|Rank|Grade|CBDO|Theme|old v6/.test(text), false);
  assert.equal(/unknown/i.test(text), false);
  assert.equal(text.includes("Vendor site"), false);
  let source = false;
  let meters = 0;
  walk(dialog, (node) => {
    if (node.tagName === "A" && node.getAttribute("href") === "https://vendor.example/docs/api") {
      source = true;
      assert.equal(node.getAttribute("target"), "_blank");
      assert.match(node.getAttribute("rel"), /noopener/);
    }
    if (node.tagName === "METER") meters += 1;
    if (node.getAttribute("style") != null) assert.fail("inline style");
  });
  assert.equal(source, true);
  assert.equal(meters, 12);
  const title = [];
  walk(dialog, (node) => { if (node.getAttribute("id") === "deal-title") title.push(node); });
  assert.equal(title.length, 1);
  assert.equal(title[0].getAttribute("tabindex"), "-1");
  assert.equal(text.indexOf("What it does") >= 0 && text.indexOf("What it does") < text.indexOf("What to buy"), true);
  assert.equal(text.includes("Connects over API + MCP."), true);
  const sections = [];
  walk(dialog, (node) => { if (node.tagName === "DETAILS" && /\bd-section\b/.test(node.className || "")) sections.push(node); });
  assert.equal(sections.length >= 8, true);
  const opened = sections.filter((node) => node.getAttribute("open") != null).map((node) => node.textContent);
  assert.equal(opened.length, 3);
  for (const [i, head] of ["What it does", "What to buy", "API integration"].entries()) assert.equal(opened[i].startsWith(head), true, head);

  const withFacts = doc.createElement("dialog");
  renderDealDialog(doc, withFacts, parseState("?deal=alpha-tool"), {
    deal: {
      deal: { slug: "alpha-tool", name: "Alpha Tool", url: "https://appsumo.com/products/alpha-tool/" },
      latest_v8: v8({ primary_function: "ad_intel" }),
      product: {
        overview: "Track rival ads and turn the evidence into your next campaign. Still checking ad libraries by hand? Alpha Tool decodes hooks and writes client-ready reports.",
        features: ["Competitor monitors", "Automatic ad fetching", "AI strategy reads"],
        best_for: ["Marketers", "Agencies"],
        alternatives: ["BigSpy"],
        terms: ["Lifetime access to Alpha Tool"],
      },
    },
  }, actions);
  const factsText = withFacts.textContent;
  assert.equal(factsText.includes("What it does"), true);
  assert.equal(factsText.includes("Track rival ads and turn the evidence into your next campaign."), true);
  assert.equal(factsText.includes("Still checking ad libraries"), false);
  assert.equal(factsText.includes("Competitor monitors"), true);
  assert.equal(factsText.includes("Best for: Marketers and Agencies."), true);
  assert.equal(factsText.includes("ad_intel"), false);
  assert.equal(factsText.indexOf("What it does") < factsText.indexOf("What to buy"), true);
  // Attack strings in listing fields stay text, never a script tag.
  const xss = doc.createElement("dialog");
  renderDealDialog(doc, xss, parseState("?deal=alpha-tool"), {
    deal: { deal: { slug: "alpha-tool", name: "Alpha Tool" }, latest_v8: v8(), product: { overview: ATTACK, features: [ATTACK] } },
  }, actions);
  assert.equal(xss.textContent.includes(ATTACK), true);
  let scripts = 0;
  walk(xss, (node) => { if (node.tagName === "SCRIPT") scripts += 1; });
  assert.equal(scripts, 0);

  const noApi = doc.createElement("dialog");
  renderDealDialog(doc, noApi, parseState("?deal=beta"), { deal: { deal: { slug: "beta", name: "Beta" }, latest_v8: v8({ api_status: "no_api", api_score: 0, api_unlock_tier: null }) } }, actions);
  assert.equal(noApi.textContent.includes("found no API, MCP or webhooks"), true);
  assert.equal(noApi.textContent.includes("Unlocked by"), false);
  const pending = doc.createElement("dialog");
  renderDealDialog(doc, pending, parseState("?deal=p"), { deal: { deal: { slug: "p", name: "P" }, latest_v8: v8({ api_verify_state: "pending", api_status: null }) } }, actions);
  assert.equal(pending.textContent.includes("waiting for an API check"), true);
  assert.equal(pending.textContent.includes("API integration"), false);
});

test("newest is the default sort, best first is a shareable choice, and hidden is a deals-only view", () => {
  // Newest first is the default (James, Dec 16 2026): old ?sort=newest links collapse to the plain URL.
  assert.equal(parseState("?sort=newest").sort, "");
  assert.equal(serializeState(parseState("?sort=newest")), "");
  assert.doesNotMatch(dealsPath(parseState("")), /sort=/);
  const state = parseState("?sort=v8&hidden=only");
  assert.equal(state.sort, "v8");
  assert.equal(state.hidden, "only");
  assert.equal(serializeState(state), "?sort=v8&hidden=only");
  assert.match(dealsPath(state), /sort=v8/);
  assert.match(dealsPath(state), /hidden=only/);
  assert.equal(parseState("?sort=latest").sort, "");
  assert.equal(parseState("?hidden=yes").hidden, "");
  assert.equal(parseState("?view=owned&hidden=only").hidden, "");
  const cleared = applyPatch(state, { hidden: "" });
  assert.equal(cleared.state.hidden, "");
  assert.equal(cleared.state.page, 1);
});

test("hide signature ignores review noise and returns a deal when the score, API, or features change", () => {
  const base = deal("alpha-tool", { card_summary: "Tracks rival ads.", feature_fp: "abc" });
  const sig = materialSignature(base);
  assert.equal(materialSignature({ ...base, latest_v8: { ...base.latest_v8, reviews: 999 } }), sig);
  assert.equal(materialSignature({ ...base, price: 1 }), sig);
  const stored = rememberHide([], "alpha-tool", sig, "2026-12-11T00:00:00Z");
  assert.equal(reconcileHidden(stored, [base]).dropped.length, 0);
  const rescored = { ...base, latest_v8: { ...base.latest_v8, v8_score: 10, v8_verdict: "Skip" } };
  assert.equal(reconcileHidden(stored, [rescored]).dropped.length, 1);
  const api = { ...base, latest_v8: { ...base.latest_v8, api_status: "no_api" } };
  assert.equal(reconcileHidden(stored, [api]).kept.length, 0);
  const features = { ...base, feature_fp: "def" };
  assert.equal(reconcileHidden(stored, [features]).dropped.map((rec) => rec.slug).join(), "alpha-tool");
  const summary = { ...base, card_summary: "Now includes an MCP server." };
  assert.notEqual(materialSignature(summary), sig);
  const memory = { getItem() { return this.value || null; }, setItem(k, v) { this.value = v; this.key = k; }, value: "", key: "" };
  writeHidden(memory, stored);
  assert.equal(readHidden(memory).length, 1);
  assert.equal(forgetHide(readHidden(memory), "alpha-tool").length, 0);
  const trail = verifyTrail({ tag_source: "verified", why: "hand-audit 2026-12-03: Watch confirmed: kept; features fp abcdef123456" });
  assert.equal(trail.steps.some((step) => step.includes("features fp")), false);
  assert.match(trail.steps[0], /Hand audit/);
});

test("card select boxes tick deals for a bulk hide without opening them; no big Hide button on cards", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const opened = [];
  const ticks = [];
  const picked = new Set(["beta-tool"]);
  const actions = {
    openDeal(s) { opened.push(s); },
    isSelected(s) { return picked.has(s); },
    toggleSelect(s, on) { ticks.push((on ? "+" : "-") + s); },
    apply() {},
    setPage() {},
    setEpage() {},
    closeDeal() {},
  };
  renderResults(doc, root, parseState(""), {
    deals: { page: 1, limit: 48, total: 2, facets: { api_pending: 0 }, deals: [deal("alpha-tool", { name: "Alpha Tool" }), deal("beta-tool", { name: "Beta Tool" })] },
    priceEvents: { events: [] },
  }, actions);
  const boxes = [];
  const cards = [];
  let hideButtons = 0;
  walk(root, (node) => {
    if (node.tagName === "ARTICLE") cards.push(node);
    if (node.tagName === "INPUT" && node.type === "checkbox") boxes.push(node);
    if (node.tagName === "BUTTON" && /^(Hide|Unhide)$/.test(node.textContent)) hideButtons += 1;
  });
  assert.equal(hideButtons, 0);
  assert.equal(boxes.length, 2);
  assert.equal(boxes[0].checked, false);
  assert.equal(boxes[1].checked, true); // remembered across a re-render
  assert.equal(cards[1].className.includes("is-selected"), true);
  assert.match(boxes[0].attributes["aria-label"], /Select to hide Alpha Tool/);
  let stopped = 0;
  boxes[0].listeners.click[0]({ stopPropagation() { stopped += 1; } });
  assert.equal(stopped, 1);
  boxes[0].checked = true;
  boxes[0].listeners.change[0]({});
  assert.deepEqual(ticks, ["+alpha-tool"]);
  assert.equal(cards[0].className.includes("is-selected"), true);
  cards[0].listeners.click[0]({ target: { closest(sel) { return sel.includes("label") ? boxes[0] : null; } } });
  assert.deepEqual(opened, []);

  const hiddenRoot = doc.createElement("div");
  renderResults(doc, hiddenRoot, parseState("?hidden=only"), {
    deals: { page: 1, limit: 48, total: 1, facets: { api_pending: 0 }, deals: [deal("alpha-tool", { name: "Alpha Tool" })] },
    priceEvents: { events: [] },
  }, actions);
  assert.match(hiddenRoot.textContent, /hidden deal/);
  let box = null;
  walk(hiddenRoot, (node) => { if (node.tagName === "INPUT") box = node; });
  assert.match(box.attributes["aria-label"], /Select to unhide Alpha Tool/);
});

test("cards lead with the product: tagline, overview line and who it is for, before the price line", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const actions = { openDeal() {}, apply() {}, setPage() {}, setEpage() {}, closeDeal() {} };
  renderResults(doc, root, parseState(""), {
    deals: { page: 1, limit: 48, total: 1, facets: { api_pending: 0 }, deals: [deal("alpha-tool", {
      card_summary: "Automate indexing on Google and Bing",
      card_detail: "Submits new pages to search engines every day and reports which ones got indexed.",
      best_for: ["SEO agencies", "Bloggers"],
    })] },
    priceEvents: { events: [] },
  }, actions);
  const order = [];
  walk(root, (node) => { if (/card-(summary|detail|for|meta)\b/.test(node.className)) order.push(node.className.split(" ")[0]); });
  assert.deepEqual(order.filter((c) => c !== "card-row"), ["card-summary", "card-detail", "card-for"]);
  const text = root.textContent;
  assert.equal(text.includes("Submits new pages to search engines every day"), true);
  assert.equal(text.includes("For: SEO agencies, Bloggers"), true);
  assert.equal(text.indexOf("Bloggers") < text.indexOf("$221.13"), true);
});

test("filters: verdict chips, API status filter with no Unknown option, sheet applies on Show results", () => {
  const doc = fakeDoc();
  const root = doc.createElement("div");
  const applied = [];
  const actions = { apply(p) { applied.push(p); }, openFilters() {}, closeFilters() {}, openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {} };
  renderFilters(doc, root, parseState("?api_status=mcp&runtime=cloud"), actions);
  assert.equal(root.textContent.includes("Filters (2)"), true);
  const chips = [];
  const apiOptions = [];
  walk(root, (node) => {
    if (node.getAttribute("data-verdict") != null) chips.push(node.textContent);
    if (node.tagName === "SELECT" && node.name === "api_status") for (const o of node.childNodes) apiOptions.push(o.textContent);
  });
  assert.deepEqual(chips, ["All", "Buy", "Test", "Watch", "Owned", "Skip"]);
  assert.deepEqual(apiOptions, ["Any", "Has API, MCP or webhooks", "API + MCP", "API", "MCP", "Webhooks only", "No API"]);
  assert.equal(/unknown/i.test(root.textContent), false);
  const sheet = doc.createElement("dialog");
  renderFilterSheet(doc, sheet, parseState(""), actions);
  let apiSelect = null;
  let show = null;
  walk(sheet, (node) => {
    if (node.tagName === "SELECT" && node.name === "api_status") apiSelect = node;
    if (node.tagName === "BUTTON" && node.textContent === "Show results") show = node;
  });
  apiSelect.value = "no_api";
  apiSelect.listeners.change[0]();
  assert.equal(applied.length, 0);
  show.listeners.click[0]();
  assert.deepEqual(applied, [{ apiStatus: "no_api" }]);
});

test("owned and runs render as cards with safe links and no restricted fields", () => {
  const doc = fakeDoc();
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  const ownedRoot = doc.createElement("div");
  renderResults(doc, ownedRoot, parseState("?view=owned"), {
    owned: { page: 1, limit: 100, total: 1, owned_tools: [{ name: ATTACK, codes_count: 1, codes: "LEAKCODE", auth: "secret-auth", appsumo_url: "javascript:alert(1)", vendor_url: "https://vendor.example/" }] },
  }, actions);
  assert.equal(ownedRoot.textContent.includes(ATTACK), true);
  assert.equal(ownedRoot.textContent.includes("LEAKCODE"), false);
  assert.equal(ownedRoot.textContent.includes("secret-auth"), false);
  walk(ownedRoot, (node) => {
    if (node.tagName === "A") assert.match(node.getAttribute("href"), /^https:\/\//);
  });
  const runsRoot = doc.createElement("div");
  renderResults(doc, runsRoot, parseState("?view=runs"), {
    runs: { page: 1, limit: 48, total: 1, runs: [{ run_id: "99", workflow: "w", run_trigger: "schedule", ok: true, new_count: 3 }] },
    events: { page: 1, limit: 50, total: 1, events: [{ at: "2026-12-01T11:02:00Z", kind: "new_deal", slug: "alpha-tool" }] },
  }, actions);
  assert.equal(runsRoot.textContent.includes("schedule"), true);
  assert.equal(runsRoot.textContent.includes("New deal"), true);
  const errRoot = doc.createElement("div");
  renderResults(doc, errRoot, parseState(""), { error: "boom" }, actions);
  let alert = false;
  walk(errRoot, (node) => { if (node.getAttribute("role") === "alert") alert = true; });
  assert.equal(alert, true);
  assert.equal(errRoot.textContent.includes("Try again"), true);
});

test("the static shell is CSP-safe, v8.2 only, with dialogs and no legacy strings", () => {
  const publicDir = new URL("../public/", import.meta.url);
  const html = readFileSync(new URL("index.html", publicDir), "utf8");
  const css = readFileSync(new URL("styles.css", publicDir), "utf8");
  const scripts = html.match(/<script\b[^>]*>/gi) || [];
  assert.deepEqual(scripts, ['<script type="module" src="/app.js">']);
  for (const bad of ["login-gate", "Passcode", "onclick=", "<style", "NCB_", "Bearer", "tab-watch", "watch60", "Deal dashboard"]) {
    assert.equal(html.includes(bad), false, bad);
  }
  assert.equal(/\sstyle\s*=/i.test(html), false);
  assert.equal(/https?:\/\//.test(html), false);
  assert.match(html, /<dialog id="deal-dialog"[^>]*aria-labelledby="deal-title"/);
  assert.match(html, /<dialog id="filters-dialog"/);
  assert.equal((html.match(/<h1\b/g) || []).length, 1);
  assert.equal(/@import|url\(/i.test(css), false);
  assert.match(css, /--control-border:\s*#7b7569/);
  assert.match(css, /\.touch\s*\{[^}]*min-height:\s*var\(--tap\)/);
  assert.match(css, /@media \(min-width: 1100px\)\s*\{\s*\.deal-grid\s*\{\s*grid-template-columns:\s*repeat\(3/);
  assert.equal(/\.data-table|meter-p-|\.stack-row|watch-note/.test(css), false);

  const names = readdirSync(publicDir).filter((name) => name.endsWith(".js"));
  for (const name of names) {
    const source = readFileSync(new URL(name, publicDir), "utf8");
    assert.equal(/innerHTML|outerHTML|insertAdjacentHTML|document\.write|eval\(|new Function/.test(source), false, name);
    assert.equal(source.includes("NCB_"), false, name);
    assert.equal(source.includes("Bearer"), false, name);
    assert.equal(/\.style\b|setAttribute\("style"/.test(source), false, name);
  }
  // No v6/v7 code paths and no "unknown" API state anywhere in the served files.
  for (const name of ["render.js", "format.js", "urlstate.js", "app.js", "index.html", "styles.css"]) {
    const source = readFileSync(new URL(name, publicDir), "utf8");
    assert.equal(/\bLENSES\b|\bHORIZONS\b|score_asc|"rank"|latest_score|v7_|v6_|Watch 60/.test(source), false, name);
    assert.equal(/unknown/i.test(source), false, name);
    const watchLines = source.split("\n").filter((line) => line.includes("watch60"));
    for (const line of watchLines) assert.match(line, /one\(params, "watch60"\)|\/\/ Old|watch60=1 maps/, name + ": " + line);
  }
  const app = readFileSync(new URL("app.js", publicDir), "utf8");
  assert.match(app, /visibilitychange/);
  assert.match(app, /showModal\(\)/);
  assert.match(app, /addEventListener\("cancel"/);
  assert.equal(/actions\.investigate|runInvestigate|login\.js|location\.reload/.test(app), false);
});

test("no Unknown API label in dashboard tests or fixtures except negative checks", () => {
  const dir = new URL("./", import.meta.url);
  for (const name of readdirSync(dir).filter((n) => n.endsWith(".mts"))) {
    const lines = readFileSync(new URL(name, dir), "utf8").split("\n");
    for (const line of lines) {
      if (!/api_status|apiBadge|apiStatus|API label/i.test(line) || !/unknown/i.test(line)) continue;
      assert.match(line, /assert|400|null|junk|for \(const q of|isListable|apiBadge\(junk\)|Unknown API label|const dropped = parseState|must stay hidden|API label\/i\.test/, name + ": " + line);
    }
  }
});


test("v8.2 has no Verify verdict: trail, cap note and dossier link render, and the word never appears", () => {
  const why = "AUTO-VERIFY soft-fail -> Test: function only in headline; API LTD access not stated; hand-audit 2026-12-03: Test -> Watch: mislabelled; not a builder; score capped to the Watch band by verification (was 83.5); FLAG resale: x";
  const t = verifyTrail({ tag_source: "auto_verified", why });
  assert.equal(t.source, "Function tag: verified automatically");
  assert.equal(t.steps.length, 2);
  assert.match(t.steps[0], /^Automatic check found open questions\. Verdict: Test\. function only in headline/);
  assert.match(t.steps[1], /^Hand audit 2026-12-03: Test to Watch: mislabelled; not a builder$/);
  assert.equal(t.capped, "Score capped to the Watch band after checking (it was 83.5 before the check).");
  assert.equal(verifyTrail({ tag_source: "verified", why: "" }).source, "Function tag: verified by hand");
  assert.equal(riskLines({ why }).some((l) => /AUTO-VERIFY|hand-audit|capped/.test(l)), false);
  assert.equal(dossierHref("sticker-mule-pro", { slugs: ["sticker-mule-pro"] }), "/dossiers/sticker-mule-pro.md");
  assert.equal(dossierHref("other", { slugs: ["sticker-mule-pro"] }), null);
  assert.equal(dossierHref("../x", { slugs: ["../x"] }), null);
  const doc = fakeDoc();
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  const dialog = doc.createElement("dialog");
  renderDealDialog(doc, dialog, parseState("?deal=alpha-tool"), {
    deal: { deal: { slug: "alpha-tool", name: "Alpha", url: "https://appsumo.com/products/alpha-tool/", refundable_days: 60, price: 59 }, latest_v8: v8({ tag_source: "auto_verified", why }) },
    dossiers: { slugs: ["alpha-tool"] },
  }, actions);
  const text = dialog.textContent;
  for (const want of ["How the score was checked", "Function tag: verified automatically", "Automatic check found open questions", "Hand audit 2026-12-03", "Score capped to the Watch band", "Open the full dossier"]) {
    assert.equal(text.includes(want), true, want);
  }
  let href = null;
  walk(dialog, (node) => { if (node.tagName === "A" && String(node.className).includes("d-dossier")) href = node.getAttribute("href"); });
  assert.equal(href, "/dossiers/alpha-tool.md");
  assert.equal(/\bVerify\b/.test(text), false);
  const none = doc.createElement("dialog");
  renderDealDialog(doc, none, parseState("?deal=alpha-tool"), { deal: { deal: { slug: "alpha-tool", name: "Alpha" }, latest_v8: v8() }, dossiers: null }, actions);
  assert.equal(none.textContent.includes("Dossier: not built yet"), true);
  assert.equal(/\bVerify\b/.test(none.textContent), false);
});


test("ask the founder: drafted question for open API/credit facts, AppSumo questions link, founder answers shown", () => {
  assert.deepEqual(openQuestions(v8({ api_status: "no_api", credit_model: "unclear_capacity" })), ["api", "credits"]);
  assert.deepEqual(openQuestions(v8({ api_status: "api", api_verify_state: "verified", credit_model: "monthly_refill" })), []);
  assert.equal(draftQuestion(v8({ api_status: "api", api_verify_state: "verified", credit_model: "monthly_refill" })), "");
  assert.match(draftQuestion(v8({ api_status: "no_api", credit_model: "monthly_refill" })), /API access/);
  assert.equal(questionsUrl("fusebase"), "https://appsumo.com/products/fusebase/questions/");
  assert.equal(questionsUrl("../evil"), null);
  assert.deepEqual(parseQa("not json"), { checked: "", answered: [], waiting: [] });

  const doc = fakeDoc();
  const dialog = doc.createElement("dialog");
  const actions = { openDeal() {}, closeDeal() {}, setPage() {}, setEpage() {}, apply() {} };
  renderDealDialog(doc, dialog, parseState("?deal=alpha-tool"), {
    deal: {
      deal: { slug: "alpha-tool", name: "Alpha Tool", url: "https://appsumo.com/products/alpha-tool/" },
      latest_v8: v8({ api_status: "no_api", credit_model: "unclear_capacity" }),
      deal_details: { qa_answers_json: JSON.stringify({ checked: "2026-12-14", answered: [{ created: "2026-12-12", title: "Is there an API?", question: "Need REST", answer: "Yes, tier 2 and up.", topic: "api" }], waiting: [{ created: "2026-12-13", title: "Credit refill?", topic: "credits" }] }) },
    },
  }, actions);
  const text = dialog.textContent;
  for (const want of ["Ask the founder", "API question: Is there an API? (Dec 12 2026)", "Founder: Yes, tier 2 and up.", "Waiting for the founder:", "Credit refill? (Dec 13 2026)", "Copy question", "Ask on AppSumo", "Q&A last checked Dec 14 2026"]) {
    assert.equal(text.includes(want), true, want);
  }
  let link = null;
  let askOpen = false;
  walk(dialog, (node) => {
    if (node.tagName === "A" && node.getAttribute("href") === "https://appsumo.com/products/alpha-tool/questions/") link = node;
    if (node.tagName === "DETAILS" && node.textContent.startsWith("Ask the founder")) askOpen = node.getAttribute("open") != null;
  });
  assert.ok(link);
  assert.equal(link.getAttribute("target"), "_blank");
  assert.equal(askOpen, true);

  const quiet = doc.createElement("dialog");
  renderDealDialog(doc, quiet, parseState("?deal=alpha-tool"), {
    deal: { deal: { slug: "alpha-tool", name: "Alpha Tool" }, latest_v8: v8({ api_status: "api", api_verify_state: "verified", credit_model: "monthly_refill" }), deal_details: {} },
  }, actions);
  let quietAsk = false;
  walk(quiet, (node) => { if (node.tagName === "DETAILS" && node.textContent.startsWith("Ask the founder")) quietAsk = true; });
  assert.equal(quietAsk, false);
});
