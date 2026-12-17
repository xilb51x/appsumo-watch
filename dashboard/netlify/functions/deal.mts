// GET /api/deal/:slug: one deal, its latest v8.2 score, details (no v6 keys), prices and events.
// The v7 scores table is no longer read or returned.

import { errorResponse, json, requireGet } from "./_shared/http.mts";
import { ncbFromEnv, readFiltered, readV8, type TableSource } from "./_shared/ncb.mts";
import { cardSummaryFor, signatureSummaryFor, listedFeatures, lookupDisplayFacts, type ProductFactsTable } from "./_shared/product-facts.mts";
import { signedDeal } from "./_shared/hidden-store.mts";
import {
  cmpText,
  cmpTime,
  cmpTimeDesc,
  projectDeal,
  projectDetails,
  projectEvent,
  projectPrice,
  slugFromPath,
  type Row,
} from "./_shared/shape.mts";

function bySlug(rows: Row[], slug: string): Row[] {
  return rows.filter((row) => row.slug === slug);
}

function timeDesc(a: Row, b: Row, field: string): number {
  const diff = cmpTimeDesc(a[field], b[field]);
  if (diff !== 0) {
    return diff;
  }
  return cmpText(b.run_id, a.run_id);
}

function dropV6(row: Row): Row {
  const out: Row = {};
  for (const [key, value] of Object.entries(row)) {
    if (!key.startsWith("v6_")) {
      out[key] = value;
    }
  }
  return out;
}

export async function handleDeal(req: Request, source?: TableSource, slugParam?: string, facts?: ProductFactsTable): Promise<Response> {
  try {
    const url = requireGet(req);
    if (url.search !== "") {
      return json(400, { error: "Unknown query parameter" }, "none");
    }
    const slug = slugFromPath(url, slugParam);
    const ncb = source ?? ncbFromEnv();
    // One deal: ask NCB for just its rows (falls back to a full read if the filter is refused).
    const one = { slug };
    const [deals, details, prices, events, v8Read] = await Promise.all([
      readFiltered(ncb, "deals", one),
      readFiltered(ncb, "deal_details", one),
      readFiltered(ncb, "price_history", one, true),
      readFiltered(ncb, "events", one, true),
      readV8(ncb, one),
    ]);
    const dealRows = bySlug(deals.map(projectDeal), slug);
    if (dealRows.length === 0) {
      return json(404, { error: "Deal not found" }, "none");
    }
    const v8Rows = bySlug(v8Read.rows, slug).sort((a, b) => timeDesc(a, b, "scored_at"));
    const latestV8 = v8Rows.find((row) => row.is_latest === true) ?? v8Rows[0] ?? null;
    const detailRows = bySlug(details.map(projectDetails), slug).map(dropV6);
    const priceRows = bySlug(prices.map(projectPrice), slug).sort((a, b) => cmpTime(a.observed_at, b.observed_at));
    const eventRows = bySlug(events.map(projectEvent), slug).sort((a, b) => timeDesc(a, b, "at"));
    const listedOverview = typeof dealRows[0].overview === "string" ? dealRows[0].overview.trim() : "";
    const shown = lookupDisplayFacts(slug, facts);
    // A deal newer than the bundled facts still gets its overview from deals.overview (daily scan).
    const facts0 = shown ? shown : listedOverview ? { overview: listedOverview } : null;
    const listedTagline = typeof dealRows[0].tagline === "string" ? dealRows[0].tagline.trim() : "";
    // New deals are not in the bundled facts yet: AppSumo's own tagline still feeds "What it does".
    const product = facts0 && facts0.tagline ? facts0
      : listedTagline ? { ...(facts0 ?? {}), tagline: listedTagline }
      : facts0;
    const summary = cardSummaryFor(slug, dealRows[0], latestV8, facts);
    const signed = signedDeal(dealRows[0], latestV8 ?? {}, signatureSummaryFor(slug, dealRows[0], latestV8, facts), listedFeatures(slug, facts));
    return json(200, {
      deal: dealRows[0],
      latest_v8: latestV8,
      deal_details: detailRows[0] ?? null,
      price_history: priceRows,
      events: eventRows,
      card_summary: summary,
      feature_fp: signed.feature_fp,
      material_sig: signed.material_sig,
      ...(product ? { product } : {}),
    }, "read");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request, context?: { params?: Record<string, string> }): Promise<Response> {
  return handleDeal(req, undefined, context?.params?.slug);
}

export const config = {
  path: "/api/deal/:slug",
  method: "GET",
};
