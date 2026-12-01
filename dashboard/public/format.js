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

export const LENSES = [
  ["ROUTE", "Route"],
  ["PRODUCE", "Produce"],
  ["GAP", "Gap"],
  ["PASSIVE", "Passive"],
  ["PROOF", "Proof"],
  ["RISK", "Risk"],
  ["BREADTH", "Breadth"],
];

export const HORIZONS = [
  ["H90_0_90d", "0-90 days"],
  ["H12_6_12mo", "6-12 months"],
  ["H36_2_3y", "2-3 years"],
];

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
  if (value == null || value === "") return "unknown";
  const text = String(value).trim();
  if (text === "") return "unknown";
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
  if (typeof value !== "number" || !Number.isFinite(value)) return "\u2014";
  return (Math.round(value * 10) / 10).toFixed(1);
}

export function formatMoney(value) {
  if (typeof value !== "number" || !Number.isFinite(value)) return "\u2014";
  if (Number.isInteger(value)) return "$" + value;
  return "$" + value.toFixed(2);
}

export function formatRating(deal, score) {
  const rating = typeof deal.average_rating === "number"
    ? deal.average_rating
    : (score && typeof score.appsumo_rating === "number" ? score.appsumo_rating : null);
  const reviews = typeof deal.review_count === "number"
    ? deal.review_count
    : (score && typeof score.appsumo_reviews === "number" ? score.appsumo_reviews : null);
  if (rating == null && reviews == null) return "\u2014";
  const ratingText = rating == null ? "\u2014" : String(Math.round(rating * 100) / 100);
  const reviewText = reviews == null ? "\u2014" : String(reviews);
  return ratingText + " (" + reviewText + ")";
}

export function meterStep(value, max) {
  if (typeof value !== "number" || !Number.isFinite(value) || typeof max !== "number" || max <= 0) return 0;
  const pct = Math.max(0, Math.min(100, (value / max) * 100));
  return Math.round(pct / 5) * 5;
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

export function presentDeal(row, priceSlugs, now = Date.now()) {
  const deal = row && typeof row === "object" ? row : {};
  const score = deal.latest_score && typeof deal.latest_score === "object" ? deal.latest_score : {};
  const slug = typeof deal.slug === "string" ? deal.slug : "";
  const plus = typeof deal.plus_price === "number"
    ? deal.plus_price
    : (typeof score.plus_price === "number" ? score.plus_price : null);
  let status = "\u2014";
  if (deal.browse_status === "current") status = "Active";
  else if (deal.browse_status === "gone") status = "Gone";
  else if (deal.browse_status != null && String(deal.browse_status).trim() !== "") status = String(deal.browse_status);
  return {
    slug,
    name: textOr(deal.name, slug || "Untitled"),
    verdict: textOr(score.v7_verdict, "\u2014"),
    score: formatScore(score.v7_score),
    grade: textOr(score.v7_grade, "\u2014"),
    theme: textOr(deal.theme || deal.category, "\u2014"),
    listing: textOr(deal.listing_type, "\u2014"),
    price: formatMoney(deal.price),
    plus: formatMoney(plus),
    ends: deadlineText(deal.deadline_iso, deal.deadline_et, now),
    refundDays: deal.refundable_days == null || deal.refundable_days === "" ? "\u2014" : String(deal.refundable_days),
    rating: formatRating(deal, score),
    budget: textOr(score.budget_fit, "\u2014"),
    runtime: textOr(score.runtime_note, ""),
    isNew: isNewSinceYesterday(deal.first_seen_at, now),
    priceChanged: Boolean(priceSlugs && priceSlugs.has && priceSlugs.has(slug)),
    url: safeHttpUrl(deal.url),
    status,
    v8: presentV8(deal.latest_v8),
  };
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
      out[key] = value == null || value === "" ? "unknown" : formatWhen(value);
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
  out.refund_countdown = refundAt == null ? "unknown" : countdownLabel(source.refund_by, now);
  return out;
}

export function runStatus(ok) {
  if (ok === true) return "ok";
  if (ok === false) return "failed";
  return "unknown";
}

export function barWidth(value, max) {
  if (typeof value !== "number" || !Number.isFinite(value) || typeof max !== "number" || max <= 0) return 0;
  return Math.max(0, Math.min(100, Math.round((value / max) * 100)));
}

// ---------- v8.1 (scores_v8) ----------
export const V8_LENSES = [
  ["route_score", "Route"],
  ["gap", "Gap"],
  ["potential", "Potential"],
  ["produce", "Produce"],
  ["passive", "Passive"],
  ["econ", "Economics"],
  ["proof", "Proof"],
  ["risk", "Risk (5 = safe)"],
  ["breadth", "Breadth"],
];

export const V8_HORIZONS = [
  ["h90", "0-90 days"],
  ["h12", "6-12 months"],
  ["h36", "2-3 years"],
];

const RUNTIME_LABELS = {
  cloud: "Cloud",
  hybrid: "Hybrid",
  local_only: "Runs locally",
  browser_extension: "Browser extension",
};

/** snake_case id to words: "smb_whitelabel" -> "Smb whitelabel". */
export function humanize(value) {
  if (typeof value !== "string" || value.trim() === "") return "";
  const words = value.trim().replace(/_/g, " ").replace(/\s*\+\s*/g, " + ");
  return words.charAt(0).toUpperCase() + words.slice(1);
}

export function runtimeLabel(value) {
  if (typeof value !== "string" || value === "") return "";
  return Object.hasOwn(RUNTIME_LABELS, value) ? RUNTIME_LABELS[value] : humanize(value);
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

export function presentV8(raw) {
  const v8 = raw && typeof raw === "object" ? raw : null;
  if (!v8) {
    return {
      has: false,
      verdict: "\u2014",
      score: "\u2014",
      ownTier: "\u2014",
      resaleTier: "",
      credit: "\u2014",
      delayedUnlock: false,
      runtime: "",
      stream: "\u2014",
      opportunity: "",
      confidence: "",
    };
  }
  const resale = typeof v8.best_resale_tier === "string" ? v8.best_resale_tier.trim() : "";
  return {
    has: true,
    verdict: textOr(v8.v8_verdict, "\u2014"),
    score: formatScore(v8.v8_score),
    ownTier: textOr(v8.best_own_use_tier, "\u2014"),
    resaleTier: resale,
    credit: humanize(String(v8.credit_model || "").replace(/\+?delayed_unlock/, "")) || "\u2014",
    delayedUnlock: v8.delayed_unlock === true,
    runtime: runtimeLabel(v8.runtime_model),
    stream: humanize(v8.top_stream) || "\u2014",
    opportunity: humanize(v8.opportunity),
    confidence: textOr(v8.confidence, ""),
  };
}
