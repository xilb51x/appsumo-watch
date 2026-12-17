// Column allowlists and light coercion. Matches pipeline/schema/ncb-schema.md.
// Restricted owned_tools columns are never copied onto a response.

import { HttpError } from "./http.mts";

export const SLUG_RE = /^[a-z0-9-]{1,80}$/;

export const TABLES = [
  "deals",
  "deal_details",
  "scores",
  "price_history",
  "events",
  "owned_tools",
  "runs",
  "scores_v8",
] as const;

export type TableName = (typeof TABLES)[number];

export const VERDICTS = ["Buy", "Watch", "Skip"] as const;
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
] as const;
export const RUN_TRIGGERS = ["schedule", "dispatch", "investigate", "backfill"] as const;
export const DEAL_SORTS = ["v8", "score", "api", "price", "deadline", "name", "newest"] as const;
// v8.1 shadow scorer (scores_v8). Runtime is a label only; it never filters a deal out on its own (t878u).
export const V8_VERDICTS = ["Buy", "Test", "Watch", "Owned", "Skip"] as const;
export const RUNTIME_MODELS = ["cloud", "hybrid", "local_only", "browser_extension"] as const;
export const OPPORTUNITIES = [
  "marketplace",
  "rtm_ops",
  "faceless_social",
  "apps_courses_sites",
  "smb_outreach",
  "micro_saas_ai",
  "smb_whitelabel",
  "watch_widget_data",
] as const;

export const FORBIDDEN_KEYS = new Set(["codes", "auth", "sign_in_methods", "access_notes"]);

const EMAIL_RE = /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|<proxied-alias-redacted>/g;

export type Row = Record<string, unknown>;

export function isTable(name: string): name is TableName {
  return (TABLES as readonly string[]).includes(name);
}

export function scrubText(value: string): string {
  return value.replace(EMAIL_RE, "[redacted]");
}

export function asNumber(value: unknown): number | null {
  if (typeof value === "number" && Number.isFinite(value)) {
    return value;
  }
  if (typeof value === "boolean" || value == null) {
    return null;
  }
  if (typeof value === "string" && value.trim() !== "") {
    const n = Number(value);
    if (Number.isFinite(n)) {
      return n;
    }
  }
  return null;
}

export function asInt(value: unknown): number | null {
  const n = asNumber(value);
  if (n == null) {
    return null;
  }
  return Math.round(n);
}

export function asBool(value: unknown): boolean | null {
  if (typeof value === "boolean") {
    return value;
  }
  if (typeof value === "number") {
    if (value === 1) {
      return true;
    }
    if (value === 0) {
      return false;
    }
    return null;
  }
  if (typeof value === "string") {
    const text = value.trim().toLowerCase();
    if (text === "true" || text === "1" || text === "yes") {
      return true;
    }
    if (text === "false" || text === "0" || text === "no") {
      return false;
    }
  }
  return null;
}

export function asText(value: unknown): string | null {
  if (value == null) {
    return null;
  }
  if (typeof value === "string") {
    return scrubText(value);
  }
  if (typeof value === "number" || typeof value === "boolean") {
    return scrubText(String(value));
  }
  return null;
}

const DEAL_NUM = new Set(["price", "original_price", "plus_price", "average_rating"]);
const DEAL_INT = new Set(["refundable_days", "review_count"]);
const DEAL_BOOL = new Set(["is_labs", "has_ended", "is_ending_soon"]);

export const DEAL_COLUMNS = [
  "slug",
  "name",
  "url",
  "listing_type",
  "category",
  "theme",
  "price",
  "original_price",
  "plus_price",
  "refundable_days",
  "average_rating",
  "review_count",
  "deal_status",
  "browse_status",
  "is_labs",
  "has_ended",
  "is_ending_soon",
  "deadline_et",
  "deadline_iso",
  "first_seen_at",
  "last_seen_at",
  "last_fetched_at",
  "source",
  "vendor_url",
  "raw_sha256",
  "tagline",
  "overview",
] as const;

export const DETAIL_COLUMNS = [
  "slug",
  "top_reviews_json",
  "reviews_summary",
  "qa_red_flags_json",
  "faq_count",
  "v6_why",
  "v6_missing_piece",
  "v6_argue_against",
  "v6_refund_or_cancel",
  "v6_first_scored",
  "v6_last_scored",
  "qa_answers_json",
] as const;

const SCORE_INT = new Set(["rank_v7", "rank_v6", "rank_move", "appsumo_reviews"]);
const SCORE_NUM = new Set([
  "plus_price",
  "v7_score",
  "v6_score",
  "H90_0_90d",
  "H12_6_12mo",
  "H36_2_3y",
  "ROUTE",
  "PRODUCE",
  "GAP",
  "PASSIVE",
  "PROOF",
  "RISK",
  "BREADTH",
  "cbdo_potential",
  "appsumo_rating",
]);

export const SCORE_COLUMNS = [
  "rank_v7",
  "rank_v6",
  "rank_move",
  "slug",
  "name",
  "url",
  "plus_price",
  "v7_verdict",
  "v7_score",
  "v7_grade",
  "verdict_basis",
  "v6_verdict",
  "v6_score",
  "H90_0_90d",
  "H12_6_12mo",
  "H36_2_3y",
  "ROUTE",
  "PRODUCE",
  "GAP",
  "PASSIVE",
  "PROOF",
  "RISK",
  "BREADTH",
  "cbdo_potential",
  "route",
  "theme",
  "theme_confidence",
  "asset_classes",
  "appsumo_reviews",
  "appsumo_rating",
  "listing_type",
  "budget_fit",
  "runtime_note",
  "bots_that_gain",
  "side_hustle_angle",
  "owned_in_theme",
  "deadline_et",
  "run_id",
  "scored_at",
  "model",
  "is_latest",
  "score_sha",
] as const;

export const PRICE_COLUMNS = ["slug", "observed_at", "price", "plus_price", "original_price", "run_id"] as const;
const PRICE_NUM = new Set(["price", "plus_price", "original_price"]);

export const EVENT_COLUMNS = ["slug", "at", "kind", "field", "old_value", "new_value", "run_id", "note"] as const;

export const OWNED_COLUMNS = [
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
] as const;

export const RUN_COLUMNS = [
  "run_id",
  "workflow",
  "run_trigger",
  "started_at",
  "finished_at",
  "ok",
  "new_count",
  "changed_count",
  "rc_json",
  "artifact_url",
] as const;

function coerce(column: string, value: unknown, ints: Set<string>, nums: Set<string>, bools: Set<string>): unknown {
  if (ints.has(column)) {
    return asInt(value);
  }
  if (nums.has(column)) {
    return asNumber(value);
  }
  if (bools.has(column)) {
    return asBool(value);
  }
  return asText(value);
}

export function project(row: Row, columns: readonly string[], ints: Set<string>, nums: Set<string>, bools: Set<string>): Row {
  const out: Row = {};
  for (const column of columns) {
    if (FORBIDDEN_KEYS.has(column)) {
      continue;
    }
    out[column] = coerce(column, row[column], ints, nums, bools);
  }
  return out;
}

export const SCORE_V8_COLUMNS = [
  "slug",
  "run_id",
  "name",
  "v8_verdict",
  "v8_score",
  "confidence",
  "why",
  "primary_function",
  "tag_source",
  "functions",
  "owned_overlap_primary",
  "potential_streams",
  "top_stream",
  "opportunity",
  "rtm_fit",
  "runtime_model",
  "credit_model",
  "delayed_unlock",
  "entry_tier",
  "best_value_tier",
  "minimum_viable_tier",
  "best_own_use_tier",
  "best_resale_tier",
  "resale_signal",
  "h90",
  "h12",
  "h36",
  "route_score",
  "gap",
  "potential",
  "produce",
  "passive",
  "econ",
  "proof",
  "risk",
  "breadth",
  "reviews",
  "rating",
  "deadline_et",
  "scored_at",
  "model",
  "is_latest",
  // v8.2 API lens (SPEC-v8.2 section 6). api_status has five values and never "unknown".
  "api_status",
  "api_score",
  "api_score_100",
  "api_unlock_tier",
  "api_tier_price",
  "api_note",
  "api_source",
  "api_verified_at",
  "api_ltd_access",
  "api_basis",
  "api_verify_state",
  "route_gate",
  "verdict_pre_owned",
  "scoring_version",
] as const;
export const MODEL = "v8.2";
export const API_STATUSES = ["api_and_mcp", "api", "mcp", "webhook_only", "no_api"] as const;
export const API_STATUS_FILTERS = ["any_api", ...API_STATUSES] as const;
const V8_NUM = new Set([
  "api_score",
  "api_tier_price",
  "route_gate",
  "v8_score",
  "h90",
  "h12",
  "h36",
  "route_score",
  "gap",
  "potential",
  "produce",
  "passive",
  "econ",
  "proof",
  "risk",
  "breadth",
  "rating",
]);
const V8_BOOL = new Set(["rtm_fit", "delayed_unlock", "is_latest"]);

export function projectScoreV8(row: Row): Row {
  const out = project(row, SCORE_V8_COLUMNS, new Set(["reviews", "api_score_100"]), V8_NUM, V8_BOOL);
  if (typeof out.api_verified_at === "string") {
    out.api_verified_at = out.api_verified_at.slice(0, 10);
  }
  return out;
}

/** A v8.2 row the dashboard may list: model v8.2, verified API check, one of the five statuses. */
export function isListableV8(v8: Row | null | undefined): boolean {
  return v8 != null && v8.model === MODEL && v8.api_verify_state === "verified"
    && typeof v8.api_status === "string" && (API_STATUSES as readonly string[]).includes(v8.api_status);
}

/** "7 Codes $221.13" -> 221.13 (own-use price for sort=price until a numeric column exists). */
export function tierPrice(value: unknown): number | null {
  if (typeof value !== "string") {
    return null;
  }
  const match = /\$([\d,]+(?:\.\d{1,2})?)\s*$/.exec(value.trim());
  if (!match) {
    return null;
  }
  const n = Number(match[1].replace(/,/g, ""));
  return Number.isFinite(n) ? n : null;
}

export function projectDeal(row: Row): Row {
  return project(row, DEAL_COLUMNS, DEAL_INT, DEAL_NUM, DEAL_BOOL);
}

export function projectDetails(row: Row): Row {
  return project(row, DETAIL_COLUMNS, new Set(["faq_count"]), new Set(), new Set());
}

export function projectScore(row: Row): Row {
  return project(row, SCORE_COLUMNS, SCORE_INT, SCORE_NUM, new Set(["is_latest"]));
}

export function projectPrice(row: Row): Row {
  return project(row, PRICE_COLUMNS, new Set(), PRICE_NUM, new Set());
}

export function projectEvent(row: Row): Row {
  return project(row, EVENT_COLUMNS, new Set(), new Set(), new Set());
}

export function projectOwned(row: Row): Row {
  return project(row, OWNED_COLUMNS, new Set(["codes_count"]), new Set(["usefulness_rerated"]), new Set());
}

export function projectRun(row: Row): Row {
  return project(row, RUN_COLUMNS, new Set(["new_count", "changed_count"]), new Set(), new Set(["ok"]));
}

export function parseSlug(raw: string | undefined): string {
  if (raw == null || !SLUG_RE.test(raw)) {
    throw new HttpError(400, "Invalid slug");
  }
  return raw;
}

export function slugFromPath(url: URL, param: string | undefined): string {
  if (param != null && param !== "") {
    return parseSlug(param);
  }
  const parts = url.pathname.split("/").filter((part) => part.length > 0);
  return parseSlug(parts.length > 0 ? parts[parts.length - 1] : undefined);
}

export function cmpText(a: unknown, b: unknown): number {
  const x = (typeof a === "string" ? a : "").toLowerCase();
  const y = (typeof b === "string" ? b : "").toLowerCase();
  if (x < y) {
    return -1;
  }
  if (x > y) {
    return 1;
  }
  return 0;
}

/** Nulls sort last in both directions. */
export function cmpNum(a: unknown, b: unknown, dir: "asc" | "desc"): number {
  const x = typeof a === "number" ? a : null;
  const y = typeof b === "number" ? b : null;
  if (x == null && y == null) {
    return 0;
  }
  if (x == null) {
    return 1;
  }
  if (y == null) {
    return -1;
  }
  const delta = x - y;
  if (delta === 0) {
    return 0;
  }
  return dir === "asc" ? (delta < 0 ? -1 : 1) : delta < 0 ? 1 : -1;
}

/** ISO text ascending. Nulls last. */
export function cmpTime(a: unknown, b: unknown): number {
  const x = typeof a === "string" && a !== "" ? a : null;
  const y = typeof b === "string" && b !== "" ? b : null;
  if (x == null && y == null) {
    return 0;
  }
  if (x == null) {
    return 1;
  }
  if (y == null) {
    return -1;
  }
  return cmpText(x, y);
}

/**
 * Comparable UTC timestamp for "newest product".
 * `first_seen_at` is the date the crawler first saw the deal (seen.json `first_seen`).
 * The product page also has `dates.start_date`, but that launch instant is not a deals column,
 * so it cannot be sorted until it is stored. Missing or unparseable values sort last.
 */
export function newestKey(value: unknown): string | null {
  if (typeof value !== "string") {
    return null;
  }
  const raw = value.trim();
  if (raw === "") {
    return null;
  }
  if (/^\d{4}-\d{2}-\d{2}$/.test(raw)) {
    return raw + "T00:00:00Z";
  }
  const ms = Date.parse(raw);
  if (Number.isNaN(ms)) {
    return null;
  }
  return new Date(ms).toISOString().replace(/\.\d{3}Z$/, "Z");
}

/** ISO text descending. Nulls last. */
export function cmpTimeDesc(a: unknown, b: unknown): number {
  const x = typeof a === "string" && a !== "" ? a : null;
  const y = typeof b === "string" && b !== "" ? b : null;
  if (x == null && y == null) {
    return 0;
  }
  if (x == null) {
    return 1;
  }
  if (y == null) {
    return -1;
  }
  if (x > y) {
    return -1;
  }
  if (x < y) {
    return 1;
  }
  return 0;
}

export function pageSlice<T>(rows: readonly T[], page: number, limit: number): T[] {
  const start = (page - 1) * limit;
  return rows.slice(start, start + limit);
}
