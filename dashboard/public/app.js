// Wires the static shell to the read API. Refresh uses fetch, not a page reload.
// The deal Detail is a native <dialog> (showModal: focus trap, Esc, inert page). The 60-second
// refresh never rebuilds an open dialog, and /api/deal/<slug> is fetched only when the slug changes.

import { ApiError, getDossierIndex, getJson, postJson } from "./api.js";
import { button, el, setText } from "./dom.js";
import { formatWhen } from "./format.js";
import { forgetHide, materialSignature, readHidden, reconcileHidden, rememberHide, writeHidden } from "./hidden-state.js";
import { nextPoll } from "./poll.js";
import { hiddenPillLabel, renderDealDialog, renderFilterSheet, renderFilters, renderResults } from "./render.js";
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
let lastDeals = [];
let dialogPayload = null;
let dialogDossiers = null;
let hiddenSlugs = new Set();
// Cards ticked for a bulk hide (or unhide, in the hidden view). Cleared when the view changes.
const selected = new Set();
let selectBar = null;

function browserStorage() {
  try {
    return window.localStorage;
  } catch {
    return null;
  }
}

function noteHidden(records) {
  hiddenSlugs = new Set((Array.isArray(records) ? records : []).map((rec) => rec && rec.slug).filter((slug) => typeof slug === "string"));
}

function signatureForSlug(slug) {
  const row = lastDeals.find((deal) => deal && deal.slug === slug);
  if (row && typeof row.material_sig === "string" && row.material_sig) return row.material_sig;
  if (dialogPayload && dialogPayload.deal && dialogPayload.deal.slug === slug) {
    if (typeof dialogPayload.material_sig === "string" && dialogPayload.material_sig) return dialogPayload.material_sig;
    return materialSignature({
      ...dialogPayload.deal,
      latest_v8: dialogPayload.latest_v8,
      card_summary: dialogPayload.card_summary,
      feature_fp: dialogPayload.feature_fp,
    });
  }
  return row ? materialSignature(row) : "";
}

function paintDialog(state) {
  if (!dealDialog || !openSlug) return;
  renderDealDialog(document, dealDialog, state, {
    deal: dialogPayload,
    dossiers: dialogDossiers,
    hidden: hiddenSlugs.has(openSlug),
  }, actions);
}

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
      else if (key === "hidden") data.hidden = null;
      else data.error = data.error ? data.error + " " + item.error : item.error;
    } else data[key] = item.body;
  }
  return data;
}

function go(state) {
  const search = serializeState(state);
  const next = location.pathname + search;
  if (next !== location.pathname + location.search) {
    history.pushState(null, "", next);
    // Answer the tap at once: dim the list until the new results land.
    if (resultsEl && !state.deal) resultsEl.classList.add("is-loading");
  }
  return refresh();
}

// ---------- bulk select bar ----------
function hiddenView() {
  return stateNow().hidden === "only";
}

function paintSelectBar() {
  if (!selectBar) {
    selectBar = el(document, "div", "select-bar");
    selectBar.setAttribute("role", "region");
    selectBar.setAttribute("aria-label", "Selected deals");
    const count = el(document, "p", "select-count");
    count.setAttribute("aria-live", "polite");
    const go = button(document, "btn btn-primary select-go", "Hide");
    go.addEventListener("click", () => {
      const slugs = [...selected];
      if (slugs.length) changeHidden(slugs, hiddenView() ? "unhide" : "hide");
    });
    const clearBtn = button(document, "btn btn-secondary select-clear", "Clear");
    clearBtn.addEventListener("click", () => clearSelection());
    selectBar.append(count, go, clearBtn);
    document.body.appendChild(selectBar);
  }
  const n = selected.size;
  selectBar.classList.toggle("is-open", n > 0);
  document.documentElement.classList.toggle("has-select-bar", n > 0);
  setText(selectBar.querySelector(".select-count"), n + " selected");
  setText(selectBar.querySelector(".select-go"), (hiddenView() ? "Unhide " : "Hide ") + n);
}

function clearSelection() {
  selected.clear();
  for (const box of resultsEl.querySelectorAll(".card-check input")) box.checked = false;
  for (const card of resultsEl.querySelectorAll(".deal-card.is-selected")) card.classList.remove("is-selected");
  paintSelectBar();
}

function cardLinkFor(slug) {
  const card = resultsEl.querySelector('[data-slug="' + slug.replace(/[^a-z0-9-]/g, "") + '"] a.card-link');
  return card || null;
}

async function openDialogFor(slug) {
  if (!dealDialog) return;
  openSlug = slug;
  const state = stateNow();
  dialogPayload = null;
  renderDealDialog(document, dealDialog, state, { deal: null, hidden: hiddenSlugs.has(slug) }, actions);
  if (!dealDialog.open) {
    dealDialog.showModal();
    document.documentElement.classList.add("dialog-open");
  }
  focusTitle();
  const path = dealPath(slug);
  let data;
  try {
    const [deal, dossiers] = await Promise.all([getJson(path), getDossierIndex()]);
    dialogPayload = deal;
    dialogDossiers = dossiers;
    data = { deal, dossiers, hidden: hiddenSlugs.has(slug) };
  } catch (err) {
    dialogPayload = null;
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
  hideDeal(slug) {
    changeHidden([slug], "hide");
  },
  unhideDeal(slug) {
    changeHidden([slug], "unhide");
  },
  isSelected(slug) {
    return selected.has(slug);
  },
  toggleSelect(slug, on) {
    if (on) selected.add(slug);
    else selected.delete(slug);
    paintSelectBar();
  },
};

/** Take the cards off the page right away; the server call finishes in the background. */
function dropCards(slugs) {
  for (const slug of slugs) {
    const card = resultsEl.querySelector('[data-slug="' + slug.replace(/[^a-z0-9-]/g, "") + '"]');
    if (card) card.remove();
    selected.delete(slug);
  }
  paintSelectBar();
}

async function changeHidden(slugs, action) {
  const state = stateNow();
  const listed = new Set(lastDeals.map((deal) => deal && deal.slug));
  // Optimistic: hiding in the main list, or unhiding in the hidden list, removes the card now.
  if ((action === "hide") !== (state.hidden === "only")) dropCards(slugs.filter((slug) => listed.has(slug)));
  for (const slug of slugs) {
    if (action === "hide") hiddenSlugs.add(slug);
    else hiddenSlugs.delete(slug);
  }
  const pill = filtersEl && filtersEl.querySelector("[data-hidden]");
  if (pill) setText(pill, hiddenPillLabel(hiddenSlugs.size));
  setText(statusEl, (action === "hide" ? "Hid " : "Unhid ") + slugs.length + (slugs.length === 1 ? " deal" : " deals"));
  if (openSlug) paintDialog(state);
  try {
    const body = await postJson("/api/hidden", slugs.length === 1 ? { slug: slugs[0], action } : { slugs, action });
    if (body && Array.isArray(body.hidden)) {
      writeHidden(browserStorage(), body.hidden);
      noteHidden(body.hidden);
    }
  } catch (err) {
    const status = err instanceof ApiError ? err.status : 0;
    if (err instanceof ApiError && status !== 503) {
      setText(statusEl, err.message);
      lastListText = "";
      refresh(); // put back what the server did not save
      return;
    }
    let next = readHidden(browserStorage());
    for (const slug of slugs) {
      if (action === "hide") {
        const signature = signatureForSlug(slug);
        if (signature) next = rememberHide(next, slug, signature, new Date().toISOString());
      } else next = forgetHide(next, slug);
    }
    writeHidden(browserStorage(), next);
    noteHidden(next);
  }
  if (openSlug) paintDialog(state);
  lastListText = "";
  drawnKey = "";
  refresh();
}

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
  const serverList = data.hidden && Array.isArray(data.hidden.hidden) ? data.hidden.hidden : null;
  const serverFilters = Boolean(data.deals && data.deals.hidden_available === true);
  if (serverList) {
    writeHidden(browserStorage(), serverList);
    noteHidden(serverList);
  } else if (!serverFilters && data.deals && Array.isArray(data.deals.deals)) {
    const reconciled = reconcileHidden(readHidden(browserStorage()), data.deals.deals);
    if (reconciled.dropped.length > 0) writeHidden(browserStorage(), reconciled.kept);
    noteHidden(reconciled.kept);
    const keep = hiddenSlugs;
    data.deals.deals = data.deals.deals.filter((deal) => {
      const isHidden = deal && keep.has(deal.slug);
      return state.hidden === "only" ? isHidden : !isHidden;
    });
    data.deals.hidden_count = reconciled.kept.length;
  } else if (!serverList) {
    noteHidden(readHidden(browserStorage()));
  }
  lastDeals = data.deals && Array.isArray(data.deals.deals) ? data.deals.deals : [];
  const hiddenCount = data.deals && typeof data.deals.hidden_count === "number" ? data.deals.hidden_count : hiddenSlugs.size;
  state.hiddenCount = hiddenCount;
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
  resultsEl.classList.remove("is-loading");
  // Drop ticks for cards that are no longer on this page (filters, page or view changed).
  const onPage = new Set(lastDeals.map((deal) => deal && deal.slug));
  for (const slug of [...selected]) if (!onPage.has(slug)) selected.delete(slug);
  paintSelectBar();
  const pill = filtersEl && filtersEl.querySelector("[data-hidden]");
  if (pill) setText(pill, hiddenPillLabel(hiddenCount));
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
