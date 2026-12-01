// URL query state for the dashboard. The same object builds shareable links
// and the /api/* query strings. Invalid values are dropped so the page does
// not request a 400 from the read API.

export const VERDICTS = ["Buy", "Watch", "Skip"];
export const SORTS = ["v8", "score", "score_asc", "deadline", "name", "rank"];
// v8.1 shadow scorer filters. Runtime is a label; filtering by it is the user's choice, never automatic.
export const V8_VERDICTS = ["Buy", "Test", "Verify", "Watch", "Owned", "Skip"];
export const RUNTIMES = ["cloud", "hybrid", "local_only", "browser_extension"];
export const STREAMS = [
  "marketplace",
  "rtm_ops",
  "faceless_social",
  "apps_courses_sites",
  "smb_outreach",
  "micro_saas_ai",
  "smb_whitelabel",
  "watch_widget_data",
];
export const YES_NO = ["yes", "no"];
const V8_KEYS = ["v8Verdict", "runtime", "stream", "resale", "unlock"];
export const STATUSES = ["current", "gone"];
export const RUN_TRIGGERS = ["schedule", "dispatch", "investigate", "backfill"];
export const EVENT_KINDS = [
  "new_deal",
  "price_change",
  "verdict_change",
  "score_change",
  "ended",
  "reappeared",
  "deadline_set",
  "investigate_requested",
  "investigate_done",
  "investigate_failed",
];
export const VIEWS = ["deals", "watch", "owned", "runs"];

export const PAGE_LIMIT = 50;
export const OWNED_LIMIT = 100;
export const EVENTS_LIMIT = 50;

const SLUG_RE = /^[a-z0-9-]{1,80}$/;
const SCORE_RE = /^(?:0|[1-9]\d?)(?:\.\d{1,2})?$|^100(?:\.0{1,2})?$/;

export function blankState() {
  return {
    view: "deals",
    verdict: "",
    minScore: "",
    status: "",
    search: "",
    sort: "",
    page: 1,
    epage: 1,
    deal: "",
    runTrigger: "",
    kind: "",
    v8Verdict: "",
    runtime: "",
    stream: "",
    resale: "",
    unlock: "",
  };
}

function yesNo(raw) {
  if (raw === "1" || raw === "true") return "yes";
  if (raw === "0" || raw === "false") return "no";
  return "";
}

function one(params, name) {
  const all = params.getAll(name);
  if (all.length !== 1) return "";
  return all[0].trim();
}

function pageOf(raw) {
  if (!/^[1-9]\d*$/.test(raw)) return 1;
  const page = Number(raw);
  if (!Number.isSafeInteger(page) || page > 10000) return 1;
  return page;
}

export function parseState(search) {
  const text = typeof search === "string" ? search : "";
  const params = new URLSearchParams(text.startsWith("?") ? text.slice(1) : text);
  const state = blankState();
  const view = one(params, "view");
  const watch = one(params, "watch60");
  const watchOn = watch === "1" || watch === "true";
  if (view === "owned" || view === "runs") state.view = view;
  else if (watchOn) state.view = "watch";

  if (state.view === "deals") {
    const verdict = one(params, "verdict");
    if (VERDICTS.includes(verdict)) state.verdict = verdict;
  }

  const v8Verdict = one(params, "v8_verdict");
  if (V8_VERDICTS.includes(v8Verdict)) state.v8Verdict = v8Verdict;
  const runtime = one(params, "runtime");
  if (RUNTIMES.includes(runtime)) state.runtime = runtime;
  const stream = one(params, "stream");
  if (STREAMS.includes(stream)) state.stream = stream;
  state.resale = yesNo(one(params, "resale"));
  state.unlock = yesNo(one(params, "delayed_unlock"));

  const minScore = one(params, "min_score");
  if (SCORE_RE.test(minScore)) state.minScore = minScore;

  const statusRaw = one(params, "status");
  const goneRaw = one(params, "gone");
  const goneOn = goneRaw === "1" || goneRaw === "true";
  const goneOff = goneRaw === "0" || goneRaw === "false";
  let status = "";
  if (STATUSES.includes(statusRaw)) {
    if ((goneOn && statusRaw !== "gone") || (goneOff && statusRaw !== "current")) status = "";
    else status = statusRaw;
  } else if (goneOn) status = "gone";
  else if (goneOff) status = "current";

  const searchText = one(params, "search");
  if (searchText !== "" && searchText.length <= 80 && !/[\u0000-\u001f\u007f]/.test(searchText)) {
    state.search = searchText;
  }
  const sort = one(params, "sort");
  if (SORTS.includes(sort)) state.sort = sort;
  state.page = pageOf(one(params, "page"));
  state.epage = pageOf(one(params, "epage"));
  const deal = one(params, "deal");
  if (SLUG_RE.test(deal)) state.deal = deal;
  const trigger = one(params, "run_trigger");
  if (RUN_TRIGGERS.includes(trigger)) state.runTrigger = trigger;
  const kind = one(params, "kind");
  if (EVENT_KINDS.includes(kind)) state.kind = kind;

  if (state.view !== "deals" && state.view !== "watch") {
    state.verdict = "";
    state.minScore = "";
    state.status = "";
    state.search = "";
    state.sort = "";
    state.deal = "";
    for (const key of V8_KEYS) state[key] = "";
  } else {
    state.status = status;
  }
  if (state.view !== "runs") {
    state.runTrigger = "";
    state.kind = "";
    state.epage = 1;
  }
  return state;
}

export function serializeState(state) {
  const params = new URLSearchParams();
  if (state.view === "owned") params.set("view", "owned");
  else if (state.view === "runs") params.set("view", "runs");
  else if (state.view === "watch") params.set("watch60", "1");
  if (state.view === "deals" && state.verdict) params.set("verdict", state.verdict);
  if (state.view === "deals" || state.view === "watch") {
    if (state.minScore) params.set("min_score", state.minScore);
    if (state.status) params.set("status", state.status);
    if (state.search) params.set("search", state.search);
    if (state.sort) params.set("sort", state.sort);
    v8Params(params, state);
    if (state.deal) params.set("deal", state.deal);
  }
  if (state.view === "runs") {
    if (state.runTrigger) params.set("run_trigger", state.runTrigger);
    if (state.kind) params.set("kind", state.kind);
    if (state.epage > 1) params.set("epage", String(state.epage));
  }
  if (state.page > 1) params.set("page", String(state.page));
  const text = params.toString();
  return text ? "?" + text : "";
}

function v8Params(params, state) {
  if (state.v8Verdict) params.set("v8_verdict", state.v8Verdict);
  if (state.runtime) params.set("runtime", state.runtime);
  if (state.stream) params.set("stream", state.stream);
  if (state.resale) params.set("resale", state.resale === "yes" ? "1" : "0");
  if (state.unlock) params.set("delayed_unlock", state.unlock === "yes" ? "1" : "0");
}

export function filtersKey(state) {
  return [
    state.view,
    state.verdict,
    state.minScore,
    state.status,
    state.search,
    state.sort,
    state.runTrigger,
    state.kind,
    ...V8_KEYS.map((key) => state[key] || ""),
  ].join("\n");
}

function assignChoice(next, patch, key, allowed) {
  if (!(key in patch)) return null;
  const value = patch[key] == null ? "" : String(patch[key]);
  if (value === "" || allowed.includes(value)) {
    next[key] = value;
    return null;
  }
  return "That filter is not available.";
}

export function applyPatch(state, patch) {
  const next = { ...state };
  const incoming = patch && typeof patch === "object" ? patch : {};
  const verdictError = assignChoice(next, incoming, "verdict", VERDICTS);
  if (verdictError && incoming.verdict !== "") return { error: verdictError, state };
  if ("minScore" in incoming) {
    const raw = String(incoming.minScore == null ? "" : incoming.minScore).trim();
    if (raw === "") next.minScore = "";
    else if (!SCORE_RE.test(raw)) {
      return { error: "Min score must be a number from 0 to 100, with at most 2 decimals.", state };
    } else next.minScore = raw;
  }
  const statusError = assignChoice(next, incoming, "status", STATUSES);
  if (statusError) return { error: statusError, state };
  if ("search" in incoming) {
    const raw = String(incoming.search == null ? "" : incoming.search).trim();
    if (/[\u0000-\u001f\u007f]/.test(raw)) return { error: "Search contains a character that is not allowed.", state };
    if (raw.length > 80) return { error: "Search must be 80 characters or fewer.", state };
    next.search = raw;
  }
  const sortError = assignChoice(next, incoming, "sort", SORTS);
  if (sortError) return { error: sortError, state };
  const triggerError = assignChoice(next, incoming, "runTrigger", RUN_TRIGGERS);
  if (triggerError) return { error: triggerError, state };
  const kindError = assignChoice(next, incoming, "kind", EVENT_KINDS);
  if (kindError) return { error: kindError, state };
  for (const [key, allowed] of [["v8Verdict", V8_VERDICTS], ["runtime", RUNTIMES], ["stream", STREAMS], ["resale", YES_NO], ["unlock", YES_NO]]) {
    const choiceError = assignChoice(next, incoming, key, allowed);
    if (choiceError) return { error: choiceError, state };
  }
  if ("deal" in incoming) {
    const slug = incoming.deal == null ? "" : String(incoming.deal);
    next.deal = SLUG_RE.test(slug) ? slug : "";
  }
  let resetPage = false;
  if ("view" in incoming && VIEWS.includes(incoming.view) && incoming.view !== state.view) {
    next.view = incoming.view;
    next.epage = 1;
    if (incoming.view !== "deals" && incoming.view !== "watch") next.deal = "";
    resetPage = true;
  }
  for (const key of ["verdict", "minScore", "status", "search", "sort", "runTrigger", "kind", ...V8_KEYS]) {
    if (key in incoming) resetPage = true;
  }
  if ("page" in incoming) next.page = pageOf(String(incoming.page));
  else if (resetPage) next.page = 1;
  if ("epage" in incoming) next.epage = pageOf(String(incoming.epage));
  return { error: null, state: parseState(serializeState(next)) };
}

export function dealsPath(state) {
  const params = new URLSearchParams();
  params.set("page", String(state.page || 1));
  params.set("limit", String(PAGE_LIMIT));
  if (state.view === "watch") params.set("watch60", "1");
  if (state.view === "deals" && state.verdict) params.set("verdict", state.verdict);
  if (state.minScore) params.set("min_score", state.minScore);
  if (state.status) params.set("status", state.status);
  if (state.search) params.set("search", state.search);
  if (state.sort) params.set("sort", state.sort);
  v8Params(params, state);
  return "/api/deals?" + params.toString();
}

export function dealPath(slug) {
  if (typeof slug !== "string" || !SLUG_RE.test(slug)) return null;
  return "/api/deal/" + slug;
}

export function ownedPath(state) {
  const params = new URLSearchParams();
  params.set("page", String(state.page || 1));
  params.set("limit", String(OWNED_LIMIT));
  return "/api/owned?" + params.toString();
}

export function runsPath(state) {
  const params = new URLSearchParams();
  params.set("page", String(state.page || 1));
  params.set("limit", String(PAGE_LIMIT));
  if (state.runTrigger) params.set("run_trigger", state.runTrigger);
  return "/api/runs?" + params.toString();
}

export function eventsPath(state) {
  const params = new URLSearchParams();
  params.set("page", String(state.epage || 1));
  params.set("limit", String(EVENTS_LIMIT));
  if (state.kind) params.set("kind", state.kind);
  return "/api/events?" + params.toString();
}

export function requestsFor(state) {
  if (state.view === "owned") return [{ key: "owned", path: ownedPath(state) }];
  if (state.view === "runs") {
    return [
      { key: "runs", path: runsPath(state) },
      { key: "events", path: eventsPath(state) },
    ];
  }
  const requests = [
    { key: "deals", path: dealsPath(state) },
    { key: "priceEvents", path: "/api/events?kind=price_change&limit=100&page=1" },
  ];
  const deal = dealPath(state.deal);
  if (deal) requests.push({ key: "deal", path: deal });
  return requests;
}
