// GET /api/deals: paginated deal list joined to the latest v8.2 score (scores_v8).
// Only v8.2 rows with a verified API check are listed (api_status is one of five values, never
// "unknown"); pending and older-model rows are returned only as the facets.api_pending count.
// The v7 scores table is no longer read or attached (about 32% of the old payload).

import { errorResponse, json, parseQuery, requireGet, type QueryField } from "./_shared/http.mts";
import { ncbFromEnv, readV8, type TableSource } from "./_shared/ncb.mts";
import { cardBestFor, cardDetailFor, cardSummaryFor, lookupProductFacts, realTaglineFor, signatureSummaryFor, listedFeatures, type ProductFactsTable } from "./_shared/product-facts.mts";
import { openHiddenStore, reconcileHidden, signedDeal, type HiddenStore } from "./_shared/hidden-store.mts";
import {
  API_STATUS_FILTERS,
  DEAL_SORTS,
  MODEL,
  OPPORTUNITIES,
  RUNTIME_MODELS,
  V8_VERDICTS,
  cmpNum,
  cmpText,
  cmpTime,
  cmpTimeDesc,
  isListableV8,
  newestKey,
  pageSlice,
  projectDeal,
  tierPrice,
  type Row,
} from "./_shared/shape.mts";

const FIELDS: readonly QueryField[] = [
  { name: "page", kind: "int", min: 1, max: 10000, default: 1 },
  { name: "limit", kind: "int", min: 1, max: 100, default: 48 },
  { name: "min_score", kind: "string", max: 8 },
  { name: "status", kind: "enum", values: ["current", "gone"] },
  { name: "gone", kind: "bool" },
  { name: "search", kind: "string", max: 80 },
  { name: "sort", kind: "enum", values: DEAL_SORTS },
  { name: "hidden", kind: "enum", values: ["only"] },
  { name: "v8_verdict", kind: "enum", values: V8_VERDICTS },
  { name: "runtime", kind: "enum", values: RUNTIME_MODELS },
  { name: "stream", kind: "enum", values: OPPORTUNITIES },
  { name: "resale", kind: "bool" },
  { name: "delayed_unlock", kind: "bool" },
  { name: "api_status", kind: "enum", values: API_STATUS_FILTERS },
  { name: "api_verify_state", kind: "enum", values: ["verified", "pending"] },
  // Old links (v7): accepted and ignored so they never error.
  { name: "verdict", kind: "string", max: 10 },
  { name: "watch60", kind: "string", max: 5 },
];

interface Listed {
  deal: Row;
  v8: Row;
  card_summary: string;
  card_detail: string;
  best_for: string[];
  feature_fp: string;
  material_sig: string;
}

function latestBySlug(scores: Row[]): Map<string, Row> {
  const best = new Map<string, Row>();
  for (const score of scores) {
    if (score.is_latest !== true || typeof score.slug !== "string") {
      continue;
    }
    const prev = best.get(score.slug);
    const nextAt = typeof score.scored_at === "string" ? score.scored_at : "";
    const prevAt = typeof prev?.scored_at === "string" ? prev.scored_at : "";
    if (prev == null || (nextAt !== "" && (prevAt === "" || nextAt > prevAt))) {
      best.set(score.slug, score);
    }
  }
  return best;
}

function minScoreOf(raw: string | undefined): number | null {
  if (raw == null) {
    return null;
  }
  if (!/^(?:0|[1-9][0-9]?)(?:\.[0-9]{1,2})?$|^100(?:\.0{1,2})?$/.test(raw)) {
    return Number.NaN;
  }
  return Number(raw);
}

function v8Rank(v8: Row): number {
  const at = (V8_VERDICTS as readonly string[]).indexOf(typeof v8.v8_verdict === "string" ? v8.v8_verdict : "");
  return at < 0 ? V8_VERDICTS.length : at;
}

function compareListed(a: Listed, b: Listed, sort: string): number {
  const mode = sort || "newest"; // James Dec 16 2026: newest first by default
  let diff = 0;
  if (mode === "v8") {
    diff = v8Rank(a.v8) - v8Rank(b.v8) || cmpNum(a.v8.v8_score, b.v8.v8_score, "desc");
  } else if (mode === "score") {
    diff = cmpNum(a.v8.v8_score, b.v8.v8_score, "desc");
  } else if (mode === "api") {
    diff = cmpNum(a.v8.api_score, b.v8.api_score, "desc") || cmpNum(a.v8.v8_score, b.v8.v8_score, "desc");
  } else if (mode === "price") {
    diff = cmpNum(tierPrice(a.v8.best_own_use_tier), tierPrice(b.v8.best_own_use_tier), "asc");
  } else if (mode === "deadline") {
    diff = cmpTime(a.deal.deadline_iso, b.deal.deadline_iso);
  } else if (mode === "name") {
    diff = cmpText(a.deal.name, b.deal.name);
  } else if (mode === "newest") {
    diff = cmpTimeDesc(newestKey(a.deal.first_seen_at), newestKey(b.deal.first_seen_at));
  }
  if (diff !== 0) {
    return diff;
  }
  return cmpText(a.deal.slug, b.deal.slug);
}

function apiMatches(filter: string, status: unknown): boolean {
  if (filter === "any_api") {
    return status === "api_and_mcp" || status === "api" || status === "mcp" || status === "webhook_only";
  }
  return status === filter;
}

function bump(map: Record<string, number>, key: unknown): void {
  const k = typeof key === "string" && key !== "" ? key : "none";
  map[k] = (map[k] ?? 0) + 1;
}

function present(deal: Row, v8: Row, facts?: ProductFactsTable): Listed {
  const slug = typeof deal.slug === "string" ? deal.slug : "";
  let card_summary = cardSummaryFor(slug, deal, v8, facts);
  let card_detail = cardDetailFor(slug, deal, typeof deal.tagline === "string" && deal.tagline.trim() ? deal.tagline : card_summary, facts);
  // No AppSumo one-liner and no overview in the signed facts: the summary is the generic
  // "X is a tool for ..." fallback, so lead with the real overview sentence instead.
  const signedOverview = lookupProductFacts(slug, facts)?.overview;
  if (card_detail && !realTaglineFor(slug, deal, facts) && !signedOverview) {
    card_summary = card_detail;
    card_detail = "";
  }
  const best_for = cardBestFor(slug, facts);
  const signed = signedDeal(deal, v8, signatureSummaryFor(slug, deal, v8, facts), listedFeatures(slug, facts));
  return {
    deal,
    v8,
    card_summary,
    card_detail,
    best_for,
    feature_fp: typeof signed.feature_fp === "string" ? signed.feature_fp : "",
    material_sig: typeof signed.material_sig === "string" ? signed.material_sig : "",
  };
}

export async function handleDeals(req: Request, source?: TableSource, facts?: ProductFactsTable, hiddenStore?: HiddenStore | null): Promise<Response> {
  try {
    const url = requireGet(req);
    const query = parseQuery(url, FIELDS);
    const minScore = minScoreOf(typeof query.min_score === "string" ? query.min_score : undefined);
    if (minScore != null && Number.isNaN(minScore)) {
      return json(400, { error: "Invalid query parameter: min_score" }, "none");
    }
    let status = typeof query.status === "string" ? query.status : undefined;
    if (query.gone === true) {
      if (status != null && status !== "gone") {
        return json(400, { error: "Invalid query parameter: gone" }, "none");
      }
      status = "gone";
    } else if (query.gone === false) {
      if (status != null && status !== "current") {
        return json(400, { error: "Invalid query parameter: gone" }, "none");
      }
      status = "current";
    }
    const wantState = query.api_verify_state === "pending" ? "pending" : "verified";
    const search = typeof query.search === "string" ? query.search.toLowerCase() : "";
    const ncb = source ?? ncbFromEnv();
    const [dealRows, v8Read] = await Promise.all([ncb.readTable("deals"), readV8(ncb)]);
    const latestV8 = latestBySlug(v8Read.rows);
    const listed: Listed[] = [];
    const signable: Row[] = [];
    const facets = { v8_verdict: {} as Record<string, number>, api_status: {} as Record<string, number>,
      runtime: {} as Record<string, number>, api_pending: 0 };
    for (const deal of dealRows.map(projectDeal)) {
      if (typeof deal.slug !== "string") {
        continue;
      }
      const v8 = latestV8.get(deal.slug) ?? null;
      if (v8 == null) {
        continue;
      }
      const listable = isListableV8(v8);
      const item = present(deal, v8, facts);
      if (listable) {
        signable.push({ ...item.deal, latest_v8: item.v8, card_summary: item.card_summary, feature_fp: item.feature_fp, material_sig: item.material_sig });
      }
      if (status != null && deal.browse_status !== status) {
        continue;
      }
      if (search) {
        const name = typeof deal.name === "string" ? deal.name.toLowerCase() : "";
        if (!name.includes(search) && !deal.slug.toLowerCase().includes(search)) {
          continue;
        }
      }
      if (!listable) {
        facets.api_pending += 1;
      }
      if (wantState === "verified" ? !listable : (v8.model !== MODEL || v8.api_verify_state !== "pending")) {
        continue;
      }
      if (typeof query.runtime === "string" && v8.runtime_model !== query.runtime) {
        continue;
      }
      if (typeof query.stream === "string" && v8.opportunity !== query.stream) {
        continue;
      }
      const hasResale = typeof v8.best_resale_tier === "string" && v8.best_resale_tier.trim() !== "";
      if (typeof query.resale === "boolean" && hasResale !== query.resale) {
        continue;
      }
      if (typeof query.delayed_unlock === "boolean" && (v8.delayed_unlock === true) !== query.delayed_unlock) {
        continue;
      }
      if (minScore != null) {
        const value = typeof v8.v8_score === "number" ? v8.v8_score : null;
        if (value == null || value < minScore) {
          continue;
        }
      }
      if (typeof query.api_status === "string" && !apiMatches(query.api_status, v8.api_status)) {
        continue;
      }
      bump(facets.v8_verdict, v8.v8_verdict);
      bump(facets.api_status, v8.api_status);
      bump(facets.runtime, v8.runtime_model);
      if (typeof query.v8_verdict === "string" && v8.v8_verdict !== query.v8_verdict) {
        continue;
      }
      listed.push(item);
    }
    let hiddenRecords: { slug: string }[] = [];
    let hiddenAvailable = false;
    if (hiddenStore) {
      try {
        const current = await hiddenStore.read();
        const reconciled = reconcileHidden(current, signable);
        if (reconciled.dropped.length > 0) {
          try {
            await hiddenStore.write(reconciled.kept);
          } catch {
            // The response still uses the reconciled list. The next poll retries the write.
          }
        }
        hiddenRecords = reconciled.kept;
        hiddenAvailable = true;
      } catch {
        hiddenAvailable = false;
      }
    }
    const hiddenSlugs = new Set(hiddenRecords.map((rec) => rec.slug));
    const wantHidden = query.hidden === "only";
    const visible = listed.filter((item) => {
      if (!hiddenAvailable) {
        return true;
      }
      const isHidden = typeof item.deal.slug === "string" && hiddenSlugs.has(item.deal.slug);
      return wantHidden ? isHidden : !isHidden;
    });
    const sort = typeof query.sort === "string" ? query.sort : "";
    visible.sort((a, b) => compareListed(a, b, sort));
    const page = query.page as number;
    const limit = query.limit as number;
    const liveHidden = hiddenRecords.filter((rec) => signable.some((row) => row.slug === rec.slug)).length;
    return json(200, {
      page,
      limit,
      total: visible.length,
      model: MODEL,
      v8_available: v8Read.available,
      hidden_available: hiddenAvailable,
      hidden_count: liveHidden,
      facets,
      deals: pageSlice(visible, page, limit).map((item) => ({
        ...item.deal,
        overview: undefined, // long text; the card gets card_detail instead
        latest_v8: item.v8,
        card_summary: item.card_summary,
        card_detail: item.card_detail,
        best_for: item.best_for,
        feature_fp: item.feature_fp,
        material_sig: item.material_sig,
      })),
    }, hiddenAvailable ? "none" : "read");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleDeals(req, undefined, undefined, await openHiddenStore());
}

export const config = {
  path: "/api/deals",
  method: "GET",
};
