// Builds the dashboard from API JSON (v8.2 only). Every untrusted string uses textContent and
// every link passes safeHttpUrl. No inline styles (CSP default-src 'self').

import { appendLink, button, clear, el, setText } from "./dom.js";
import {
  API_FILTERS,
  MODEL,
  MODEL_HORIZONS,
  MODEL_LENSES,
  NO_API_TEXT,
  apiNote,
  creditText,
  dossierHref,
  draftQuestion,
  flagLines,
  formatMoney,
  formatScore,
  formatWhen,
  hostOf,
  humanize,
  ltdLine,
  parseQa,
  parseStreams,
  parseTier,
  presentDeal,
  presentOwned,
  priceChangeSlugs,
  questionsUrl,
  reviewLines,
  riskLines,
  runStatus,
  safeHttpUrl,
  shortDate,
  splitCredit,
  textOr,
  verifyTrail,
  whatItDoes,
} from "./format.js";
import {
  EVENTS_LIMIT,
  MIN_SCORES,
  OWNED_LIMIT,
  PAGE_LIMIT,
  RUNTIMES,
  SORT_LABELS,
  STREAMS,
  V8_VERDICTS,
} from "./urlstate.js";

const OWNED_LABELS = [
  ["tier_owned", "Tier"],
  ["plan_limits", "Plan limits"],
  ["key_features", "Key features"],
  ["api_available", "API available"],
  ["api_in_ltd", "API in the lifetime deal"],
  ["best_use", "Best use"],
  ["bots", "Bots"],
  ["capability_pool", "Capability pool"],
  ["usefulness_rerated", "Usefulness"],
  ["verified_date", "Verified"],
  ["codes_count", "Code count"],
  ["purchase_date", "Purchase date"],
  ["refund_by", "Refund by"],
];

const VERDICT_GLYPH = { Buy: "\u2713", Test: "\u25C6", Watch: "\u25CF", Owned: "\u2605", Skip: "\u2715" };
const RUNTIME_OPTIONS = [["", "Any"], ["cloud", "Cloud"], ["local_only", "Local-only"], ["hybrid", "Hybrid"], ["browser_extension", "Browser extension"]];

function heading(doc, tag, className, text) {
  const node = el(doc, tag, className);
  setText(node, text);
  return node;
}

function paragraph(doc, className, text) {
  const node = el(doc, "p", className);
  setText(node, text);
  return node;
}

function span(doc, className, text) {
  const node = el(doc, "span", className);
  setText(node, text);
  return node;
}

function option(doc, value, label, current) {
  const node = el(doc, "option");
  node.setAttribute("value", value);
  node.value = value;
  if (value === current) node.setAttribute("selected", "selected");
  setText(node, label);
  return node;
}

function selectBox(doc, name, options, current, id) {
  const node = el(doc, "select", "touch");
  node.setAttribute("name", name);
  node.name = name;
  if (id) node.setAttribute("id", id);
  for (const item of options) node.appendChild(option(doc, item[0], item[1], current));
  node.value = current;
  return node;
}

function field(doc, label, control, id) {
  const wrap = el(doc, "div", "field");
  const lab = el(doc, "label", "field-label");
  lab.setAttribute("for", id);
  setText(lab, label);
  wrap.appendChild(lab);
  wrap.appendChild(control);
  return wrap;
}

function bulletList(doc, parent, lines, emptyText) {
  if (!lines || lines.length === 0) {
    parent.appendChild(paragraph(doc, "muted", emptyText));
    return;
  }
  const list = el(doc, "ul", "plain-list");
  for (const line of lines) {
    const item = el(doc, "li");
    setText(item, line);
    list.appendChild(item);
  }
  parent.appendChild(list);
}

function kvList(doc, rows) {
  const dl = el(doc, "dl", "kv");
  for (const [label, value] of rows) {
    dl.appendChild(heading(doc, "dt", "", label));
    dl.appendChild(heading(doc, "dd", "", value == null || value === "" ? "n/a" : String(value)));
  }
  return dl;
}

function pager(doc, label, page, total, limit, onPage) {
  const nav = el(doc, "nav", "pager");
  nav.setAttribute("aria-label", label);
  const count = Number(total);
  const pages = Math.max(1, Math.ceil((Number.isFinite(count) && count > 0 ? count : 0) / limit));
  const safePage = Math.min(Math.max(1, page), pages);
  const prev = button(doc, "touch btn", "Previous");
  prev.disabled = safePage <= 1;
  prev.addEventListener("click", () => onPage(safePage - 1));
  const next = button(doc, "touch btn", "Next");
  next.disabled = safePage >= pages;
  next.addEventListener("click", () => onPage(safePage + 1));
  nav.appendChild(prev);
  nav.appendChild(paragraph(doc, "pager-label", "Page " + safePage + " of " + pages));
  nav.appendChild(next);
  return nav;
}


// Keeps the visible label in its own span so the screen-reader hint never replaces it.
function markNewTab(doc, a) {
  if (a.tagName !== "A") return;
  const label = a.textContent;
  setText(a, "");
  a.appendChild(span(doc, "", label));
  a.appendChild(span(doc, "visually-hidden", " (opens in a new tab)"));
}

export function verdictBadge(doc, verdict) {
  const known = V8_VERDICTS.includes(verdict);
  const badge = el(doc, "span", known ? "badge v-" + verdict.toLowerCase() : "badge v-none");
  badge.appendChild(span(doc, "glyph", known ? VERDICT_GLYPH[verdict] : "?"));
  badge.appendChild(span(doc, "", known ? verdict : "Not scored"));
  return badge;
}

export function apiBadgeEl(doc, api) {
  const badge = el(doc, "span", "badge " + api.className);
  badge.appendChild(span(doc, "glyph", api.glyph));
  badge.appendChild(span(doc, "", api.label));
  return badge;
}

function chip(doc, className, glyph, text) {
  const node = el(doc, "span", "chip " + className);
  if (glyph) node.appendChild(span(doc, "glyph", glyph));
  node.appendChild(span(doc, "", text));
  return node;
}

// ---------- filters ----------
export function hiddenPillLabel(count) {
  return typeof count === "number" && count > 0 ? "Hidden (" + count + ")" : "Hidden";
}

function activeFilterCount(state) {
  let n = 0;
  for (const key of ["apiStatus", "runtime", "resale", "unlock", "minScore", "stream"]) if (state[key]) n += 1;
  if (state.status === "all" || state.status === "gone") n += 1;
  return n;
}

function filterControls(doc, state, actions, prefix, onChange) {
  const box = el(doc, "div", "filter-grid");
  const emit = (patch) => onChange(patch);
  const api = selectBox(doc, "api_status", [["", "Any"], ...API_FILTERS], state.apiStatus, prefix + "-api");
  api.addEventListener("change", () => emit({ apiStatus: api.value }));
  box.appendChild(field(doc, "API status", api, prefix + "-api"));
  const runtime = selectBox(doc, "runtime", RUNTIME_OPTIONS.filter(([v]) => v === "" || RUNTIMES.includes(v)), state.runtime, prefix + "-runtime");
  runtime.addEventListener("change", () => emit({ runtime: runtime.value }));
  box.appendChild(field(doc, "Runtime", runtime, prefix + "-runtime"));
  const resale = selectBox(doc, "resale", [["", "Any"], ["yes", "Has one"], ["no", "None"]], state.resale, prefix + "-resale");
  resale.addEventListener("change", () => emit({ resale: resale.value }));
  box.appendChild(field(doc, "Resale tier", resale, prefix + "-resale"));
  const unlock = selectBox(doc, "delayed_unlock", [["", "Any"], ["yes", "Day-60 unlock"], ["no", "No Day-60 unlock"]], state.unlock, prefix + "-unlock");
  unlock.addEventListener("change", () => emit({ unlock: unlock.value }));
  box.appendChild(field(doc, "Credit warning", unlock, prefix + "-unlock"));
  const score = selectBox(doc, "min_score", [["", "Any"], ...MIN_SCORES.map((v) => [v, v])], MIN_SCORES.includes(state.minScore) ? state.minScore : "", prefix + "-score");
  score.addEventListener("change", () => emit({ minScore: score.value }));
  box.appendChild(field(doc, "Score at least", score, prefix + "-score"));
  const stream = selectBox(doc, "stream", [["", "Any"], ...STREAMS.map((v) => [v, humanize(v)])], state.stream, prefix + "-stream");
  stream.addEventListener("change", () => emit({ stream: stream.value }));
  box.appendChild(field(doc, "Money angle", stream, prefix + "-stream"));
  const endedWrap = el(doc, "div", "field field-check");
  const ended = el(doc, "input", "touch");
  ended.type = "checkbox";
  ended.setAttribute("type", "checkbox");
  ended.setAttribute("id", prefix + "-ended");
  ended.checked = state.status === "all" || state.status === "gone";
  if (ended.checked) ended.setAttribute("checked", "checked");
  ended.addEventListener("change", () => emit({ status: ended.checked ? "all" : "" }));
  const endedLabel = el(doc, "label", "check-label");
  endedLabel.setAttribute("for", prefix + "-ended");
  setText(endedLabel, "Show ended deals");
  endedWrap.appendChild(ended);
  endedWrap.appendChild(endedLabel);
  box.appendChild(endedWrap);
  return box;
}

const RESET = { apiStatus: "", runtime: "", resale: "", unlock: "", minScore: "", stream: "", status: "" };

export function renderFilters(doc, root, state, actions) {
  clear(root);
  if (state.view !== "deals") return;
  const bar = el(doc, "div", "filter-bar");
  const form = el(doc, "form", "search-form");
  form.setAttribute("role", "search");
  const searchWrap = el(doc, "label", "search-field");
  searchWrap.setAttribute("for", "deal-search");
  searchWrap.appendChild(span(doc, "search-prefix", "Search"));
  const input = el(doc, "input", "touch");
  input.type = "search";
  input.setAttribute("type", "search");
  input.setAttribute("id", "deal-search");
  input.setAttribute("name", "search");
  input.setAttribute("maxlength", "80");
  input.setAttribute("autocomplete", "off");
  input.value = state.search;
  searchWrap.appendChild(input);
  form.appendChild(searchWrap);
  let pause = 0;
  const submit = () => {
    if (input.value.trim() !== state.search) actions.apply({ search: input.value });
  };
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    submit();
  });
  input.addEventListener("input", () => {
    if (typeof globalThis.clearTimeout === "function") globalThis.clearTimeout(pause);
    if (typeof globalThis.setTimeout === "function") pause = globalThis.setTimeout(submit, 300);
  });
  const count = activeFilterCount(state);
  const openBtn = button(doc, "touch btn btn-filters", count > 0 ? "Filters (" + count + ")" : "Filters");
  openBtn.setAttribute("aria-haspopup", "dialog");
  openBtn.setAttribute("id", "open-filters");
  openBtn.addEventListener("click", () => {
    if (actions.openFilters) actions.openFilters();
  });
  form.appendChild(openBtn);
  bar.appendChild(form);

  const chips = el(doc, "div", "chip-strip");
  chips.setAttribute("role", "group");
  chips.setAttribute("aria-label", "Verdict");
  for (const verdict of ["", ...V8_VERDICTS]) {
    const label = verdict === "" ? "All" : verdict;
    const b = button(doc, "touch chip-btn", label);
    b.setAttribute("aria-pressed", state.v8Verdict === verdict ? "true" : "false");
    b.setAttribute("data-verdict", verdict);
    b.addEventListener("click", () => actions.apply({ v8Verdict: verdict }));
    chips.appendChild(b);
  }
  bar.appendChild(chips);
  const hiddenBtn = button(doc, "touch chip-btn", hiddenPillLabel(state.hiddenCount));
  hiddenBtn.setAttribute("aria-pressed", state.hidden === "only" ? "true" : "false");
  hiddenBtn.setAttribute("data-hidden", "only");
  hiddenBtn.addEventListener("click", () => actions.apply({ hidden: state.hidden === "only" ? "" : "only" }));
  const hiddenRow = el(doc, "div", "chip-strip");
  hiddenRow.setAttribute("role", "group");
  hiddenRow.setAttribute("aria-label", "Hidden deals");
  hiddenRow.appendChild(hiddenBtn);
  bar.appendChild(hiddenRow);

  const inline = el(doc, "div", "filter-inline");
  inline.appendChild(filterControls(doc, state, actions, "inline", (patch) => actions.apply(patch)));
  const reset = button(doc, "touch btn btn-secondary", "Reset");
  reset.addEventListener("click", () => actions.apply({ ...RESET, v8Verdict: "", search: "" }));
  inline.appendChild(reset);
  bar.appendChild(inline);
  root.appendChild(bar);
}

/** Filters sheet for phones (<dialog id="filters-dialog">). Applies on "Show results". */
export function renderFilterSheet(doc, dialog, state, actions) {
  clear(dialog);
  const pending = {};
  const head = el(doc, "div", "dialog-head");
  head.appendChild(heading(doc, "h2", "dialog-title", "Filters"));
  const close = button(doc, "touch btn btn-secondary", "Close");
  close.addEventListener("click", () => actions.closeFilters());
  head.appendChild(close);
  dialog.appendChild(head);
  const body = el(doc, "div", "dialog-body");
  body.appendChild(filterControls(doc, state, actions, "sheet", (patch) => Object.assign(pending, patch)));
  dialog.appendChild(body);
  const foot = el(doc, "div", "dialog-foot");
  const show = button(doc, "touch btn btn-primary", "Show results");
  show.addEventListener("click", () => {
    actions.closeFilters();
    actions.apply({ ...pending });
  });
  const reset = button(doc, "touch btn btn-secondary", "Reset");
  reset.addEventListener("click", () => {
    actions.closeFilters();
    actions.apply({ ...RESET });
  });
  foot.appendChild(show);
  foot.appendChild(reset);
  dialog.appendChild(foot);
}

// ---------- cards ----------
function dot(doc) {
  const node = span(doc, "dot", "\u00B7");
  node.setAttribute("aria-hidden", "true");
  return node;
}

/** "in 3 hours (Tue ...)" -> "Ends 3h" so the top row stays on one line. */
function endsShort(text) {
  const m = /^in (\d+) (minute|hour|day)s?\b/.exec(String(text));
  return m ? "Ends " + m[1] + m[2].charAt(0) : "Ends " + String(text).split(" (")[0];
}

function dealCard(doc, presented, actions) {
  const v8 = presented.v8;
  const card = el(doc, "article", "deal-card rail-" + (V8_VERDICTS.includes(v8.verdict) ? v8.verdict.toLowerCase() : "none"));
  card.setAttribute("data-slug", presented.slug);
  const row1 = el(doc, "div", "card-row card-top");
  row1.appendChild(verdictBadge(doc, v8.verdict));
  row1.appendChild(span(doc, "score", v8.score));
  if (presented.isNew) row1.appendChild(chip(doc, "chip-new", "", "New"));
  if (presented.priceChanged) row1.appendChild(chip(doc, "chip-new", "", "Price changed"));
  if (presented.endsSoon) row1.appendChild(chip(doc, "warn", "", endsShort(presented.ends)));
  if (v8.runtime) row1.appendChild(chip(doc, v8.runtimeClass, v8.runtimeClass === "rt-local" ? "\u2302" : "", v8.runtime));
  card.appendChild(row1);

  const name = el(doc, "h3", "card-name");
  const link = el(doc, "a", "card-link");
  link.setAttribute("href", "?deal=" + encodeURIComponent(presented.slug));
  link.appendChild(span(doc, "card-name-text", presented.name));
  link.addEventListener("click", (event) => {
    if (event && typeof event.preventDefault === "function") event.preventDefault();
    if (event && typeof event.stopPropagation === "function") event.stopPropagation();
    actions.openDeal(presented.slug);
  });
  // Enter already follows the link; Space is added so the card behaves like a button.
  link.addEventListener("keydown", (event) => {
    if (event && (event.key === " " || event.key === "Spacebar")) {
      if (typeof event.preventDefault === "function") event.preventDefault();
      actions.openDeal(presented.slug);
    }
  });
  name.appendChild(link);
  card.appendChild(name);

  // Whole-card tap target: any tap on the card body opens the Detail sheet. The title link
  // above is the single keyboard stop, and it stops its own click so this never fires twice.
  card.addEventListener("click", (event) => {
    const target = event && event.target;
    if (target && typeof target.closest === "function" && target.closest("a, button, input, select, textarea")) return;
    actions.openDeal(presented.slug);
  });

  // One compact line: badge, score out of 5, and the tier that unlocks it (no price here).
  const apiRow = el(doc, "p", "card-row card-api");
  apiRow.appendChild(apiBadgeEl(doc, v8.api));
  if (v8.api.className !== "api-none") {
    apiRow.appendChild(dot(doc));
    apiRow.appendChild(span(doc, "api-score", v8.apiScore.replace(" / ", "/")));
    if (v8.unlockName) {
      apiRow.appendChild(dot(doc));
      { const u = span(doc, "api-unlock", v8.unlockName); u.setAttribute("title", v8.unlockName); apiRow.appendChild(u); }
    }
  }
  card.appendChild(apiRow);

  // One price per card: the recommended own-use tier. Resale and other tiers live in the Detail sheet.
  const priceRow = el(doc, "p", "card-row card-price");
  if (v8.verdict === "Owned") priceRow.appendChild(span(doc, "price", "You own this"));
  else if (v8.own && v8.own.price != null) {
    priceRow.appendChild(span(doc, "price-label", "Own use"));
    priceRow.appendChild(span(doc, "price", formatMoney(v8.own.price)));
    { const t = span(doc, "price-tier", v8.own.name); t.setAttribute("title", v8.own.name); priceRow.appendChild(t); }
  } else if (v8.own) {
    priceRow.appendChild(span(doc, "price-label", "Own use"));
    priceRow.appendChild(span(doc, "price-tier", v8.own.name));
  } else priceRow.appendChild(span(doc, "muted", "Price not listed"));
  // The credit warning is the only flag in the price row, so the row never wraps.
  if (v8.credit) priceRow.appendChild(chip(doc, "card-credit " + (v8.credit.tone === "warn" ? "warn" : "neutral"), v8.credit.tone === "warn" ? "!" : "", v8.credit.label));
  card.appendChild(priceRow);

  // Plain-English 2-line summary from the deals API (product facts). The money-angle line stays in Detail.
  const summary = presented.cardSummary || "";
  card.appendChild(paragraph(doc, summary ? "card-summary" : "card-summary muted", summary || "No product summary yet"));
  const hide = button(doc, "touch btn btn-secondary btn-hide", presented.hidden ? "Unhide" : "Hide");
  hide.setAttribute("aria-label", (presented.hidden ? "Unhide " : "Hide ") + presented.name);
  hide.addEventListener("click", (event) => {
    if (event && typeof event.preventDefault === "function") event.preventDefault();
    if (event && typeof event.stopPropagation === "function") event.stopPropagation();
    if (presented.hidden) {
      if (actions.unhideDeal) actions.unhideDeal(presented.slug);
    } else if (actions.hideDeal) actions.hideDeal(presented.slug);
  });
  card.appendChild(hide);
  return card;
}

function resultLine(doc, state, body, shown, actions) {
  const line = el(doc, "div", "result-line");
  const total = body && typeof body.total === "number" ? body.total : shown;
  const textBox = el(doc, "div", "result-text");
  const noun = state.hidden === "only" ? (total === 1 ? " hidden deal" : " hidden deals") : (total === 1 ? " deal" : " deals");
  textBox.appendChild(paragraph(doc, "result-count", "Showing " + shown + " of " + total + noun));
  line.appendChild(textBox);
  const sort = selectBox(doc, "sort", SORT_LABELS, state.sort || "v8", "deal-sort");
  sort.addEventListener("change", () => actions.apply({ sort: sort.value === "v8" ? "" : sort.value }));
  line.appendChild(field(doc, "Sort", sort, "deal-sort"));
  return line;
}

function activeChips(doc, state, actions) {
  const items = [];
  const apiLabel = API_FILTERS.find(([v]) => v === state.apiStatus);
  if (apiLabel) items.push(["API status: " + apiLabel[1], { apiStatus: "" }]);
  if (state.runtime) items.push(["Runtime: " + (RUNTIME_OPTIONS.find(([v]) => v === state.runtime) || ["", state.runtime])[1], { runtime: "" }]);
  if (state.resale) items.push(["Resale tier: " + (state.resale === "yes" ? "Has one" : "None"), { resale: "" }]);
  if (state.unlock) items.push(["Credit warning: " + (state.unlock === "yes" ? "Day-60 unlock" : "No Day-60 unlock"), { unlock: "" }]);
  if (state.minScore) items.push(["Score at least " + state.minScore, { minScore: "" }]);
  if (state.stream) items.push(["Money angle: " + humanize(state.stream), { stream: "" }]);
  if (state.status === "all" || state.status === "gone") items.push([state.status === "gone" ? "Ended deals only" : "Showing ended deals", { status: "" }]);
  if (state.search) items.push(["Search: " + state.search, { search: "" }]);
  if (items.length === 0) return null;
  const box = el(doc, "div", "active-filters");
  for (const [label, patch] of items) {
    const b = button(doc, "touch chip-btn chip-remove", "");
    b.appendChild(span(doc, "", label));
    b.appendChild(span(doc, "glyph", "\u2715"));
    b.setAttribute("aria-label", "Remove " + label);
    b.addEventListener("click", () => actions.apply(patch));
    box.appendChild(b);
  }
  return box;
}

function renderDeals(doc, root, state, data, actions) {
  const body = data.deals;
  const rows = body && Array.isArray(body.deals) ? body.deals : [];
  const slugs = priceChangeSlugs(data.priceEvents);
  const now = Date.now();
  const presented = rows.map((row) => presentDeal(row, slugs, now)).filter((p) => p.v8.listable);
  for (const item of presented) item.hidden = state.hidden === "only";
  root.appendChild(heading(doc, "h2", "visually-hidden", "Deals"));
  root.appendChild(resultLine(doc, state, body, presented.length, actions));
  const chips = activeChips(doc, state, actions);
  if (chips) root.appendChild(chips);
  if (presented.length === 0) {
    const empty = el(doc, "div", "empty");
    const hiddenOnly = state.hidden === "only";
    empty.appendChild(paragraph(doc, "", hiddenOnly && activeFilterCount(state) === 0 && !state.search && !state.v8Verdict ? "No hidden deals." : "No deals match."));
    const reset = button(doc, "touch btn btn-secondary", hiddenOnly ? "Show all deals" : "Reset filters");
    reset.setAttribute("id", "reset-empty");
    reset.addEventListener("click", () => actions.apply(hiddenOnly ? { hidden: "", ...RESET, v8Verdict: "", search: "" } : { ...RESET, v8Verdict: "", search: "" }));
    empty.appendChild(reset);
    root.appendChild(empty);
  } else {
    const grid = el(doc, "div", "deal-grid");
    for (const item of presented) grid.appendChild(dealCard(doc, item, actions));
    root.appendChild(grid);
  }
  const page = body && typeof body.page === "number" ? body.page : state.page;
  const limit = body && typeof body.limit === "number" ? body.limit : PAGE_LIMIT;
  const total = body && typeof body.total === "number" ? body.total : presented.length;
  if (total > limit) root.appendChild(pager(doc, "Deal pages", page, total, limit, (next) => actions.setPage(next)));
  // Operator note: kept out of the scan row, shown quietly at the bottom of the list.
  const facets = body && body.facets && typeof body.facets === "object" ? body.facets : {};
  const waiting = typeof facets.api_pending === "number" ? facets.api_pending : 0;
  if (waiting > 0) root.appendChild(paragraph(doc, "list-footnote muted small", waiting + (waiting === 1 ? " deal" : " deals") + " waiting for an API check"));
}

// ---------- detail dialog ----------
// Sections open by default: the ones that explain the product and what to buy. The rest start closed.
const OPEN_SECTIONS = new Set(["d-does", "d-buy", "d-api"]);

/** A detail section the reader can open and close (mobile and desktop). */
function section(doc, id, title) {
  const node = el(doc, "details", "d-section");
  if (OPEN_SECTIONS.has(id)) node.setAttribute("open", "");
  const summary = el(doc, "summary", "d-section-head touch");
  summary.appendChild(heading(doc, "h3", "", title)).setAttribute("id", id);
  node.appendChild(summary);
  return node;
}

function tierRows(v8) {
  const roles = [
    ["best_own_use_tier", "Best own use"],
    ["best_resale_tier", "Best resale tier"],
    ["best_value_tier", "Best value"],
    ["minimum_viable_tier", "Minimum viable"],
    ["entry_tier", "Entry"],
  ];
  const merged = new Map();
  for (const [key, role] of roles) {
    const tier = parseTier(v8[key]);
    if (!tier) continue;
    const id = String(v8[key]).trim();
    if (!merged.has(id)) merged.set(id, { ...tier, roles: [], own: false, resale: false });
    const row = merged.get(id);
    row.roles.push(role);
    if (key === "best_own_use_tier") row.own = true;
    if (key === "best_resale_tier") row.resale = true;
  }
  return [...merged.values()].sort((a, b) => (b.own - a.own) || (b.resale - a.resale)
    || ((a.price == null ? Infinity : a.price) - (b.price == null ? Infinity : b.price)));
}

function tierBlock(doc, v8) {
  const block = section(doc, "d-tiers", "Tier comparison");
  const rows = tierRows(v8);
  if (rows.length === 0) {
    block.appendChild(paragraph(doc, "muted", "No tiers listed."));
    return block;
  }
  const list = el(doc, "ul", "tier-list");
  for (const row of rows) {
    const item = el(doc, "li", "tier" + (row.own ? " tier-own" : row.resale ? " tier-resale" : ""));
    const top = el(doc, "div", "tier-top");
    top.appendChild(span(doc, "tier-name", row.name));
    top.appendChild(span(doc, "tier-price", row.price == null ? "Price not listed" : formatMoney(row.price)));
    item.appendChild(top);
    if (row.own) item.appendChild(chip(doc, "v-buy", "\u2605", "Recommended for own use"));
    else if (row.resale) item.appendChild(chip(doc, "v-owned", "", "Resale pick"));
    let why = row.roles.join(", ");
    if (row.resale && typeof v8.resale_signal === "string" && v8.resale_signal !== "") why += " (resale signal: " + v8.resale_signal + ")";
    item.appendChild(paragraph(doc, "muted small", why));
    list.appendChild(item);
  }
  block.appendChild(list);
  if (!parseTier(v8.best_resale_tier)) block.appendChild(paragraph(doc, "muted small", "No resale tier recommended."));
  return block;
}

function apiBlock(doc, v8, presented) {
  const block = section(doc, "d-api", "API integration");
  const top = el(doc, "p", "card-row");
  top.appendChild(apiBadgeEl(doc, presented.api));
  top.appendChild(span(doc, "api-score", "API score " + presented.apiScore));
  block.appendChild(top);
  if (presented.unlock) block.appendChild(paragraph(doc, "", "Unlocked by " + presented.unlock));
  block.appendChild(paragraph(doc, "", v8.api_status === "no_api" ? NO_API_TEXT : apiNote(v8)));
  if (v8.api_status === "no_api" && apiNote(v8) !== NO_API_TEXT) block.appendChild(paragraph(doc, "muted small", apiNote(v8)));
  if (v8.api_status !== "no_api") block.appendChild(paragraph(doc, "small", ltdLine(v8.api_ltd_access)));
  const src = el(doc, "p", "source-line");
  const host = hostOf(v8.api_source);
  if (host) {
    src.appendChild(span(doc, "", "Source: "));
    const a = appendLink(src, doc, "touch-inline", host, v8.api_source);
    markNewTab(doc, a);
  } else {
    src.appendChild(span(doc, "", "Source: " + textOr(v8.api_source, "not linked")));
  }
  const checked = shortDate(v8.api_verified_at);
  if (checked) src.appendChild(span(doc, "muted", " Checked " + checked));
  block.appendChild(src);
  return block;
}

/** Founder answers about API/credits, plus a drafted question and a link to ask on AppSumo. */
function askBlock(doc, v8, slug, detailsRow) {
  const qa = parseQa(detailsRow.qa_answers_json);
  const draft = draftQuestion(v8);
  if (!draft && qa.answered.length === 0 && qa.waiting.length === 0) return null;
  const block = section(doc, "d-ask", "Ask the founder");
  if (qa.answered.length > 0) block.setAttribute("open", "");
  for (const item of qa.answered) {
    const box = el(doc, "div", "qa-item");
    box.appendChild(paragraph(doc, "qa-q", item.topic + " question: " + item.title + (item.created ? " (" + shortDateOr(item.created) + ")" : "")));
    box.appendChild(paragraph(doc, "qa-a", "Founder: " + item.answer));
    block.appendChild(box);
  }
  if (qa.waiting.length > 0) {
    block.appendChild(paragraph(doc, "small", "Waiting for the founder:"));
    bulletList(doc, block, qa.waiting.map((w) => w.title + (w.created ? " (" + shortDateOr(w.created) + ")" : "")), "");
  }
  if (draft) {
    block.appendChild(paragraph(doc, "small", "Not confirmed yet. Suggested question to post on AppSumo:"));
    block.appendChild(paragraph(doc, "ask-draft", draft));
    const row = el(doc, "div", "ask-actions");
    const copy = button(doc, "touch btn btn-secondary", "Copy question");
    copy.addEventListener("click", () => {
      const nav = doc.defaultView && doc.defaultView.navigator;
      const done = () => setText(copy, "Copied");
      if (nav && nav.clipboard && nav.clipboard.writeText) nav.clipboard.writeText(draft).then(done, () => setText(copy, "Copy failed: select the text"));
    });
    row.appendChild(copy);
    const url = questionsUrl(slug);
    if (url) markNewTab(doc, appendLink(row, doc, "touch btn btn-primary ask-link", "Ask on AppSumo", url));
    block.appendChild(row);
    block.appendChild(paragraph(doc, "muted small", "The daily scan checks AppSumo's newest questions and shows the founder's answer here."));
  }
  if (qa.checked) block.appendChild(paragraph(doc, "muted small", "Q&A last checked " + shortDateOr(qa.checked)));
  return block;
}

function shortDateOr(value) {
  return shortDate(value) || value;
}

function meterRow(doc, label, value, max) {
  const row = el(doc, "div", "meter-row");
  row.appendChild(span(doc, "meter-label", label));
  const m = el(doc, "meter");
  m.setAttribute("min", "0");
  m.setAttribute("max", String(max));
  const num = typeof value === "number" && Number.isFinite(value) ? value : null;
  m.setAttribute("value", String(num == null ? 0 : Math.max(0, Math.min(max, num))));
  m.setAttribute("aria-label", label);
  row.appendChild(m);
  row.appendChild(span(doc, "meter-num", num == null ? "n/a" : formatScore(num)));
  return row;
}

function priceTable(doc, rows) {
  const list = (Array.isArray(rows) ? rows : []).slice(-5).reverse();
  if (list.length === 0) return paragraph(doc, "muted", "No history");
  const table = el(doc, "table", "mini-table");
  const head = el(doc, "tr");
  for (const label of ["Date", "Price", "Plus price", "Original"]) head.appendChild(heading(doc, "th", "", label));
  table.appendChild(head);
  for (const row of list) {
    const tr = el(doc, "tr");
    for (const value of [formatWhen(row.observed_at), formatMoney(row.price), formatMoney(row.plus_price), formatMoney(row.original_price)]) {
      tr.appendChild(heading(doc, "td", "", value));
    }
    table.appendChild(tr);
  }
  return table;
}

function eventList(doc, rows) {
  const list = (Array.isArray(rows) ? rows : []).slice(0, 5);
  if (list.length === 0) return paragraph(doc, "muted", "No history");
  return kvListFromEvents(doc, list);
}

function kvListFromEvents(doc, list) {
  const ul = el(doc, "ul", "plain-list");
  for (const e of list) {
    const li = el(doc, "li");
    setText(li, formatWhen(e.at) + ": " + humanize(textOr(e.kind, "event")) + (e.note ? ". " + e.note : ""));
    ul.appendChild(li);
  }
  return ul;
}

function details(doc, title, content) {
  const box = el(doc, "details", "d-details");
  box.appendChild(heading(doc, "summary", "touch", title));
  box.appendChild(content);
  return box;
}

/** Fill <dialog id="deal-dialog"> for the open deal. app.js calls showModal() and handles focus. */
export function renderDealDialog(doc, dialog, state, data, actions) {
  clear(dialog);
  const head = el(doc, "div", "dialog-head");
  const title = heading(doc, "h2", "dialog-title", "Loading");
  title.setAttribute("id", "deal-title");
  title.setAttribute("tabindex", "-1");
  head.appendChild(title);
  const close = button(doc, "touch btn btn-secondary", "Close");
  close.addEventListener("click", () => actions.closeDeal());
  head.appendChild(close);
  dialog.appendChild(head);
  const body = el(doc, "div", "dialog-body");
  dialog.appendChild(body);
  if (data && data.dealError) {
    setText(title, "Deal");
    body.appendChild(paragraph(doc, "banner", data.dealError));
    return;
  }
  const payload = data && data.deal;
  if (!payload || !payload.deal) {
    body.appendChild(paragraph(doc, "muted", "Loading"));
    return;
  }
  const presented = presentDeal({ ...payload.deal, latest_v8: payload.latest_v8 }, null);
  setText(title, presented.name);
  const v8 = payload.latest_v8 && typeof payload.latest_v8 === "object" ? payload.latest_v8 : null;
  if (!v8 || !presented.v8.listable) {
    body.appendChild(paragraph(doc, "muted", "This deal is waiting for an API check and a v8.2 score."));
    return;
  }
  const p = presented.v8;
  const scoreRow = el(doc, "div", "card-row d-score");
  scoreRow.appendChild(verdictBadge(doc, p.verdict));
  scoreRow.appendChild(span(doc, "score", p.score));
  scoreRow.appendChild(span(doc, "muted", MODEL + " score"));
  body.appendChild(scoreRow);
  const proof = p.confidence ? "Proof: " + p.confidence + (typeof v8.reviews === "number" ? ", " + v8.reviews + " reviews" : "") : "Proof: not rated";
  const scored = shortDate(v8.scored_at);
  body.appendChild(paragraph(doc, "muted small", proof + (scored ? ". Scored " + scored : "")));

  const cta = el(doc, "div", "cta-bar");
  if (presented.url) {
    const a = appendLink(cta, doc, "btn btn-primary btn-cta", "Open on AppSumo", presented.url);
    markNewTab(doc, a);
  } else cta.appendChild(paragraph(doc, "muted", "AppSumo link unavailable"));
  if (presented.vendorUrl) {
    const a = appendLink(cta, doc, "touch-inline", "Vendor site", presented.vendorUrl);
    markNewTab(doc, a);
  }
  const hiddenNow = Boolean(data && data.hidden);
  const hide = button(doc, "touch btn btn-secondary btn-hide", hiddenNow ? "Unhide" : "Hide");
  hide.setAttribute("aria-label", (hiddenNow ? "Unhide " : "Hide ") + presented.name);
  hide.addEventListener("click", () => {
    if (hiddenNow) {
      if (actions.unhideDeal) actions.unhideDeal(presented.slug);
    } else if (actions.hideDeal) actions.hideDeal(presented.slug);
  });
  cta.appendChild(hide);
  body.appendChild(cta);

  const detailsRow = payload.deal_details && typeof payload.deal_details === "object" ? payload.deal_details : {};
  const product = payload.product && typeof payload.product === "object" ? payload.product : null;
  const does = whatItDoes({ product, deal: payload.deal, v8, details: detailsRow });
  if (does.summary || (does.bullets && does.bullets.length)) {
    const block = section(doc, "d-does", "What it does");
    block.className = (block.className ? block.className + " " : "") + "d-does";
    if (does.summary) block.appendChild(paragraph(doc, "does-summary", does.summary));
    if (does.bullets && does.bullets.length) bulletList(doc, block, does.bullets, "");
    body.appendChild(block);
  }

  const buy = section(doc, "d-buy", "What to buy");
  if (p.own) buy.appendChild(paragraph(doc, "", "Own use: " + p.own.name + (p.own.price != null ? ". Price " + formatMoney(p.own.price) : "")));
  else buy.appendChild(paragraph(doc, "muted", "No own-use tier listed."));
  if (p.resale) buy.appendChild(paragraph(doc, "", "Resale: " + p.resale.name + (p.resale.price != null ? ". Price " + formatMoney(p.resale.price) : "")));
  else buy.appendChild(paragraph(doc, "muted", "No resale tier"));
  body.appendChild(buy);
  body.appendChild(apiBlock(doc, v8, p));
  body.appendChild(tierBlock(doc, v8));

  const angle = section(doc, "d-angle", "Ways to earn with it");
  angle.appendChild(paragraph(doc, "", p.angle || "No passive-income angle found yet"));
  const others = parseStreams(v8.potential_streams).slice(1, 4).map((s) => humanize(s.id) + (s.model ? ": " + s.model : ""));
  if (others.length > 0) {
    angle.appendChild(paragraph(doc, "small", "Also possible:"));
    bulletList(doc, angle, others, "No other angles listed");
  } else angle.appendChild(paragraph(doc, "muted small", "No other angles listed"));
  if (v8.rtm_fit === true) angle.appendChild(paragraph(doc, "small", "RTM ops fit: yes"));
  body.appendChild(angle);

  const credits = section(doc, "d-credits", "Credits");
  credits.appendChild(paragraph(doc, "", creditText(v8.credit_model)));
  const { delayed } = splitCredit(v8.credit_model);
  if (p.credit) {
    const line = el(doc, "p", "card-row");
    line.appendChild(chip(doc, p.credit.tone === "warn" ? "warn" : "neutral", p.credit.tone === "warn" ? "!" : "", p.credit.label));
    credits.appendChild(line);
  }
  if ((delayed || v8.delayed_unlock === true) && presented.refundDays != null && presented.refundDays < 60) {
    credits.appendChild(paragraph(doc, "small", "Credits unlock on day 60, so you cannot test full capacity inside a short refund window."));
  }
  body.appendChild(credits);
  const ask = askBlock(doc, v8, presented.slug, detailsRow);
  if (ask) body.appendChild(ask);

  const trail = verifyTrail(v8);
  const checked = section(doc, "d-checked", "How the score was checked");
  if (trail.source) checked.appendChild(paragraph(doc, "small", trail.source));
  if (trail.steps.length > 0) bulletList(doc, checked, trail.steps, "");
  else checked.appendChild(paragraph(doc, "muted small", "No extra check was needed beyond the score rules."));
  if (trail.capped) checked.appendChild(paragraph(doc, "small d-capped", trail.capped));
  const dossier = dossierHref(presented.slug, data && data.dossiers);
  if (dossier) {
    const dl = el(doc, "a", "touch-inline d-dossier");
    setText(dl, "Open the full dossier");
    dl.setAttribute("href", dossier);
    dl.setAttribute("target", "_blank");
    dl.setAttribute("rel", "noopener");
    checked.appendChild(dl);
  } else checked.appendChild(paragraph(doc, "muted small", "Dossier: not built yet for this deal."));
  body.appendChild(checked);

  const risks = section(doc, "d-risks", "Risks and notes");
  const lines = [...riskLines(v8), ...flagLines(detailsRow.qa_red_flags_json)];
  lines.push(presented.refundDays != null ? "Refund window: " + presented.refundDays + " days" : "Refund window not known");
  bulletList(doc, risks, lines, "No risks recorded.");
  body.appendChild(risks);

  const math = section(doc, "d-math", MODEL + " score breakdown");
  for (const [key, label] of MODEL_HORIZONS) math.appendChild(meterRow(doc, label, v8[key], 100));
  for (const [key, label, max] of MODEL_LENSES) math.appendChild(meterRow(doc, label, v8[key], max));
  body.appendChild(math);

  body.appendChild(details(doc, "Deal facts", kvList(doc, [
    ["Listing type", presented.listing],
    ["AppSumo list price", presented.price],
    ["Plus price", presented.plus],
    ["Original price", presented.original],
    ["Ends", textOr(payload.deal.deadline_et, "No deadline")],
    ["Refund days", presented.refundDays == null ? "n/a" : String(presented.refundDays)],
    ["AppSumo rating", presented.rating],
    ["Status", presented.status],
    ["Slug", presented.slug],
  ])));
  const hist = el(doc, "div");
  hist.appendChild(priceTable(doc, payload.price_history));
  hist.appendChild(eventList(doc, payload.events));
  body.appendChild(details(doc, "Price and change history", hist));
  const say = el(doc, "div");
  say.appendChild(paragraph(doc, "", textOr(detailsRow.reviews_summary, "None")));
  bulletList(doc, say, reviewLines(detailsRow.top_reviews_json).slice(0, 3), "No reviews quoted.");
  body.appendChild(details(doc, "What buyers say", say));
}

// ---------- owned and runs ----------
function renderOwned(doc, root, state, data, actions) {
  root.appendChild(heading(doc, "h2", "", "Owned tools"));
  root.appendChild(paragraph(doc, "hint", "Owned tools show public fields and a code count. Purchase date and refund-by stay blank until someone fills them in."));
  const body = data.owned;
  const tools = body && Array.isArray(body.owned_tools) ? body.owned_tools : [];
  if (tools.length === 0) {
    root.appendChild(paragraph(doc, "muted", "No owned tools are stored yet."));
    return;
  }
  const grid = el(doc, "div", "deal-grid");
  for (const tool of tools) {
    const shown = presentOwned(tool);
    const card = el(doc, "article", "deal-card info-card");
    card.appendChild(heading(doc, "h3", "card-name", shown.name));
    const links = el(doc, "p", "card-row");
    if (safeHttpUrl(tool.appsumo_url)) appendLink(links, doc, "touch-inline", "AppSumo", tool.appsumo_url);
    if (safeHttpUrl(tool.vendor_url)) appendLink(links, doc, "touch-inline", "Vendor", tool.vendor_url);
    card.appendChild(links);
    card.appendChild(kvList(doc, [...OWNED_LABELS.map(([key, label]) => [label, shown[key]]), ["Refund countdown", shown.refund_countdown]]));
    grid.appendChild(card);
  }
  root.appendChild(grid);
  const page = body && typeof body.page === "number" ? body.page : state.page;
  const limit = body && typeof body.limit === "number" ? body.limit : OWNED_LIMIT;
  const total = body && typeof body.total === "number" ? body.total : tools.length;
  if (total > limit) root.appendChild(pager(doc, "Owned pages", page, total, limit, (next) => actions.setPage(next)));
}

function renderRuns(doc, root, state, data, actions) {
  root.appendChild(heading(doc, "h2", "", "Runs"));
  const runsBody = data.runs;
  const runs = runsBody && Array.isArray(runsBody.runs) ? runsBody.runs : [];
  if (runs.length === 0) root.appendChild(paragraph(doc, "muted", "No runs are stored yet."));
  else {
    const grid = el(doc, "div", "deal-grid");
    for (const run of runs) {
      const card = el(doc, "article", "deal-card info-card");
      card.appendChild(heading(doc, "h3", "card-name", textOr(run.run_id, "Run")));
      card.appendChild(kvList(doc, [
        ["Workflow", textOr(run.workflow, "n/a")],
        ["Trigger", textOr(run.run_trigger, "n/a")],
        ["Started", formatWhen(run.started_at)],
        ["Finished", formatWhen(run.finished_at)],
        ["Status", runStatus(run.ok)],
        ["New", run.new_count == null ? "n/a" : String(run.new_count)],
        ["Changed", run.changed_count == null ? "n/a" : String(run.changed_count)],
      ]));
      grid.appendChild(card);
    }
    root.appendChild(grid);
    const page = runsBody && typeof runsBody.page === "number" ? runsBody.page : state.page;
    const limit = runsBody && typeof runsBody.limit === "number" ? runsBody.limit : PAGE_LIMIT;
    const total = runsBody && typeof runsBody.total === "number" ? runsBody.total : runs.length;
    if (total > limit) root.appendChild(pager(doc, "Run pages", page, total, limit, (next) => actions.setPage(next)));
  }
  root.appendChild(heading(doc, "h3", "", "Events"));
  const eventsBody = data.events;
  const events = eventsBody && Array.isArray(eventsBody.events) ? eventsBody.events : [];
  if (events.length === 0) root.appendChild(paragraph(doc, "muted", "No events."));
  else {
    const ul = el(doc, "ul", "plain-list event-list");
    for (const e of events) {
      const li = el(doc, "li");
      setText(li, formatWhen(e.at) + ": " + humanize(textOr(e.kind, "event")) + " " + textOr(e.slug, "") + (e.field ? " (" + e.field + ": " + textOr(e.old_value, "none") + " to " + textOr(e.new_value, "none") + ")" : "") + (e.note ? ". " + e.note : ""));
      ul.appendChild(li);
    }
    root.appendChild(ul);
  }
  const epage = eventsBody && typeof eventsBody.page === "number" ? eventsBody.page : state.epage;
  const elimit = eventsBody && typeof eventsBody.limit === "number" ? eventsBody.limit : EVENTS_LIMIT;
  const etotal = eventsBody && typeof eventsBody.total === "number" ? eventsBody.total : events.length;
  if (etotal > elimit) root.appendChild(pager(doc, "Event pages", epage, etotal, elimit, (next) => actions.setEpage(next)));
}

export function renderResults(doc, root, state, data, actions) {
  clear(root);
  root.setAttribute("data-view", state.view);
  if (data && data.error) {
    const banner = el(doc, "div", "banner");
    banner.setAttribute("role", "alert");
    banner.appendChild(paragraph(doc, "", data.error));
    const again = button(doc, "touch btn btn-secondary", "Try again");
    again.addEventListener("click", () => {
      if (actions.retry) actions.retry();
    });
    banner.appendChild(again);
    root.appendChild(banner);
    return;
  }
  if (state.view === "owned") renderOwned(doc, root, state, data || {}, actions);
  else if (state.view === "runs") renderRuns(doc, root, state, data || {}, actions);
  else renderDeals(doc, root, state, data || {}, actions);
}
