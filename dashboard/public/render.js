// Builds the dashboard from API JSON. Every untrusted string uses textContent.

import { appendLink, button, clear, el, setText, svgEl } from "./dom.js";
import {
  LENSES,
  HORIZONS,
  barWidth,
  flagLines,
  formatMoney,
  formatScore,
  formatWhen,
  meterStep,
  presentDeal,
  presentOwned,
  priceChangeSlugs,
  reviewLines,
  runStatus,
  safeHttpUrl,
  splitList,
  textOr,
} from "./format.js";
import { investigateView } from "./investigate.js";
import {
  EVENT_KINDS,
  EVENTS_LIMIT,
  OWNED_LIMIT,
  PAGE_LIMIT,
  RUN_TRIGGERS,
  SORTS,
  STATUSES,
  VERDICTS,
  serializeState,
} from "./urlstate.js";

const OWNED_LABELS = [
  ["name", "Name"],
  ["tier_owned", "Tier"],
  ["plan_limits", "Plan limits"],
  ["key_features", "Key features"],
  ["api_available", "API available"],
  ["api_in_ltd", "API in the lifetime deal"],
  ["best_use", "Best use"],
  ["bots", "Bots"],
  ["capability_pool", "Capability pool"],
  ["usefulness_rerated", "Usefulness"],
  ["appsumo_url", "AppSumo"],
  ["vendor_url", "Vendor"],
  ["verified_date", "Verified"],
  ["slug", "Slug"],
  ["codes_count", "Code count"],
  ["purchase_date", "Purchase date"],
  ["refund_by", "Refund by"],
];

const DEAL_FIELDS = [
  ["verdict", "Verdict"],
  ["score", "v7 score"],
  ["grade", "Grade"],
  ["theme", "Theme"],
  ["listing", "Listing"],
  ["price", "Price"],
  ["plus", "Plus price"],
  ["ends", "Ends"],
  ["refundDays", "Refund days"],
  ["rating", "Rating"],
  ["budget", "Budget fit"],
  ["status", "Status"],
];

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

function option(doc, value, label, current) {
  const node = el(doc, "option");
  node.setAttribute("value", value);
  node.value = value;
  if (value === current) node.setAttribute("selected", "selected");
  setText(node, label);
  return node;
}

function selectBox(doc, name, options, current) {
  const node = el(doc, "select", "touch");
  node.setAttribute("name", name);
  node.name = name;
  for (const item of options) node.appendChild(option(doc, item[0], item[1], current));
  node.value = current;
  return node;
}

function labeled(doc, label, control) {
  const wrap = el(doc, "label", "field");
  wrap.appendChild(paragraph(doc, "field-label", label));
  wrap.appendChild(control);
  return wrap;
}

function stackRow(doc, parent, label, value) {
  const row = el(doc, "div", "stack-row");
  row.appendChild(paragraph(doc, "stack-label", label));
  row.appendChild(paragraph(doc, "stack-value", value == null || value === "" ? "\u2014" : String(value)));
  parent.appendChild(row);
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

function pager(doc, label, page, total, limit, onPage) {
  const nav = el(doc, "nav", "pager");
  nav.setAttribute("aria-label", label);
  const count = Number(total);
  const pages = Math.max(1, Math.ceil((Number.isFinite(count) && count > 0 ? count : 0) / limit));
  const safePage = Math.min(Math.max(1, page), pages);
  const prev = button(doc, "touch", "Previous");
  prev.disabled = safePage <= 1;
  prev.addEventListener("click", () => onPage(safePage - 1));
  const next = button(doc, "touch", "Next");
  next.disabled = safePage >= pages;
  next.addEventListener("click", () => onPage(safePage + 1));
  const text = paragraph(doc, "pager-label", "Page " + safePage + " of " + pages + " (" + (Number.isFinite(count) ? count : 0) + ")");
  nav.appendChild(prev);
  nav.appendChild(text);
  nav.appendChild(next);
  return nav;
}

function verdictPill(doc, verdict) {
  const known = verdict === "Buy" || verdict === "Watch" || verdict === "Skip";
  const pill = el(doc, "span", known ? "pill pill-" + verdict.toLowerCase() : "pill");
  setText(pill, verdict);
  return pill;
}

function badges(doc, presented) {
  const wrap = el(doc, "span", "badges");
  if (presented.isNew) {
    const badge = el(doc, "span", "badge badge-new");
    setText(badge, "New");
    wrap.appendChild(badge);
  }
  if (presented.priceChanged) {
    const badge = el(doc, "span", "badge badge-price");
    setText(badge, "Price changed");
    wrap.appendChild(badge);
  }
  if (presented.runtime) {
    const badge = el(doc, "span", "badge badge-runtime");
    setText(badge, presented.runtime);
    wrap.appendChild(badge);
  }
  return wrap;
}

function nameCell(doc, presented) {
  const wrap = el(doc, "span", "name-cell");
  appendLink(wrap, doc, "deal-link touch", presented.name, presented.url);
  wrap.appendChild(badges(doc, presented));
  return wrap;
}

function detailsButton(doc, slug, actions) {
  const control = button(doc, "touch", "Details");
  control.addEventListener("click", () => actions.openDeal(slug));
  return control;
}

function meter(doc, value, max) {
  const step = meterStep(typeof value === "number" ? value : null, max);
  const wrap = el(doc, "div", "meter meter-p-" + step);
  wrap.appendChild(el(doc, "span", "meter-bar"));
  return wrap;
}

function readControl(form, name) {
  const fields = form.elements ? form.elements : null;
  const named = fields && typeof fields.namedItem === "function" ? fields.namedItem(name) : null;
  const field = named || (typeof form.querySelector === "function" ? form.querySelector("[name='" + name + "']") : null);
  if (!field) return "";
  return field.value == null ? "" : String(field.value);
}

export function renderFilters(doc, root, state, actions) {
  clear(root);
  if (state.view === "owned") {
    root.appendChild(paragraph(doc, "hint", "Owned tools show public fields and a code count. Purchase date and refund-by stay unknown until someone fills them in."));
    return;
  }
  const form = el(doc, "form", "filters");
  form.setAttribute("method", "get");
  form.setAttribute("action", "/");
  if (state.view === "watch") {
    const hidden = el(doc, "input");
    hidden.setAttribute("type", "hidden");
    hidden.setAttribute("name", "watch60");
    hidden.setAttribute("value", "1");
    form.appendChild(hidden);
    form.appendChild(paragraph(doc, "watch-note", "Watch deals with a v7 score of 60 or higher, sorted by score (high to low) and then the soonest deadline."));
  } else if (state.view === "runs") {
    const hidden = el(doc, "input");
    hidden.setAttribute("type", "hidden");
    hidden.setAttribute("name", "view");
    hidden.setAttribute("value", "runs");
    form.appendChild(hidden);
  }

  if (state.view === "deals" || state.view === "watch") {
    if (state.view === "deals") {
      form.appendChild(labeled(doc, "Verdict", selectBox(doc, "verdict", [["", "All"], ...VERDICTS.map((item) => [item, item])], state.verdict)));
    }
    const minScore = el(doc, "input", "touch");
    minScore.setAttribute("name", "min_score");
    minScore.name = "min_score";
    minScore.setAttribute("type", "text");
    minScore.setAttribute("inputmode", "decimal");
    minScore.setAttribute("maxlength", "8");
    minScore.setAttribute("value", state.minScore);
    minScore.value = state.minScore;
    minScore.setAttribute("placeholder", "0-100");
    form.appendChild(labeled(doc, "Min score", minScore));
    form.appendChild(labeled(doc, "Active or gone", selectBox(doc, "status", [["", "All"], ...STATUSES.map((item) => [item, item === "current" ? "Active" : "Gone"])], state.status)));
    const search = el(doc, "input", "touch");
    search.setAttribute("type", "search");
    search.setAttribute("name", "search");
    search.name = "search";
    search.setAttribute("maxlength", "80");
    search.setAttribute("value", state.search);
    search.value = state.search;
    search.setAttribute("placeholder", "Name or slug");
    form.appendChild(labeled(doc, "Search", search));
    const sortOptions = [["", state.view === "watch" ? "Score, then deadline" : "Default"]];
    const labels = {
      score: state.view === "watch" ? "Score only" : "Score, high to low",
      score_asc: "Score, low to high",
      deadline: "Soonest deadline",
      name: "Name",
      rank: "Rank",
    };
    for (const sort of SORTS) sortOptions.push([sort, labels[sort]]);
    form.appendChild(labeled(doc, "Sort", selectBox(doc, "sort", sortOptions, state.sort)));
  } else {
    form.appendChild(labeled(doc, "Run trigger", selectBox(doc, "run_trigger", [["", "All"], ...RUN_TRIGGERS.map((item) => [item, item])], state.runTrigger)));
    form.appendChild(labeled(doc, "Event kind", selectBox(doc, "kind", [["", "All"], ...EVENT_KINDS.map((item) => [item, item])], state.kind)));
  }

  const apply = el(doc, "button", "touch");
  apply.setAttribute("type", "submit");
  setText(apply, "Apply");
  form.appendChild(apply);
  const cleared = {
    ...state,
    verdict: "",
    minScore: "",
    status: "",
    search: "",
    sort: "",
    runTrigger: "",
    kind: "",
    page: 1,
    epage: 1,
    deal: state.view === "deals" || state.view === "watch" ? state.deal : "",
  };
  const clearLink = el(doc, "a", "touch ghost");
  setText(clearLink, "Clear filters");
  const clearHref = serializeState(cleared);
  clearLink.setAttribute("href", clearHref || "/");
  clearLink.addEventListener("click", (event) => {
    event.preventDefault();
    actions.apply({
      verdict: "",
      minScore: "",
      status: "",
      search: "",
      sort: "",
      runTrigger: "",
      kind: "",
    });
  });
  form.appendChild(clearLink);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (state.view === "runs") {
      actions.apply({ runTrigger: readControl(form, "run_trigger"), kind: readControl(form, "kind") });
      return;
    }
    const patch = {
      minScore: readControl(form, "min_score"),
      status: readControl(form, "status"),
      search: readControl(form, "search"),
      sort: readControl(form, "sort"),
    };
    if (state.view === "deals") patch.verdict = readControl(form, "verdict");
    actions.apply(patch);
  });
  root.appendChild(form);
}

function dealTable(doc, rows, actions) {
  const wrap = el(doc, "div", "table-wrap");
  const table = el(doc, "table", "data-table");
  const head = el(doc, "thead");
  const headRow = el(doc, "tr");
  for (const label of ["Verdict", "Score", "Grade", "Name", "Theme", "Listing", "Price", "Plus", "Ends", "Refund", "Rating", "Budget fit", "Status", ""]) {
    const cell = el(doc, "th");
    setText(cell, label);
    headRow.appendChild(cell);
  }
  head.appendChild(headRow);
  table.appendChild(head);
  const body = el(doc, "tbody");
  for (const presented of rows) {
    const row = el(doc, "tr");
    const verdictCell = el(doc, "td");
    verdictCell.appendChild(verdictPill(doc, presented.verdict));
    row.appendChild(verdictCell);
    for (const key of ["score", "grade"]) {
      const cell = el(doc, "td");
      setText(cell, presented[key]);
      row.appendChild(cell);
    }
    const name = el(doc, "td");
    name.appendChild(nameCell(doc, presented));
    row.appendChild(name);
    for (const key of ["theme", "listing", "price", "plus", "ends", "refundDays", "rating", "budget", "status"]) {
      const cell = el(doc, "td");
      setText(cell, presented[key]);
      row.appendChild(cell);
    }
    const action = el(doc, "td");
    if (presented.slug) action.appendChild(detailsButton(doc, presented.slug, actions));
    row.appendChild(action);
    body.appendChild(row);
  }
  table.appendChild(body);
  wrap.appendChild(table);
  return wrap;
}

function dealCards(doc, rows, actions) {
  const list = el(doc, "div", "cards");
  for (const presented of rows) {
    const card = el(doc, "article", "card");
    if (presented.slug) card.setAttribute("data-slug", presented.slug);
    const top = el(doc, "div", "card-top");
    top.appendChild(verdictPill(doc, presented.verdict));
    const score = el(doc, "strong", "card-score");
    setText(score, presented.score);
    top.appendChild(score);
    card.appendChild(top);
    const title = heading(doc, "h3", "card-title", "");
    title.appendChild(nameCell(doc, presented));
    card.appendChild(title);
    for (const [key, label] of DEAL_FIELDS) {
      if (key === "verdict" || key === "score") continue;
      stackRow(doc, card, label, presented[key]);
    }
    if (presented.slug) card.appendChild(detailsButton(doc, presented.slug, actions));
    list.appendChild(card);
  }
  return list;
}

function investigateSlot(doc, slug, view, actions, baseline) {
  const slot = el(doc, "div", "investigate-slot");
  // The live dashboard does not pass actions.investigate, so the button stays off.
  if (!actions || typeof actions.investigate !== "function") {
    return slot;
  }
  const control = button(doc, "touch", view.label);
  control.disabled = view.disabled;
  if (view.disabled) control.setAttribute("aria-disabled", "true");
  if (view.phase === "pending") control.setAttribute("aria-busy", "true");
  if (!view.disabled && slug) {
    control.addEventListener("click", () => actions.investigate(slug, baseline));
  }
  slot.appendChild(control);
  const tone = view.phase === "error" || view.phase === "timeout" || view.phase === "cooldown" ? "banner" : "hint";
  slot.appendChild(paragraph(doc, tone, view.message));
  return slot;
}

function breakdown(doc, score) {
  const section = el(doc, "section");
  section.appendChild(heading(doc, "h3", "", "v7 breakdown"));
  if (!score) {
    section.appendChild(paragraph(doc, "muted", "No score yet."));
    return section;
  }
  for (const [key, label] of LENSES) {
    const row = el(doc, "div", "meter-row");
    row.appendChild(paragraph(doc, "meter-label", label));
    row.appendChild(meter(doc, score[key], 5));
    row.appendChild(paragraph(doc, "meter-value", formatScore(score[key])));
    section.appendChild(row);
  }
  for (const [key, label] of HORIZONS) {
    const row = el(doc, "div", "meter-row");
    row.appendChild(paragraph(doc, "meter-label", label));
    row.appendChild(meter(doc, score[key], 100));
    row.appendChild(paragraph(doc, "meter-value", formatScore(score[key])));
    section.appendChild(row);
  }
  stackRow(doc, section, "v7 score", formatScore(score.v7_score));
  stackRow(doc, section, "Grade", textOr(score.v7_grade, "\u2014"));
  stackRow(doc, section, "v6 verdict", textOr(score.v6_verdict, "\u2014"));
  stackRow(doc, section, "v6 score", formatScore(score.v6_score));
  stackRow(doc, section, "Rank v7", score.rank_v7 == null ? "\u2014" : String(score.rank_v7));
  stackRow(doc, section, "Rank v6", score.rank_v6 == null ? "\u2014" : String(score.rank_v6));
  stackRow(doc, section, "Rank move", score.rank_move == null ? "\u2014" : String(score.rank_move));
  stackRow(doc, section, "Verdict basis", textOr(score.verdict_basis, "\u2014"));
  stackRow(doc, section, "Budget fit", textOr(score.budget_fit, "\u2014"));
  stackRow(doc, section, "Runtime note", textOr(score.runtime_note, "\u2014"));
  stackRow(doc, section, "Route", textOr(score.route, "\u2014"));
  stackRow(doc, section, "Theme", textOr(score.theme, "\u2014"));
  stackRow(doc, section, "Theme confidence", textOr(score.theme_confidence, "\u2014"));
  stackRow(doc, section, "Side hustle angle", textOr(score.side_hustle_angle, "\u2014"));
  stackRow(doc, section, "CBDO potential", formatScore(score.cbdo_potential));
  const assets = splitList(score.asset_classes, "|");
  const bots = splitList(score.bots_that_gain, ";");
  const owned = splitList(score.owned_in_theme, ";");
  section.appendChild(paragraph(doc, "stack-label", "Asset classes"));
  bulletList(doc, section, assets, "None");
  section.appendChild(paragraph(doc, "stack-label", "Bots that gain"));
  bulletList(doc, section, bots, "None");
  section.appendChild(paragraph(doc, "stack-label", "Owned in theme"));
  bulletList(doc, section, owned, "None");
  return section;
}

function scoreHistory(doc, scores) {
  const section = el(doc, "section");
  section.appendChild(heading(doc, "h3", "", "Score history"));
  const rows = Array.isArray(scores) ? scores : [];
  if (rows.length === 0) {
    section.appendChild(paragraph(doc, "muted", "No score history."));
    return section;
  }
  for (const score of rows) {
    const card = el(doc, "article", "subcard");
    stackRow(doc, card, "Scored", formatWhen(score.scored_at));
    stackRow(doc, card, "Run", textOr(score.run_id, "\u2014"));
    stackRow(doc, card, "Verdict", textOr(score.v7_verdict, "\u2014"));
    stackRow(doc, card, "Score", formatScore(score.v7_score));
    stackRow(doc, card, "Latest", score.is_latest === true ? "yes" : "no");
    section.appendChild(card);
  }
  return section;
}

function detailSection(doc, details) {
  const section = el(doc, "section");
  section.appendChild(heading(doc, "h3", "", "Deal details"));
  if (!details) {
    section.appendChild(paragraph(doc, "muted", "No deal details."));
    return section;
  }
  section.appendChild(paragraph(doc, "stack-label", "Reviews summary"));
  section.appendChild(paragraph(doc, "stack-value", textOr(details.reviews_summary, "None")));
  stackRow(doc, section, "FAQ count", details.faq_count == null ? "\u2014" : String(details.faq_count));
  section.appendChild(paragraph(doc, "stack-label", "Top reviews"));
  bulletList(doc, section, reviewLines(details.top_reviews_json), "None");
  section.appendChild(paragraph(doc, "stack-label", "Q&A red flags"));
  bulletList(doc, section, flagLines(details.qa_red_flags_json), "None");
  section.appendChild(heading(doc, "h3", "", "v6 notes"));
  stackRow(doc, section, "Why", textOr(details.v6_why, "\u2014"));
  stackRow(doc, section, "Missing piece", textOr(details.v6_missing_piece, "\u2014"));
  stackRow(doc, section, "Argue against", textOr(details.v6_argue_against, "\u2014"));
  stackRow(doc, section, "Refund or cancel", textOr(details.v6_refund_or_cancel, "\u2014"));
  stackRow(doc, section, "First scored", textOr(details.v6_first_scored, "\u2014"));
  stackRow(doc, section, "Last scored", textOr(details.v6_last_scored, "\u2014"));
  return section;
}

function priceSection(doc, rows) {
  const section = el(doc, "section");
  section.appendChild(heading(doc, "h3", "", "Price history"));
  const history = Array.isArray(rows) ? rows : [];
  if (history.length === 0) {
    section.appendChild(paragraph(doc, "muted", "No price history."));
    return section;
  }
  const numbers = history.map((row) => row.price).filter((price) => typeof price === "number" && Number.isFinite(price));
  const max = numbers.length === 0 ? 0 : Math.max(...numbers);
  if (max > 0) {
    const svg = svgEl(doc, "svg", "price-chart");
    svg.setAttribute("viewBox", "0 0 240 80");
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", "Price history");
    const slot = 240 / history.length;
    history.forEach((row, index) => {
      const height = typeof row.price === "number" ? Math.max(2, Math.round(barWidth(row.price, max) * 0.7)) : 2;
      const rect = svgEl(doc, "rect", "bar");
      rect.setAttribute("x", String(Math.round(index * slot) + 1));
      rect.setAttribute("y", String(75 - height));
      rect.setAttribute("width", String(Math.max(1, Math.round(slot) - 3)));
      rect.setAttribute("height", String(height));
      svg.appendChild(rect);
    });
    section.appendChild(svg);
  }
  for (const row of history) {
    const card = el(doc, "article", "subcard");
    stackRow(doc, card, "Observed", formatWhen(row.observed_at));
    stackRow(doc, card, "Price", formatMoney(row.price));
    stackRow(doc, card, "Plus price", formatMoney(row.plus_price));
    stackRow(doc, card, "Original price", formatMoney(row.original_price));
    stackRow(doc, card, "Run", textOr(row.run_id, "\u2014"));
    section.appendChild(card);
  }
  return section;
}

function eventSection(doc, rows, title) {
  const section = el(doc, "section");
  section.appendChild(heading(doc, "h3", "", title));
  const events = Array.isArray(rows) ? rows : [];
  if (events.length === 0) {
    section.appendChild(paragraph(doc, "muted", "No events."));
    return section;
  }
  for (const event of events) {
    const card = el(doc, "article", "subcard");
    stackRow(doc, card, "When", formatWhen(event.at));
    stackRow(doc, card, "Kind", textOr(event.kind, "\u2014"));
    stackRow(doc, card, "Slug", textOr(event.slug, "\u2014"));
    stackRow(doc, card, "Field", textOr(event.field, "\u2014"));
    stackRow(doc, card, "Old", textOr(event.old_value, "\u2014"));
    stackRow(doc, card, "New", textOr(event.new_value, "\u2014"));
    stackRow(doc, card, "Run", textOr(event.run_id, "\u2014"));
    stackRow(doc, card, "Note", textOr(event.note, "\u2014"));
    section.appendChild(card);
  }
  return section;
}

function renderDrawer(doc, parent, state, data, actions) {
  if (!state.deal) return;
  const drawer = el(doc, "aside", "drawer");
  drawer.setAttribute("id", "deal-drawer");
  const top = el(doc, "div", "drawer-top");
  top.appendChild(heading(doc, "h2", "", "Deal details"));
  const close = button(doc, "touch", "Close details");
  close.addEventListener("click", () => actions.closeDeal());
  top.appendChild(close);
  drawer.appendChild(top);
  const fetched = data && data.deal && data.deal.deal && typeof data.deal.deal.last_fetched_at === "string"
    ? data.deal.deal.last_fetched_at
    : "";
  drawer.appendChild(investigateSlot(doc, state.deal, investigateView(data && data.investigate), actions, fetched));
  if (data.dealError) {
    drawer.appendChild(paragraph(doc, "banner", data.dealError));
    parent.appendChild(drawer);
    return;
  }
  const payload = data.deal;
  if (!payload || !payload.deal) {
    drawer.appendChild(paragraph(doc, "muted", "No deal details."));
    parent.appendChild(drawer);
    return;
  }
  const deal = payload.deal;
  const score = payload.latest_score && typeof payload.latest_score === "object" ? payload.latest_score : null;
  drawer.appendChild(heading(doc, "h3", "drawer-name", textOr(deal.name, deal.slug)));
  const links = el(doc, "p", "link-row");
  appendLink(links, doc, "touch", "AppSumo page", deal.url);
  appendLink(links, doc, "touch", "Vendor", deal.vendor_url);
  drawer.appendChild(links);
  if (score) drawer.appendChild(verdictPill(doc, textOr(score.v7_verdict, "\u2014")));
  stackRow(doc, drawer, "Slug", textOr(deal.slug, "\u2014"));
  stackRow(doc, drawer, "Status", deal.browse_status === "gone" ? "Gone" : deal.browse_status === "current" ? "Active" : textOr(deal.browse_status, "\u2014"));
  stackRow(doc, drawer, "Listing", textOr(deal.listing_type, "\u2014"));
  stackRow(doc, drawer, "Price", formatMoney(deal.price));
  stackRow(doc, drawer, "Ends", textOr(deal.deadline_et, formatWhen(deal.deadline_iso)));
  drawer.appendChild(breakdown(doc, score));
  drawer.appendChild(scoreHistory(doc, payload.scores));
  drawer.appendChild(detailSection(doc, payload.deal_details));
  drawer.appendChild(priceSection(doc, payload.price_history));
  drawer.appendChild(eventSection(doc, payload.events, "Events"));
  parent.appendChild(drawer);
}

function renderDeals(doc, root, state, data, actions) {
  const body = data.deals;
  const rows = body && Array.isArray(body.deals) ? body.deals : [];
  const presented = rows.map((row) => presentDeal(row, priceChangeSlugs(data.priceEvents), Date.now()));
  const title = state.view === "watch" ? "Watch 60+" : "Deals";
  root.appendChild(heading(doc, "h2", "", title));
  const page = body && typeof body.page === "number" ? body.page : state.page;
  const limit = body && typeof body.limit === "number" ? body.limit : PAGE_LIMIT;
  const total = body && typeof body.total === "number" ? body.total : presented.length;
  root.appendChild(pager(doc, "Deal pages", page, total, limit, (next) => actions.setPage(next)));
  if (presented.length === 0) {
    root.appendChild(paragraph(doc, "muted", "No deals match these filters."));
  } else {
    root.appendChild(dealTable(doc, presented, actions));
    root.appendChild(dealCards(doc, presented, actions));
  }
  renderDrawer(doc, root, state, data, actions);
}

function ownedCards(doc, tools) {
  const list = el(doc, "div", "cards");
  for (const tool of tools) {
    const presented = presentOwned(tool);
    const card = el(doc, "article", "card");
    card.appendChild(heading(doc, "h3", "", presented.name));
    for (const [key, label] of OWNED_LABELS) {
      if (key === "name") continue;
      if (key === "appsumo_url" || key === "vendor_url") {
        const row = el(doc, "div", "stack-row");
        row.appendChild(paragraph(doc, "stack-label", label));
        const value = el(doc, "div", "stack-value");
        if (safeHttpUrl(tool[key])) appendLink(value, doc, "", "Open", tool[key]);
        else setText(value, tool[key] == null || tool[key] === "" ? "\u2014" : "unavailable link");
        row.appendChild(value);
        card.appendChild(row);
        continue;
      }
      stackRow(doc, card, label, presented[key]);
    }
    stackRow(doc, card, "Refund countdown", presented.refund_countdown);
    list.appendChild(card);
  }
  return list;
}

function renderOwned(doc, root, state, data, actions) {
  root.appendChild(heading(doc, "h2", "", "Owned tools"));
  const body = data.owned;
  const tools = body && Array.isArray(body.owned_tools) ? body.owned_tools : [];
  const page = body && typeof body.page === "number" ? body.page : state.page;
  const limit = body && typeof body.limit === "number" ? body.limit : OWNED_LIMIT;
  const total = body && typeof body.total === "number" ? body.total : tools.length;
  root.appendChild(pager(doc, "Owned pages", page, total, limit, (next) => actions.setPage(next)));
  if (tools.length === 0) {
    root.appendChild(paragraph(doc, "muted", "No owned tools are stored yet."));
    return;
  }
  const wrap = el(doc, "div", "table-wrap");
  const table = el(doc, "table", "data-table");
  const head = el(doc, "tr");
  for (const [, label] of OWNED_LABELS) {
    const cell = el(doc, "th");
    setText(cell, label);
    head.appendChild(cell);
  }
  const refundHead = el(doc, "th");
  setText(refundHead, "Refund countdown");
  head.appendChild(refundHead);
  table.appendChild(head);
  for (const tool of tools) {
    const presented = presentOwned(tool);
    const row = el(doc, "tr");
    for (const [key] of OWNED_LABELS) {
      const cell = el(doc, "td");
      if (key === "appsumo_url" || key === "vendor_url") {
        if (safeHttpUrl(tool[key])) appendLink(cell, doc, "", "Open", tool[key]);
        else setText(cell, tool[key] == null || tool[key] === "" ? "\u2014" : "unavailable link");
      }
      else setText(cell, presented[key]);
      row.appendChild(cell);
    }
    const countdown = el(doc, "td");
    setText(countdown, presented.refund_countdown);
    row.appendChild(countdown);
    table.appendChild(row);
  }
  wrap.appendChild(table);
  root.appendChild(wrap);
  root.appendChild(ownedCards(doc, tools));
}

function renderRuns(doc, root, state, data, actions) {
  root.appendChild(heading(doc, "h2", "", "Runs and events"));
  const runsBody = data.runs;
  const runs = runsBody && Array.isArray(runsBody.runs) ? runsBody.runs : [];
  root.appendChild(heading(doc, "h3", "", "Runs"));
  const page = runsBody && typeof runsBody.page === "number" ? runsBody.page : state.page;
  const limit = runsBody && typeof runsBody.limit === "number" ? runsBody.limit : PAGE_LIMIT;
  const total = runsBody && typeof runsBody.total === "number" ? runsBody.total : runs.length;
  root.appendChild(pager(doc, "Run pages", page, total, limit, (next) => actions.setPage(next)));
  if (runs.length === 0) root.appendChild(paragraph(doc, "muted", "No runs are stored yet."));
  else {
    const wrap = el(doc, "div", "table-wrap");
    const table = el(doc, "table", "data-table");
    const head = el(doc, "tr");
    for (const label of ["Run", "Workflow", "Trigger", "Started", "Finished", "Status", "New", "Changed"]) {
      const cell = el(doc, "th");
      setText(cell, label);
      head.appendChild(cell);
    }
    table.appendChild(head);
    const cards = el(doc, "div", "cards");
    for (const run of runs) {
      const status = runStatus(run.ok);
      const cells = [
        textOr(run.run_id, "\u2014"),
        textOr(run.workflow, "\u2014"),
        textOr(run.run_trigger, "\u2014"),
        formatWhen(run.started_at),
        formatWhen(run.finished_at),
        status,
        run.new_count == null ? "\u2014" : String(run.new_count),
        run.changed_count == null ? "\u2014" : String(run.changed_count),
      ];
      const row = el(doc, "tr");
      for (const value of cells) {
        const cell = el(doc, "td");
        setText(cell, value);
        row.appendChild(cell);
      }
      table.appendChild(row);
      const card = el(doc, "article", "card");
      const labels = ["Run", "Workflow", "Trigger", "Started", "Finished", "Status", "New", "Changed"];
      for (let i = 0; i < labels.length; i += 1) stackRow(doc, card, labels[i], cells[i]);
      cards.appendChild(card);
    }
    wrap.appendChild(table);
    root.appendChild(wrap);
    root.appendChild(cards);
  }
  const eventsBody = data.events;
  const events = eventsBody && Array.isArray(eventsBody.events) ? eventsBody.events : [];
  const epage = eventsBody && typeof eventsBody.page === "number" ? eventsBody.page : state.epage;
  const elimit = eventsBody && typeof eventsBody.limit === "number" ? eventsBody.limit : EVENTS_LIMIT;
  const etotal = eventsBody && typeof eventsBody.total === "number" ? eventsBody.total : events.length;
  root.appendChild(pager(doc, "Event pages", epage, etotal, elimit, (next) => actions.setEpage(next)));
  root.appendChild(eventSection(doc, events, "Events"));
}

export function renderResults(doc, root, state, data, actions) {
  clear(root);
  root.setAttribute("data-view", state.view);
  if (data && data.error) {
    root.appendChild(paragraph(doc, "banner", data.error));
    return;
  }
  if (state.view === "owned") renderOwned(doc, root, state, data || {}, actions);
  else if (state.view === "runs") renderRuns(doc, root, state, data || {}, actions);
  else renderDeals(doc, root, state, data || {}, actions);
}
