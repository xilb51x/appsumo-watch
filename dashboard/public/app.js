// Wires the static shell to the read API. Refresh uses fetch, not a page reload.

import { getJson, postJson } from "./api.js";
import { runInvestigate } from "./investigate.js";
import { setText } from "./dom.js";
import { formatWhen } from "./format.js";
import { nextPoll } from "./poll.js";
import { renderFilters, renderResults } from "./render.js";
import { applyPatch, filtersKey, parseState, requestsFor, serializeState } from "./urlstate.js";

const filtersEl = document.querySelector("#filters");
const resultsEl = document.querySelector("#results");
const statusEl = document.querySelector("#status-line");
const pollBtn = document.querySelector("#poll-toggle");
const tabs = {
  deals: document.querySelector("#tab-deals"),
  watch: document.querySelector("#tab-watch"),
  owned: document.querySelector("#tab-owned"),
  runs: document.querySelector("#tab-runs"),
};

let paused = false;
let timer = 0;
let seq = 0;
let drawnKey = "";
let lastDeal = "";
let investigateState = { phase: "idle", message: "", slug: "" };

function stateNow() {
  return parseState(location.search);
}

function markTabs(state) {
  for (const [view, tab] of Object.entries(tabs)) {
    if (!tab) continue;
    const on = state.view === view;
    tab.classList.toggle("is-active", on);
    if (on) tab.setAttribute("aria-current", "page");
    else tab.removeAttribute("aria-current");
  }
}

async function fetchAll(state) {
  const entries = await Promise.all(requestsFor(state).map(async (req) => {
    try {
      return [req.key, { ok: true, body: await getJson(req.path) }];
    } catch (err) {
      const message = err instanceof Error ? err.message : "Request failed";
      return [req.key, { ok: false, error: message }];
    }
  }));
  return Object.fromEntries(entries);
}

function unpack(packed) {
  const data = {
    error: null,
    dealError: null,
    deals: null,
    owned: null,
    runs: null,
    events: null,
    priceEvents: { events: [] },
    deal: null,
  };
  for (const [key, item] of Object.entries(packed)) {
    if (!item.ok) {
      if (key === "deal") data.dealError = item.error;
      else if (key === "priceEvents") data.priceEvents = { events: [] };
      else data.error = data.error ? data.error + " " + item.error : item.error;
    } else if (key === "deal") data.deal = item.body;
    else data[key] = item.body;
  }
  return data;
}

function go(state) {
  const search = serializeState(state);
  const next = location.pathname + search;
  if (next !== location.pathname + location.search) history.pushState(null, "", next);
  return refresh();
}

const actions = {
  apply(patch) {
    const result = applyPatch(stateNow(), patch);
    if (result.error) {
      setText(statusEl, result.error);
      return;
    }
    go(result.state);
  },
  setPage(page) {
    go(applyPatch(stateNow(), { page }).state);
  },
  setEpage(epage) {
    const state = stateNow();
    go(applyPatch(state, { epage, page: state.page }).state);
  },
  openDeal(slug) {
    const state = stateNow();
    go(applyPatch(state, { deal: slug, page: state.page }).state);
  },
  closeDeal() {
    const state = stateNow();
    go(applyPatch(state, { deal: "", page: state.page }).state);
  },
  investigate(slug, baseline) {
    if (investigateState.phase === "pending" && investigateState.slug === slug) return;
    runInvestigate({
      slug,
      baseline,
      post: (value) => postJson("/api/investigate", { slug: value }),
      loadDeal: (value) => getJson("/api/deal/" + value),
      onUpdate(next) {
        investigateState = { phase: next.phase, message: next.message, slug };
        if (stateNow().deal === slug) refresh();
      },
    });
  },
};

async function refresh() {
  const state = stateNow();
  const my = ++seq;
  markTabs(state);
  setText(statusEl, "Loading\u2026");
  let data;
  try {
    data = unpack(await fetchAll(state));
  } catch (err) {
    data = { error: err instanceof Error ? err.message : "Request failed", priceEvents: { events: [] } };
  }
  if (my !== seq) return;
  const key = filtersKey(state);
  if (key !== drawnKey) {
    renderFilters(document, filtersEl, state, actions);
    drawnKey = key;
  }
  if (investigateState.slug === state.deal) data.investigate = investigateState;
  renderResults(document, resultsEl, state, data, actions);
  if (state.deal && state.deal !== lastDeal) {
    const drawer = document.getElementById("deal-drawer");
    if (drawer && typeof drawer.scrollIntoView === "function") drawer.scrollIntoView({ block: "start" });
  }
  lastDeal = state.deal;
  if (data.error) setText(statusEl, data.error);
  else setText(statusEl, "Updated " + formatWhen(new Date().toISOString()));
}

function schedule() {
  window.clearTimeout(timer);
  timer = 0;
  const delay = nextPoll({ paused, hidden: document.hidden });
  if (delay == null) return;
  timer = window.setTimeout(() => {
    timer = 0;
    refresh().finally(schedule);
  }, delay);
}

pollBtn.addEventListener("click", () => {
  paused = !paused;
  pollBtn.setAttribute("aria-pressed", paused ? "true" : "false");
  setText(pollBtn, paused ? "Resume refresh" : "Pause refresh");
  window.clearTimeout(timer);
  timer = 0;
  if (!paused && !document.hidden) refresh().finally(schedule);
});

document.addEventListener("visibilitychange", () => {
  window.clearTimeout(timer);
  timer = 0;
  if (!document.hidden && !paused) refresh().finally(schedule);
});

window.addEventListener("popstate", () => {
  drawnKey = "";
  refresh();
});

for (const [view, tab] of Object.entries(tabs)) {
  if (!tab) continue;
  tab.addEventListener("click", (event) => {
    event.preventDefault();
    const result = applyPatch(stateNow(), { view });
    if (!result.error) go(result.state);
  });
}

refresh().finally(schedule);
