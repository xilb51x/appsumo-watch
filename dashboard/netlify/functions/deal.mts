// GET /api/deal/:slug — one deal, its scores, details, prices and events.

import { errorResponse, json, requireGet } from "./_shared/http.mts";
import { ncbFromEnv, readV8, type TableSource } from "./_shared/ncb.mts";
import {
  cmpText,
  cmpTime,
  cmpTimeDesc,
  projectDeal,
  projectDetails,
  projectEvent,
  projectPrice,
  projectScore,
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

export async function handleDeal(req: Request, source?: TableSource, slugParam?: string): Promise<Response> {
  try {
    const url = requireGet(req);
    if (url.search !== "") {
      return json(400, { error: "Unknown query parameter" }, "none");
    }
    const slug = slugFromPath(url, slugParam);
    const ncb = source ?? ncbFromEnv();
    const [deals, scores, details, prices, events, v8Read] = await Promise.all([
      ncb.readTable("deals"),
      ncb.readTable("scores"),
      ncb.readTable("deal_details"),
      ncb.readTable("price_history"),
      ncb.readTable("events"),
      readV8(ncb),
    ]);
    const dealRows = bySlug(deals.map(projectDeal), slug);
    if (dealRows.length === 0) {
      return json(404, { error: "Deal not found" }, "none");
    }
    const scoreRows = bySlug(scores.map(projectScore), slug).sort((a, b) => timeDesc(a, b, "scored_at"));
    const latest = scoreRows.find((row) => row.is_latest === true) ?? scoreRows[0] ?? null;
    const v8Rows = bySlug(v8Read.rows, slug).sort((a, b) => timeDesc(a, b, "scored_at"));
    const latestV8 = v8Rows.find((row) => row.is_latest === true) ?? v8Rows[0] ?? null;
    const detailRows = bySlug(details.map(projectDetails), slug);
    const priceRows = bySlug(prices.map(projectPrice), slug).sort((a, b) => cmpTime(a.observed_at, b.observed_at));
    const eventRows = bySlug(events.map(projectEvent), slug).sort((a, b) => timeDesc(a, b, "at"));
    return json(200, {
      deal: dealRows[0],
      latest_score: latest,
      scores: scoreRows,
      latest_v8: latestV8,
      deal_details: detailRows[0] ?? null,
      price_history: priceRows,
      events: eventRows,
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
