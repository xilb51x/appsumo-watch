// Hide list and the material-change signature. The same module runs in the browser
// and in the read API so a stored signature matches the next poll.
//
// A hide stores the signature of the deal at that moment. A later change to the
// score, verdict, summary, API/MCP status, plan tiers, function tags, or the
// curated feature list produces a different signature and the deal returns.
// Review counts, prices, and crawl timestamps are left out so ordinary
// catalog noise does not unhide a deal.

const SLUG_RE = /^[a-z0-9-]{1,80}$/;
const SIG_RE = /^[a-f0-9]{16}$/;

// v8 fields the scorer rewrites when a product change matters, plus the card
// blurb and the feature-list digest. `why` also carries the pipeline
// `features fp` token, so a rollout on a hand-audited deal still changes this.
const V8_KEYS = [
  "v8_score",
  "v8_verdict",
  "why",
  "functions",
  "primary_function",
  "api_status",
  "api_score",
  "api_ltd_access",
  "scoring_version",
  "best_own_use_tier",
  "best_resale_tier",
  "best_value_tier",
  "minimum_viable_tier",
  "entry_tier",
  "opportunity",
  "potential_streams",
  "credit_model",
  "runtime_model",
];

export const HIDDEN_STORAGE_KEY = "aw-hidden-deals-v1";

function fnv1a(text, seed) {
  let h = seed >>> 0;
  for (let i = 0; i < text.length; i += 1) {
    h ^= text.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  return (h >>> 0).toString(16).padStart(8, "0");
}

export function digest(text) {
  const body = String(text);
  return fnv1a(body, 0x811c9dc5) + fnv1a(body, 0x811c9dc5 ^ 0x9e3779b9);
}

function canon(value) {
  if (value == null) return "";
  if (typeof value === "number") return Number.isFinite(value) ? JSON.stringify(value) : "";
  if (typeof value === "boolean") return value ? "true" : "false";
  if (typeof value === "string") return value.trim();
  if (Array.isArray(value)) return value.map(canon).join("|");
  return "";
}

/** Stable digest of a curated feature list. Empty when the deal has no feature bullets. */
export function featureFingerprint(features) {
  if (!Array.isArray(features)) return "";
  const lines = [];
  for (const item of features) {
    if (typeof item !== "string") continue;
    const text = item.trim().toLowerCase();
    if (text) lines.push(text);
  }
  lines.sort();
  return lines.length === 0 ? "" : digest(lines.join("\n"));
}

function v8Of(deal) {
  if (!deal || typeof deal !== "object") return {};
  const direct = deal.latest_v8;
  if (direct && typeof direct === "object") return direct;
  return {};
}

/** Signature of the fields that should bring a hidden deal back. */
export function materialSignature(deal) {
  const v8 = v8Of(deal);
  const parts = [];
  for (const key of V8_KEYS) parts.push(key + "=" + canon(v8[key]));
  parts.push("card_summary=" + canon(deal && deal.card_summary));
  parts.push("feature_fp=" + canon(deal && deal.feature_fp));
  return digest(parts.join("\n"));
}

function asRecord(raw) {
  if (!raw || typeof raw !== "object") return null;
  const slug = raw.slug;
  const signature = raw.signature;
  if (typeof slug !== "string" || !SLUG_RE.test(slug)) return null;
  if (typeof signature !== "string" || !SIG_RE.test(signature)) return null;
  const hiddenAt = typeof raw.hidden_at === "string" && raw.hidden_at.length <= 40 ? raw.hidden_at : "";
  return { slug, signature, hidden_at: hiddenAt };
}

export function normalizeHidden(raw) {
  const list = Array.isArray(raw) ? raw : (raw && typeof raw === "object" && Array.isArray(raw.hidden) ? raw.hidden : []);
  const out = [];
  const seen = new Set();
  for (const item of list) {
    const rec = asRecord(item);
    if (!rec || seen.has(rec.slug)) continue;
    seen.add(rec.slug);
    out.push(rec);
  }
  return out;
}

/**
 * Drop hides whose deal is in `deals` and whose signature changed.
 * A slug that is not in this snapshot stays hidden (it may be off the current page).
 */
export function reconcileHidden(records, deals) {
  const sigs = new Map();
  for (const deal of Array.isArray(deals) ? deals : []) {
    if (!deal || typeof deal.slug !== "string" || !SLUG_RE.test(deal.slug)) continue;
    const sig = typeof deal.material_sig === "string" && SIG_RE.test(deal.material_sig)
      ? deal.material_sig
      : materialSignature(deal);
    sigs.set(deal.slug, sig);
  }
  const kept = [];
  const dropped = [];
  for (const rec of normalizeHidden(records)) {
    const sig = sigs.get(rec.slug);
    if (sig == null || sig === rec.signature) kept.push(rec);
    else dropped.push(rec);
  }
  return { kept, dropped };
}

export function hiddenSlugSet(records) {
  return new Set(normalizeHidden(records).map((rec) => rec.slug));
}

export function readHidden(storage) {
  if (!storage || typeof storage.getItem !== "function") return [];
  try {
    const text = storage.getItem(HIDDEN_STORAGE_KEY);
    if (!text) return [];
    return normalizeHidden(JSON.parse(text));
  } catch {
    return [];
  }
}

export function writeHidden(storage, records) {
  if (!storage || typeof storage.setItem !== "function") return;
  const clean = normalizeHidden(records);
  storage.setItem(HIDDEN_STORAGE_KEY, JSON.stringify({ v: 1, hidden: clean }));
}

export function rememberHide(records, slug, signature, hiddenAt) {
  const rec = asRecord({ slug, signature, hidden_at: hiddenAt || "" });
  if (!rec) return normalizeHidden(records);
  const next = normalizeHidden(records).filter((item) => item.slug !== rec.slug);
  next.push(rec);
  return next;
}

export function forgetHide(records, slug) {
  return normalizeHidden(records).filter((item) => item.slug !== slug);
}
