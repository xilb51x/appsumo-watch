// Wires the static shell to the read API. Refresh uses fetch, not a page reload.
// The deal Detail is a native <dialog> (showModal: focus trap, Esc, inert page). The 60-second
// refresh never rebuilds an open dialog, and /api/deal/<slug> is fetched only when the slug changes.

import { ApiError, getDossierIndex, getJson } from "./api.js";
import { setText } from "./dom.js";
import { formatWhen } from "./format.js";
import { nextPoll } from "./poll.js";
import { renderDealDialog, renderFilterSheet, renderFilters, renderResults } from "./render.js";
import { MOBILE_PAGE_LIMIT, PAGE_LIMIT, applyPatch, dealPath, filtersKey, parseState, requestsFor, serializeState } from "./urlstate.js";

const filtersEl = document.querySelector("#filters");
const resultsEl = document.querySelector("#results");
const statusEl = document.querySelector("#status-line");
const pollBtn = document.querySelector("#poll-toggle");
const dealDialog = document.querySelector("#deal-dialog");
const filtersDialog = document.querySelector("#filters-dialog");
const tabs = {
  deals: document.querySelector("#tab-deals"),
  owned: document.querySelector("#tab-owned"),
  runs: document.querySelector("#tab-runs"),
};

let paused = false;
let timer = 0;
let seq = 0;
let drawnKey = "";
let lastListText = "";
let openSlug = "";
let opener = null;

function narrow() {
  return typeof window.matchMedia === "function" && window.matchMedia("(max-width: 699px)").matches;
}

function stateNow() {
  const state = parseState(location.search);
  state.limit = narrow() ? MOBILE_PAGE_LIMIT : PAGE_LIMIT;
  return state;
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
      const status = err instanceof ApiError ? err.status : 0;
      return [req.key, { ok: false, error: message, status }];
    }
  }));
  return Object.fromEntries(entries);
}

function unpack(packed) {
  const data = { error: null, deals: null, owned: null, runs: null, events: null, priceEvents: { events: [] } };
  for (const [key, item] of Object.entries(packed)) {
    if (!item.ok) {
      if (key === "priceEvents") data.priceEvents = { events: [] };
      else data.error = data.error ? data.error + " " + item.error : item.error;
    } else data[key] = item.body;
  }
  return data;
}

function go(state) {
  const search = serializeState(state);
  const next = location.pathname + search;
  if (next !== location.pathname + location.search) history.pushState(null, "", next);
  return refresh();
}

function cardLinkFor(slug) {
  const card = resultsEl.querySelector('[data-slug="' + slug.replace(/[^a-z0-9-]/g, "") + '"] a.card-link');
  return card || null;
}

async function openDialogFor(slug) {
  if (!dealDialog) return;
  openSlug = slug;
  const state = stateNow();
  renderDealDialog(document, dealDialog, state, { deal: null }, actions);
  if (!dealDialog.open) {
    dealDialog.showModal();
    document.documentElement.classList.add("dialog-open");
  }
  focusTitle();
  const path = dealPath(slug);
  let data;
  try {
    const [deal, dossiers] = await Promise.all([getJson(path), getDossierIndex()]);
    data = { deal, dossiers };
  } catch (err) {
    data = { dealError: err instanceof Error ? err.message : "Request failed" };
  }
  if (openSlug !== slug) return;
  renderDealDialog(document, dealDialog, state, data, actions);
  focusTitle();
}

function focusTitle() {
  const title = dealDialog.querySelector("#deal-title");
  if (title) title.focus();
}

function closeDialogUi() {
  openSlug = "";
  if (dealDialog && dealDialog.open) dealDialog.close();
  document.documentElement.classList.remove("dialog-open");
  const back = (opener && document.contains(opener)) ? opener : null;
  const target = back || (opener && opener.dataset && opener.dataset.slug ? cardLinkFor(opener.dataset.slug) : null);
  if (target && typeof target.focus === "function") target.focus();
  opener = null;
}

function syncDialog(state) {
  if (state.view === "deals" && state.deal) {
    if (state.deal !== openSlug) openDialogFor(state.deal);
  } else if (openSlug) closeDialogUi();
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
    window.scrollTo(0, 0);
  },
  setEpage(epage) {
    const state = stateNow();
    go(applyPatch(state, { epage, page: state.page }).state);
  },
  openDeal(slug) {
    const active = document.activeElement;
    opener = active && active.classList && active.classList.contains("card-link") ? active : cardLinkFor(slug);
    if (opener) opener.dataset.slug = slug;
    const state = stateNow();
    go(applyPatch(state, { deal: slug, page: state.page }).state);
  },
  closeDeal() {
    const state = stateNow();
    closeDialogUi();
    go(applyPatch(state, { deal: "", page: state.page }).state);
  },
  openFilters() {
    if (!filtersDialog) return;
    renderFilterSheet(document, filtersDialog, stateNow(), actions);
    filtersDialog.showModal();
  },
  closeFilters() {
    if (filtersDialog && filtersDialog.open) filtersDialog.close();
    const btn = document.querySelector("#open-filters");
    if (btn) btn.focus();
  },
  retry() {
    lastListText = "";
    refresh();
  },
};

async function refresh() {
  const state = stateNow();
  const my = ++seq;
  markTabs(state);
  setText(statusEl, "Loading");
  let packed;
  try {
    packed = await fetchAll(state);
  } catch (err) {
    packed = { deals: { ok: false, error: err instanceof Error ? err.message : "Request failed", status: 0 } };
  }
  if (my !== seq) return;
  const data = unpack(packed);
  const key = filtersKey(state) + "\n" + state.limit;
  if (key !== drawnKey) {
    renderFilters(document, filtersEl, state, actions);
    drawnKey = key;
    lastListText = "";
  }
  // Skip re-rendering the list when the JSON is unchanged (keeps focus and scroll).
  const listText = JSON.stringify([state.view, data.error, data.deals, data.owned, data.runs, data.events,
    (data.priceEvents && data.priceEvents.events || []).length]);
  if (listText !== lastListText) {
    renderResults(document, resultsEl, state, data, actions);
    lastListText = listText;
  }
  syncDialog(state);
  if (data.error) setText(statusEl, "Could not refresh");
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

if (dealDialog) {
  dealDialog.addEventListener("cancel", (event) => {
    event.preventDefault();
    actions.closeDeal();
  });
  dealDialog.addEventListener("click", (event) => {
    if (event.target === dealDialog) actions.closeDeal();
  });
}
if (filtersDialog) {
  filtersDialog.addEventListener("click", (event) => {
    if (event.target === filtersDialog) actions.closeFilters();
  });
  filtersDialog.addEventListener("cancel", (event) => {
    event.preventDefault();
    actions.closeFilters();
  });
}

pollBtn.addEventListener("click", () => {
  paused = !paused;
  pollBtn.setAttribute("aria-pressed", paused ? "true" : "false");
  setText(pollBtn, paused ? "Resume" : "Pause");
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

// Old or invalid links (for example ?watch60=1) are rewritten once to the v8.2 URL they mean.
const canonical = serializeState(parseState(location.search));
if (canonical !== location.search) history.replaceState(null, "", location.pathname + canonical);

refresh().finally(schedule);
