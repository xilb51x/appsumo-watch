// Display helpers. Page text is untrusted, so this file only returns strings.
// Callers put those strings in text nodes. Links must pass safeHttpUrl first.

export const OWNED_FIELDS = [
  "name",
  "tier_owned",
  "plan_limits",
  "key_features",
  "api_available",
  "api_in_ltd",
  "best_use",
  "bots",
  "capability_pool",
  "usefulness_rerated",
  "appsumo_url",
  "vendor_url",
  "verified_date",
  "slug",
  "codes_count",
  "purchase_date",
  "refund_by",
];

export const RESTRICTED_OWNED = ["codes", "auth", "sign_in_methods", "access_notes"];

const DAY_MS = 24 * 60 * 60 * 1000;
const PRICE_WINDOW_MS = 7 * DAY_MS;

export function safeHttpUrl(value) {
  if (typeof value !== "string") return null;
  const trimmed = value.trim();
  if (!/^https?:\/\//i.test(trimmed)) return null;
  if (/[\u0000-\u001f\u007f\\]/.test(trimmed)) return null;
  let url;
  try {
    url = new URL(trimmed);
  } catch {
    return null;
  }
  if (url.protocol !== "http:" && url.protocol !== "https:") return null;
  if (url.username !== "" || url.password !== "") return null;
  if (url.hostname === "") return null;
  return url.href;
}

export function parseTime(value) {
  if (value == null || value === "") return null;
  const text = String(value).trim();
  if (text === "") return null;
  if (/^\d{4}-\d{2}-\d{2}$/.test(text)) {
    const noon = Date.parse(text + "T12:00:00Z");
    return Number.isNaN(noon) ? null : noon;
  }
  const parsed = Date.parse(text);
  return Number.isNaN(parsed) ? null : parsed;
}

export function formatWhen(value) {
  if (value == null || value === "") return "not recorded";
  const text = String(value).trim();
  if (text === "") return "not recorded";
  if (/^\d{4}-\d{2}-\d{2}$/.test(text)) return text;
  const parsed = Date.parse(text);
  if (Number.isNaN(parsed)) return text;
  const formatted = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    dateStyle: "medium",
    timeStyle: "short",
  }).format(parsed);
  return formatted + " ET";
}

export function countdownLabel(value, now = Date.now()) {
  const parsed = parseTime(value);
  if (parsed == null) return "No deadline";
  const diff = parsed - now;
  const abs = Math.abs(diff);
  const minute = 60 * 1000;
  const hour = 60 * minute;
  let count;
  let unit;
  if (abs < hour) {
    count = Math.max(0, Math.round(abs / minute));
    unit = "minute";
  } else if (abs < DAY_MS) {
    count = Math.max(0, Math.round(abs / hour));
    unit = "hour";
  } else {
    count = Math.max(0, Math.round(abs / DAY_MS));
    unit = "day";
  }
  const word = count === 1 ? unit : unit + "s";
  if (diff >= 0) return "in " + count + " " + word;
  return count + " " + word + " ago";
}

export function deadlineText(iso, deadlineEt, now = Date.now()) {
  const count = countdownLabel(iso, now);
  if (typeof deadlineEt === "string" && deadlineEt.trim() !== "") {
    return count + " (" + deadlineEt.trim() + ")";
  }
  return count;
}

function etYmd(ms) {
  const parts = new Intl.DateTimeFormat("en-US", {
    timeZone: "America/New_York",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).formatToParts(new Date(ms));
  const pick = (type) => parts.find((part) => part.type === type).value;
  return pick("year") + "-" + pick("month") + "-" + pick("day");
}

export function isNewSinceYesterday(value, now = Date.now()) {
  const parsed = parseTime(value);
  if (parsed == null) return false;
  const text = String(value).trim();
  if (/^\d{4}-\d{2}-\d{2}$/.test(text)) {
    return text === etYmd(now) || text === etYmd(now - DAY_MS);
  }
  const age = now - parsed;
  return age >= 0 && age <= DAY_MS;
}

export function formatScore(value) {
  if (typeof value !== "number" || !Number.isFinite(value)) return "n/a";
  return (Math.round(value * 10) / 10).toFixed(1);
}

export function formatMoney(value) {
  if (typeof value !== "number" || !Number.isFinite(value)) return "n/a";
  if (Number.isInteger(value)) return "$" + value;
  return "$" + value.toFixed(2);
}

export function formatRating(deal) {
  const rating = typeof deal.average_rating === "number" ? deal.average_rating : null;
  const reviews = typeof deal.review_count === "number" ? deal.review_count : null;
  if (rating == null && reviews == null) return "n/a";
  const ratingText = rating == null ? "No rating" : String(Math.round(rating * 100) / 100) + " of 5";
  const reviewText = reviews == null ? "" : ", " + reviews + (reviews === 1 ? " review" : " reviews");
  return ratingText + reviewText;
}

export function splitList(value, separator) {
  if (value == null || value === "") return [];
  return String(value).split(separator).map((part) => part.trim()).filter((part) => part !== "");
}

export function asList(value) {
  let data = value;
  if (typeof value === "string") {
    const trimmed = value.trim();
    if (trimmed === "") return [];
    try {
      data = JSON.parse(trimmed);
    } catch {
      return [trimmed];
    }
  }
  if (Array.isArray(data)) return data;
  if (data == null || data === "") return [];
  return [data];
}

export function reviewLines(value) {
  const lines = [];
  for (const item of asList(value)) {
    if (item == null) continue;
    if (typeof item === "string") {
      if (item.trim() !== "") lines.push(item.trim());
      continue;
    }
    if (typeof item !== "object") {
      lines.push(String(item));
      continue;
    }
    const bits = [];
    if (item.rating != null && item.rating !== "") bits.push(String(item.rating) + "/5");
    if (item.title) bits.push(String(item.title));
    if (item.text) bits.push(String(item.text));
    const line = bits.join(" \u2014 ").trim();
    if (line !== "") lines.push(line);
  }
  return lines;
}

export function flagLines(value) {
  const lines = [];
  for (const item of asList(value)) {
    if (item == null) continue;
    if (typeof item === "string") {
      if (item.trim() !== "") lines.push(item.trim());
      continue;
    }
    if (typeof item !== "object") {
      lines.push(String(item));
      continue;
    }
    const question = item.q || item.question || item.flag || item.text || "";
    const answer = item.a || item.answer || "";
    const line = [question, answer].filter((part) => part != null && String(part).trim() !== "").map(String).join(" \u2014 ").trim();
    if (line !== "") lines.push(line);
  }
  return lines;
}

export function textOr(value, fallback) {
  if (value == null) return fallback;
  const text = String(value).trim();
  return text === "" ? fallback : text;
}


/** Card summary: already-short API text, trimmed at a word boundary and capped for a 2-line clamp. */
export function clampCardSummary(text, max = 100) {
  if (typeof text !== "string") return "";
  let t = text.replace(/\s+/g, " ").trim().replace(/\s*\(?\be\.g\.[^)]*\)?\s*$/i, "").trim();
  const tidy = (x) => x.replace(/[\s:;,\/\-&+\u2013(]+$/, "").replace(/\s+(and|or|with|for|to|of|the|a|an)$/i, "").trim();
  t = tidy(t);
  if (t.length <= max) return t;
  const cut = t.slice(0, max + 1);
  const at = cut.lastIndexOf(" ");
  return tidy(at > max * 0.5 ? cut.slice(0, at) : t.slice(0, max));
}

export function presentDeal(row, priceSlugs, now = Date.now()) {
  const deal = row && typeof row === "object" ? row : {};
  const slug = typeof deal.slug === "string" ? deal.slug : "";
  let status = "Not listed";
  if (deal.browse_status === "current") status = "Active";
  else if (deal.browse_status === "gone") status = "Ended";
  return {
    slug,
    name: textOr(deal.name, slug || "Untitled"),
    listing: textOr(deal.listing_type, "n/a"),
    price: formatMoney(deal.price),
    plus: formatMoney(deal.plus_price),
    original: formatMoney(deal.original_price),
    ends: deadlineText(deal.deadline_iso, deal.deadline_et, now),
    endsSoon: endsWithin(deal.deadline_iso, 7 * DAY_MS, now),
    refundDays: typeof deal.refundable_days === "number" ? deal.refundable_days : null,
    rating: formatRating(deal),
    isNew: isNewSinceYesterday(deal.first_seen_at, now),
    priceChanged: Boolean(priceSlugs && priceSlugs.has && priceSlugs.has(slug)),
    url: safeHttpUrl(deal.url),
    vendorUrl: safeHttpUrl(deal.vendor_url),
    status,
    cardSummary: clampCardSummary(typeof deal.card_summary === "string" ? deal.card_summary : "", 160),
    cardDetail: clampCardSummary(typeof deal.card_detail === "string" ? deal.card_detail : "", 240),
    bestFor: Array.isArray(deal.best_for) ? deal.best_for.filter((x) => typeof x === "string" && x.trim()).slice(0, 2) : [],
    v8: presentV8(deal.latest_v8),
  };
}

export function endsWithin(iso, windowMs, now = Date.now()) {
  const at = parseTime(iso);
  if (at == null) return false;
  return at >= now && at - now <= windowMs;
}

export function priceChangeSlugs(payload, now = Date.now()) {
  const slugs = new Set();
  const events = payload && Array.isArray(payload.events) ? payload.events : [];
  for (const event of events) {
    if (!event || event.kind !== "price_change" || typeof event.slug !== "string") continue;
    const parsed = parseTime(event.at);
    if (parsed == null) continue;
    const age = now - parsed;
    if (age >= 0 && age <= PRICE_WINDOW_MS) slugs.add(event.slug);
  }
  return slugs;
}

export function presentOwned(tool, now = Date.now()) {
  const source = tool && typeof tool === "object" ? tool : {};
  const out = {};
  for (const key of OWNED_FIELDS) {
    const value = source[key];
    if (key === "purchase_date" || key === "refund_by") {
      out[key] = value == null || value === "" ? "not recorded" : formatWhen(value);
    } else if (value == null || value === "") {
      out[key] = "\u2014";
    } else {
      out[key] = String(value);
    }
  }
  for (const key of RESTRICTED_OWNED) {
    delete out[key];
  }
  const refundAt = parseTime(source.refund_by);
  out.refund_countdown = refundAt == null ? "not recorded" : countdownLabel(source.refund_by, now);
  return out;
}

export function runStatus(ok) {
  if (ok === true) return "ok";
  if (ok === false) return "failed";
  return "not reported";
}

// ---------- v8.2 (scores_v8, model "v8.2") ----------
// Only v8.2 rows with a verified API check are listed. api_status has exactly five values.

export const MODEL = "v8.2";
export const API_SCORE_MAX = 5;
export const API_STATUSES = ["api_and_mcp", "api", "mcp", "webhook_only", "no_api"];
const API_LABELS = {
  api_and_mcp: "API + MCP",
  api: "API",
  mcp: "MCP",
  webhook_only: "Webhooks only",
  no_api: "No API",
};
export const API_FILTERS = [
  ["any_api", "Has API, MCP or webhooks"],
  ["api_and_mcp", "API + MCP"],
  ["api", "API"],
  ["mcp", "MCP"],
  ["webhook_only", "Webhooks only"],
  ["no_api", "No API"],
];

export const MODEL_LENSES = [
  ["api_score", "API", API_SCORE_MAX],
  ["gap", "Gap", 5],
  ["potential", "Potential", 5],
  ["produce", "Produce", 5],
  ["passive", "Passive", 5],
  ["econ", "Economics", 5],
  ["proof", "Proof", 5],
  ["risk", "Risk (5 = safe)", 5],
  ["breadth", "Breadth", 5],
];

export const MODEL_HORIZONS = [
  ["h90", "0 to 90 days"],
  ["h12", "6 to 12 months"],
  ["h36", "2 to 3 years"],
];

const RUNTIME_LABELS = {
  cloud: "Cloud",
  hybrid: "Hybrid",
  local_only: "Local-only",
  browser_extension: "Browser ext.",
};
const RUNTIME_CLASS = { cloud: "rt-cloud", local_only: "rt-local", hybrid: "rt-other", browser_extension: "rt-other" };

const STREAM_WORDS = {
  rtm_ops: "RTM ops",
  smb_whitelabel: "SMB white label",
  smb_outreach: "SMB outreach",
  micro_saas_ai: "Micro SaaS AI",
  apps_courses_sites: "Apps, courses and sites",
  faceless_social: "Faceless social",
  watch_widget_data: "Watch, widget and data",
  marketplace: "Marketplace",
};

const ACRONYMS = {
  ai: "AI", api: "API", mcp: "MCP", saas: "SaaS", smb: "SMB", rtm: "RTM", seo: "SEO", crm: "CRM", pdf: "PDF",
  ltd: "LTD", kdp: "KDP", pod: "POD", ugc: "UGC", llm: "LLM", b2b: "B2B", b2c: "B2C", cta: "CTA", roi: "ROI",
  url: "URL", ui: "UI", ux: "UX", sms: "SMS", faq: "FAQ", cms: "CMS", etsy: "Etsy",
};

/** snake_case id to words: "smb_whitelabel" -> "SMB white label"; acronyms keep their case ("ai_run" -> "AI run"). */
export function humanize(value) {
  if (typeof value !== "string" || value.trim() === "") return "";
  const key = value.trim();
  if (Object.hasOwn(STREAM_WORDS, key)) return STREAM_WORDS[key];
  const words = key.replace(/_/g, " ").replace(/\s*\+\s*/g, " + ")
    .split(" ")
    .map((w) => (Object.hasOwn(ACRONYMS, w.toLowerCase()) ? ACRONYMS[w.toLowerCase()] : w))
    .join(" ");
  return words.charAt(0).toUpperCase() + words.slice(1);
}

export function runtimeLabel(value) {
  if (typeof value !== "string" || value === "") return "";
  return Object.hasOwn(RUNTIME_LABELS, value) ? RUNTIME_LABELS[value] : "";
}

export function runtimeClass(value) {
  return typeof value === "string" && Object.hasOwn(RUNTIME_CLASS, value) ? RUNTIME_CLASS[value] : "";
}

/** "id 4.5: model | id2 4: model" -> [{ id, score, model }]. */
export function parseStreams(value) {
  if (typeof value !== "string" || value.trim() === "") return [];
  const out = [];
  for (const part of value.split(" | ")) {
    const match = /^(\S+)\s+([0-9]+(?:\.[0-9]+)?):\s*(.*)$/.exec(part.trim());
    if (match) out.push({ id: match[1], score: Number(match[2]), model: match[3] });
    else if (part.trim() !== "") out.push({ id: part.trim(), score: null, model: "" });
  }
  return out;
}

/** "7 Codes $221.13" -> { name: "7 Codes", price: 221.13 }; no "$" -> { name: text, price: null }. */
export function parseTier(value) {
  if (typeof value !== "string" || value.trim() === "") return null;
  const text = value.trim();
  const match = /^(.*?)\s*\$([\d,]+(?:\.\d{1,2})?)$/.exec(text);
  if (!match) return { name: text, price: null };
  const price = Number(match[2].replace(/,/g, ""));
  return { name: match[1].trim() || text, price: Number.isFinite(price) ? price : null };
}

/** API status -> badge { label, className, glyph } or null for anything outside the five values. */
export function apiBadge(status) {
  if (typeof status !== "string" || !Object.hasOwn(API_LABELS, status)) return null;
  if (status === "api_and_mcp") return { label: API_LABELS[status], className: "api-both", glyph: "{ }" };
  if (status === "no_api") return { label: API_LABELS[status], className: "api-none", glyph: "\u2205" };
  return { label: API_LABELS[status], className: "api-known", glyph: "{ }" };
}

export function apiScoreText(value) {
  if (typeof value !== "number" || !Number.isFinite(value)) return "";
  const n = Math.max(0, Math.min(API_SCORE_MAX, value));
  return (Math.round(n * 10) / 10).toString() + " / " + API_SCORE_MAX;
}

const ASSUMED_SUFFIX = /\s*\(assumed[^)]*\)\s*$/i;

/** Unlock line: "1 Code, $49"; "Any paid tier" when the tier is only assumed; "" for no_api. */
export function unlockText(v8) {
  if (!v8 || v8.api_status === "no_api") return "";
  const raw = typeof v8.api_unlock_tier === "string" ? v8.api_unlock_tier.trim() : "";
  if (raw === "") return "";
  if (ASSUMED_SUFFIX.test(raw)) return "Any paid tier";
  const price = typeof v8.api_tier_price === "number" && Number.isFinite(v8.api_tier_price)
    ? ", " + formatMoney(v8.api_tier_price)
    : "";
  return raw + price;
}

/** Unlock tier name without its price: "Growth"; "any tier" when only assumed; "" for no_api. */
export function unlockName(v8) {
  if (!v8 || v8.api_status === "no_api") return "";
  const raw = typeof v8.api_unlock_tier === "string" ? v8.api_unlock_tier.trim() : "";
  if (raw === "") return "";
  if (ASSUMED_SUFFIX.test(raw)) return "any tier";
  return raw;
}

export function hostOf(url) {
  const safe = safeHttpUrl(url);
  if (safe == null) return "";
  return new URL(safe).hostname.replace(/^www\./, "");
}

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

/** "2026-12-02" or ISO -> "Dec 2 2026". */
export function shortDate(value) {
  if (typeof value !== "string") return "";
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(value.trim());
  if (!m) return "";
  const month = Number(m[2]);
  if (month < 1 || month > 12) return "";
  return MONTHS[month - 1] + " " + Number(m[3]) + " " + m[1];
}

export function ltdLine(value) {
  if (value === "not_stated") {
    return "The vendor offers this, but the AppSumo page does not say the lifetime deal includes it. Ask the founder before buying.";
  }
  if (value === "excluded") return "Paid add-on, not in the lifetime deal.";
  return "AppSumo page says the lifetime deal includes this.";
}

export const NO_API_TEXT = "We read the AppSumo page and the vendor site and found no API, MCP or webhooks. Every automation of this tool goes through its screen (more AI usage).";

const API_NOTE_FALLBACK = {
  api_and_mcp: "Documented API and an MCP server a bot can call.",
  api: "Documented API a bot can call.",
  mcp: "MCP server a bot can call.",
  webhook_only: "Webhooks or Zapier, Make or n8n triggers only.",
  no_api: NO_API_TEXT,
};

export function apiNote(v8) {
  const note = v8 && typeof v8.api_note === "string" ? v8.api_note.trim() : "";
  if (note !== "") return note.length > 240 ? note.slice(0, 239) + "\u2026" : note;
  return v8 && Object.hasOwn(API_NOTE_FALLBACK, v8.api_status) ? API_NOTE_FALLBACK[v8.api_status] : "";
}

const CREDIT_CHIPS = [
  ["expiring_pool", "Expiring credits", "warn"],
  ["one_time_pool", "One-time credits", "warn"],
  ["unclear_capacity", "Credits unclear", "warn"],
  ["monthly_refill+one_time", "Refill + one-time", "neutral"],
  ["byok", "Bring your own key", "neutral"],
];
const CREDIT_QUIET = new Set(["monthly_refill", "feature_license", "unlimited"]);
const CREDIT_WORDS = {
  expiring_pool: "Credits that expire",
  one_time_pool: "One-time credits (no refill)",
  unclear_capacity: "Credit capacity not stated",
  "monthly_refill+one_time": "Monthly refill plus one-time credits",
  byok: "Bring your own AI key",
  monthly_refill: "Monthly refill",
  feature_license: "Feature license (no credits)",
  unlimited: "Unlimited",
};

export function splitCredit(value) {
  const text = typeof value === "string" ? value.trim() : "";
  const delayed = text.includes("+delayed_unlock");
  return { base: text.replace("+delayed_unlock", ""), delayed };
}

/** credit_model -> one chip { label, tone } or null (first match wins; an unmapped base shows no chip). */
export function creditChip(value, delayedFlag = false) {
  const { base, delayed } = splitCredit(value);
  if (delayed || delayedFlag === true) return { label: "Day-60 unlock", tone: "warn" };
  for (const [key, label, tone] of CREDIT_CHIPS) {
    if (base === key) return { label, tone };
  }
  if (base !== "" && !CREDIT_QUIET.has(base) && typeof console !== "undefined") {
    console.warn("credit_model base not mapped:", base);
  }
  return null;
}

export function creditText(value) {
  const { base } = splitCredit(value);
  return Object.hasOwn(CREDIT_WORDS, base) ? CREDIT_WORDS[base] : "Credit model not stated";
}

/** Angle line: top stream model sentence, else stream + money angle; plain words. */
export function angleLine(v8) {
  if (!v8) return "";
  if (typeof v8.angle_line === "string" && v8.angle_line.trim() !== "") return v8.angle_line.trim().slice(0, 120);
  const streams = parseStreams(v8.potential_streams);
  const top = streams[0];
  if (top && top.model) {
    const head = humanize(top.id);
    const sentence = top.model.trim().replace(/\s+/g, " ").replace(/^[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+:\s*/, "");
    // Lowercase the first letter only for a plain word ("Affiliate"); keep "AI-run" and "SaaS" intact.
    const first = /^[A-Za-z]+/.exec(sentence);
    const lowered = first && /^[A-Z][a-z]*$/.test(first[0]) ? sentence.charAt(0).toLowerCase() + sentence.slice(1) : sentence;
    const flat = (x) => x.toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
    if (head && flat(sentence).startsWith(flat(head))) return sentence;
    return (head ? head + ": " : "") + lowered;
  }
  const bits = [humanize(v8.top_stream), humanize(v8.opportunity)].filter((x) => x !== "");
  return bits.join(", ");
}

/** Card angle: readable, cut at a word boundary (never mid-word), no "e.g." tails. */
export function cardAngle(text, max = 80) {
  if (typeof text !== "string") return "";
  const tidy = (x) => {
    let t = x.trim();
    const open = t.lastIndexOf("(");
    if (open > t.lastIndexOf(")")) t = t.slice(0, open); // never leave a half-open parenthesis
    return t.replace(/[\s:;,\/&+\-\u2013(]+$/, "").replace(/\s+(and|or|with|for|to|of|the|a|an)$/i, "").trim();
  };
  const t = tidy(text.replace(/\s+/g, " ").replace(/\s*\(?\be\.g\.[^)]*\)?\s*$/i, ""));
  if (t.length <= max) return t;
  const cut = t.slice(0, max + 1);
  const at = cut.lastIndexOf(" ");
  return tidy(at > max * 0.5 ? cut.slice(0, at) : t.slice(0, max)) + "\u2026";
}

const RISK_WORDS = [
  [/unproven \(0 reviews\)/i, "No reviews yet. If you buy, take only the recommended tier and stay inside the refund window."],
  [/browser\/ui-only route/i, "Only works through a web page, not an API."],
  [/function untagged by regex/i, "Not hand-checked yet."],
  [/potential < 3/i, "Weak passive income potential."],
  [/confirmed no api/i, "No API: every automation goes through the screen (more AI usage)."],
  [/lifetime deal includes it/i, "The vendor has an API, but the AppSumo page does not say the lifetime deal includes it. Ask the founder before buying."],
];

/** Cap and flag reasons from v8.2 `why` as plain sentences (never the raw string). */
export function riskLines(v8) {
  if (!v8) return [];
  if (Array.isArray(v8.risk_notes) && v8.risk_notes.length > 0) {
    return v8.risk_notes.filter((x) => typeof x === "string" && x.trim() !== "").map((x) => x.trim().slice(0, 140));
  }
  const why = typeof v8.why === "string" ? v8.why : "";
  const out = [];
  for (const part of why.split(/;\s*/)) {
    if (/^(?:AUTO-VERIFY|hand-audit|score capped)/i.test(part.trim())) continue;
    const m = /(?:also caps? \w+:|cap->\w+:|FLAG)\s*(.*)$/i.exec(part);
    if (!m) continue;
    const text = m[1].trim();
    if (text === "" || /^LABEL\b/i.test(text)) continue;
    const mapped = RISK_WORDS.find(([rx]) => rx.test(text));
    const line = mapped ? mapped[1] : text.replace(/\s*->\s*/g, ": ").slice(0, 140);
    if (!out.includes(line)) out.push(line);
  }
  return out;
}


const VERIFY_KEYS = /^(?:AUTO-VERIFY|hand-audit|score capped to the|cap->|also caps?|FLAG|NOTE|already owned|features fp\b)/i;

/** How the verdict was checked (v8.2, no Verify verdict): tag source, automatic check, hand audit, score cap. Plain sentences from `why` and `tag_source`. */
export function verifyTrail(v8) {
  const out = { source: null, steps: [], capped: null };
  if (!v8 || typeof v8 !== "object") return out;
  const tag = typeof v8.tag_source === "string" ? v8.tag_source.trim() : "";
  if (tag === "verified") out.source = "Function tag: verified by hand";
  else if (tag === "auto_verified") out.source = "Function tag: verified automatically";
  else if (tag === "regex") out.source = "Function tag: guessed from text, not hand-checked";
  else if (tag !== "") out.source = "Function tag: " + tag.replace(/_/g, " ");
  const why = typeof v8.why === "string" ? v8.why : "";
  const parts = why.split(/;\s*/);
  for (let i = 0; i < parts.length; i += 1) {
    const part = parts[i].trim();
    let m = /^score capped to the (\w+) band by verification \(was ([0-9.]+)\)/i.exec(part);
    if (m) {
      out.capped = "Score capped to the " + m[1] + " band after checking (it was " + m[2] + " before the check).";
      continue;
    }
    m = /^AUTO-VERIFY (pass|soft-fail|hard-fail) -> (\w+)(?::\s*(.*))?$/i.exec(part);
    if (m) {
      const result = m[1].toLowerCase();
      const lead = result === "pass" ? "Automatic check passed. Verdict: " + m[2] + "."
        : result === "soft-fail" ? "Automatic check found open questions. Verdict: " + m[2] + "."
          : "Automatic check found a blocking problem. Verdict: " + m[2] + ".";
      out.steps.push(lead + (m[3] ? " " + m[3].trim() : ""));
      continue;
    }
    if (/^hand-audit\b/i.test(part)) {
      let text = part.replace(/^hand-audit\s*/i, "Hand audit ");
      while (i + 1 < parts.length && !VERIFY_KEYS.test(parts[i + 1].trim())) {
        i += 1;
        text += "; " + parts[i].trim();
      }
      out.steps.push(text.replace(/\s*->\s*/g, " to ").slice(0, 600));
    }
  }
  return out;
}

/** Dossier link for a slug, or null when no dossier has been built yet (`index` = parsed /dossiers/index.json). */
export function dossierHref(slug, index) {
  if (typeof slug !== "string" || !/^[a-z0-9][a-z0-9-]*$/.test(slug)) return null;
  const list = index && Array.isArray(index.slugs) ? index.slugs : [];
  return list.includes(slug) ? "/dossiers/" + slug + ".md" : null;
}

const FUNC_LABELS = {
  gbp_local_rank: "Google Business Profile and local-search ranking",
  missed_call_textback: "missed-call text-back and SMS follow-up",
  ai_phone_agent: "an AI phone receptionist",
  ebay_listing: "eBay listing management",
  etsy_pod: "Etsy print-on-demand listings",
  gig_fulfillment: "gig and freelance job fulfillment",
  review_mgmt: "review and reputation management",
  smb_outreach: "SMB outreach and follow-up",
  ops_ticketing: "ops ticketing and issue tracking",
  inventory_tracking: "inventory and stock tracking",
  sop_dashboards: "SOP and operations dashboards",
  watch_alert: "watch-and-alert monitoring",
  embeddable_widget: "embeddable widgets",
  data_feed: "data feeds",
  affiliate_directory: "affiliate or directory sites",
  faceless_video: "faceless short-form video",
  nag_automation: "recurring-task and reminder automation",
  web_to_app_wrapper: "turning a website into a mobile app",
  mobile_app_builder: "building mobile apps",
  course_ai_production: "AI-assisted course production",
  lms_hosting: "hosting courses and memberships",
  book_writer: "book and ebook writing",
  autoblog_publish: "auto-publishing articles to a blog or site",
  render_api: "an API that generates PDFs and images",
  private_llm_api: "a private LLM API",
  browser_rpa: "browser automation",
  ai_business_agent: "an AI business agent",
  storefront_builder: "online storefront building",
  social_trend_radar: "social trend tracking",
  social_scheduler: "social-media scheduling",
  ad_intel: "competitor ad tracking",
  ads_manager: "ad campaign management",
  lead_db: "lead databases",
  backend_builder: "backend and app building",
  landing_pages: "landing pages",
  design_assets: "design assets and templates",
  prompt_tool: "prompt tooling",
  marketing_workflows: "marketing workflows",
  chatbot_builder: "chatbot building",
  short_links: "short links",
  content_writing: "content writing",
  seo_keyword_backlink: "SEO keywords and backlinks",
};

const SUMMARY_FILLER = /^(look no further|meet \w+|introducing \w+|the ultimate solution|are you tired|frustrated with|hey[,!]?\s*hey|if only there was)\b/i;
// Problem-statement openers ("Scattered tools waste time", "Tired of...") say nothing about the product.
const SUMMARY_HOOK = /^(you('ve| have) got\b|still \w+|keeping \w+|running an?\b|posting consistently\b|stop losing\b|tired of\b|don't (want|let)\b|no more\b|imagine\b|sound familiar\b|if you('re| are)\b|scattered\b|juggling\b|struggling\b|wasting\b)/i;

function andList(items) {
  const list = (Array.isArray(items) ? items : []).map((x) => String(x).trim()).filter(Boolean);
  if (list.length === 0) return "";
  if (list.length === 1) return list[0];
  if (list.length === 2) return list[0] + " and " + list[1];
  return list.slice(0, -1).join(", ") + ", and " + list[list.length - 1];
}

/** First 2–3 plain sentences, never mid-word, skipping rhetorical or filler lines. */
export function summarySentences(text, maxSentences = 3, maxChars = 420) {
  if (typeof text !== "string" || text.trim() === "") return "";
  let raw = text.replace(/\s+/g, " ").trim();
  raw = raw.split(/\bTL;DR\b/i)[0].trim();
  const parts = raw.match(/[^.!?]+[.!?]+|[^.!?]+$/g) || [raw];
  const out = [];
  let used = 0;
  for (const part of parts) {
    const sentence = part.trim().replace(/^[-•]\s*/, "");
    if (sentence.length < 20) continue;
    if (/[?]$/.test(sentence)) continue;
    if (SUMMARY_FILLER.test(sentence) || SUMMARY_HOOK.test(sentence)) continue;
    if (out.length && used + sentence.length + 1 > maxChars) break;
    const cleaned = tidySentence(sentence);
    out.push(cleaned);
    used += cleaned.length + 1;
    if (out.length >= maxSentences) break;
  }
  return out.join(" ");
}

function tidySentence(sentence) {
  const text = sentence.replace(/\s+/g, " ").trim();
  if (/[.!?]$/.test(text)) return text;
  return text + ".";
}

function fallbackSummary(deal, v8, product) {
  const name = deal && typeof deal.name === "string" ? deal.name.trim() : "";
  if (!name) return "";
  const fn = v8 && typeof v8.primary_function === "string" ? v8.primary_function : "";
  const job = fn && fn !== "other" && Object.hasOwn(FUNC_LABELS, fn) ? FUNC_LABELS[fn] : "";
  const category = product && typeof product.category === "string" ? product.category.trim() : "";
  const runtime = runtimeLabel(v8 && v8.runtime_model).toLowerCase();
  if (job && job.startsWith("an ")) {
    return name + " is " + job + (runtime ? " that runs as a " + runtime + " app" : "") + ".";
  }
  if (job) {
    return name + " is a tool for " + job + (runtime ? ", running as a " + runtime + " app" : "") + ".";
  }
  if (category) {
    return name + " is a " + category + " tool" + (runtime ? " that runs as a " + runtime + " app" : "") + ".";
  }
  if (runtime) return name + " is a " + runtime + " tool.";
  return "";
}

/**
 * "What it does" copy from real listing/v8 fields only. Never invents facts or shows raw slugs.
 * product: optional excerpts (tagline, overview, features, best_for, alternatives, integrations, terms, category).
 */
export function whatItDoes(input) {
  const product = input && input.product && typeof input.product === "object" ? input.product : {};
  const deal = input && input.deal && typeof input.deal === "object" ? input.deal : {};
  const v8 = input && input.v8 && typeof input.v8 === "object" ? input.v8 : {};
  const tagline = typeof product.tagline === "string" ? product.tagline.replace(/\s+/g, " ").trim() : "";
  let overview = typeof product.overview === "string" ? product.overview.replace(/\s+/g, " ").trim() : "";
  // AppSumo overviews often start with the headline glued to the next sentence ("...with AI Scattered tools...").
  if (tagline && overview.toLowerCase().startsWith(tagline.toLowerCase().replace(/[.!]+$/, ""))) {
    overview = overview.slice(tagline.replace(/[.!]+$/, "").length).replace(/^[\s.!:,-]+/, "");
  }
  const body = summarySentences(overview);
  let summary = tagline ? (body ? tidySentence(tagline) + " " + body : tidySentence(tagline)) : body;
  const fallback = fallbackSummary(deal, v8, product);
  if (!summary) summary = fallback;
  else if (summary.split(/[.!]+\s*/).filter(Boolean).length < 2 && fallback && !summary.toLowerCase().includes(String(deal.name || "").toLowerCase())) {
    summary = tidySentence(summary) + " " + fallback;
  }

  const bullets = [];
  const seen = new Set();
  const add = (line) => {
    const text = typeof line === "string" ? line.replace(/\s+/g, " ").trim() : "";
    if (!text || text.length < 4) return;
    // AppSumo plan templates ("{{}} user(s)") have no number outside the tier: not useful here.
    if (/\{\{|\}\}/.test(text)) return;
    const key = text.toLowerCase();
    if (seen.has(key)) return;
    seen.add(key);
    bullets.push(text);
  };
  const features = Array.isArray(product.features) ? product.features : [];
  for (const feature of features) {
    if (bullets.length >= 4) break;
    add(feature);
  }
  if (Array.isArray(product.best_for) && product.best_for.length) add("Best for: " + andList(product.best_for) + ".");
  if (bullets.length < 5 && Array.isArray(product.alternatives) && product.alternatives.length) {
    add("Alternative to: " + andList(product.alternatives) + ".");
  }
  if (bullets.length < 5 && Array.isArray(product.integrations) && product.integrations.length) {
    add("Integrates with: " + andList(product.integrations.slice(0, 6)) + ".");
  }
  if (bullets.length < 5 && Array.isArray(product.terms) && product.terms.length) add(tidySentence(product.terms[0]));
  if (bullets.length < 3) {
    const api = apiBadge(v8.api_status);
    if (api && api.className !== "api-none") add("Connects over " + api.label + ".");
    const credit = creditText(v8.credit_model);
    if (credit && credit !== "Credit model not stated") add(tidySentence(credit));
    const runtime = runtimeLabel(v8.runtime_model);
    if (runtime) add("Runs as a " + runtime.toLowerCase() + " app.");
  }
  return { summary, bullets: bullets.slice(0, 5) };
}


/** True when the row may be listed: v8.2 model, verified API check, one of the five statuses. */
export function isListable(v8) {
  return Boolean(v8 && v8.model === MODEL && v8.api_verify_state === "verified" && apiBadge(v8.api_status));
}

export function presentV8(raw) {
  const v8 = raw && typeof raw === "object" ? raw : null;
  if (!v8) return { has: false, listable: false };
  const own = parseTier(v8.best_own_use_tier);
  const resale = parseTier(v8.best_resale_tier);
  return {
    has: true,
    listable: isListable(v8),
    verdict: textOr(v8.v8_verdict, "Not scored"),
    score: formatScore(v8.v8_score),
    own,
    resale,
    api: apiBadge(v8.api_status),
    apiScore: apiScoreText(v8.api_score),
    unlock: unlockText(v8),
    unlockName: unlockName(v8),
    credit: creditChip(v8.credit_model, v8.delayed_unlock),
    runtime: runtimeLabel(v8.runtime_model),
    runtimeClass: runtimeClass(v8.runtime_model),
    angle: angleLine(v8),
    confidence: textOr(v8.confidence, ""),
  };
}



// ---------- Ask the founder (AppSumo public Q&A) ----------
const ASK_API = "Does the lifetime deal include API access (REST API, webhooks or an MCP server)? If yes, which tier unlocks it, and are there rate limits?";
const ASK_CREDITS = "What are the exact usage limits on each tier (credits, runs or quotas), and do they refill monthly or are they a one-time pool?";

/** What is still open about API or credits for this deal: drives the drafted question. */
export function openQuestions(v8) {
  const row = v8 && typeof v8 === "object" ? v8 : {};
  const topics = [];
  if (row.api_status === "no_api" || !row.api_status || row.api_verify_state === "pending") topics.push("api");
  if (!row.credit_model || row.credit_model === "unclear_capacity") topics.push("credits");
  return topics;
}

/** Plain question text James can paste on AppSumo. Empty when nothing is open. */
export function draftQuestion(v8) {
  const topics = openQuestions(v8);
  const lines = [];
  if (topics.includes("api")) lines.push(ASK_API);
  if (topics.includes("credits")) lines.push(ASK_CREDITS);
  if (lines.length === 0) return "";
  return "Hi! Before buying, a quick question. " + lines.join(" ") + " Thanks!";
}

/** The product's public Questions page. Null for a bad slug. */
export function questionsUrl(slug) {
  return typeof slug === "string" && /^[a-z0-9][a-z0-9-]{0,120}$/.test(slug)
    ? "https://appsumo.com/products/" + slug + "/questions/"
    : null;
}

/** deal_details.qa_answers_json -> { checked, answered[], waiting[] }. Never throws. */
export function parseQa(value) {
  let body = value;
  if (typeof value === "string") {
    try { body = JSON.parse(value); } catch { body = null; }
  }
  const pick = (items) => (Array.isArray(items) ? items : [])
    .filter((i) => i && typeof i === "object" && typeof i.title === "string")
    .map((i) => ({
      created: typeof i.created === "string" ? i.created : "",
      title: i.title.trim(),
      question: typeof i.question === "string" ? i.question.trim() : "",
      answer: typeof i.answer === "string" ? i.answer.trim() : "",
      topic: i.topic === "credits" ? "Credits" : "API",
    }));
  const b = body && typeof body === "object" ? body : {};
  return { checked: typeof b.checked === "string" ? b.checked : "", answered: pick(b.answered), waiting: pick(b.waiting) };
}
