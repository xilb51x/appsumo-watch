// GET /api/deals — paginated deal list joined to the latest v7 score.

import { accessGate } from "./_shared/auth.mts";
import { errorResponse, json, parseQuery, requireGet, type QueryField } from "./_shared/http.mts";
import { ncbFromEnv, type TableSource } from "./_shared/ncb.mts";
import {
  DEAL_SORTS,
  VERDICTS,
  cmpNum,
  cmpText,
  cmpTime,
  pageSlice,
  projectDeal,
  projectScore,
  type Row,
} from "./_shared/shape.mts";

const FIELDS: readonly QueryField[] = [
  { name: "page", kind: "int", min: 1, max: 10000, default: 1 },
  { name: "limit", kind: "int", min: 1, max: 100, default: 50 },
  { name: "verdict", kind: "enum", values: VERDICTS },
  { name: "min_score", kind: "string", max: 8 },
  { name: "status", kind: "enum", values: ["current", "gone"] },
  { name: "gone", kind: "bool" },
  { name: "search", kind: "string", max: 80 },
  { name: "sort", kind: "enum", values: DEAL_SORTS },
  { name: "watch60", kind: "bool" },
];

interface Listed {
  deal: Row;
  score: Row | null;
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

function minScoreOf(raw: string | undefined, watch60: boolean): number | null {
  if (raw == null) {
    return watch60 ? 60 : null;
  }
  if (!/^(?:0|[1-9][0-9]?)(?:\.[0-9]{1,2})?$|^100(?:\.0{1,2})?$/.test(raw)) {
    return Number.NaN;
  }
  const n = Number(raw);
  if (n < 0 || n > 100) {
    return Number.NaN;
  }
  return watch60 ? Math.max(60, n) : n;
}

function compareListed(a: Listed, b: Listed, sort: string, watch60: boolean): number {
  const mode = sort || (watch60 ? "watch60" : "score");
  let diff = 0;
  if (mode === "score" || mode === "watch60" || mode === "score_asc") {
    diff = cmpNum(a.score?.v7_score, b.score?.v7_score, mode === "score_asc" ? "asc" : "desc");
  } else if (mode === "deadline") {
    diff = cmpTime(a.deal.deadline_iso, b.deal.deadline_iso);
  } else if (mode === "name") {
    diff = cmpText(a.deal.name, b.deal.name);
  } else if (mode === "rank") {
    diff = cmpNum(a.score?.rank_v7, b.score?.rank_v7, "asc");
  }
  if (diff !== 0) {
    return diff;
  }
  if (mode === "watch60") {
    const byDeadline = cmpTime(a.deal.deadline_iso, b.deal.deadline_iso);
    if (byDeadline !== 0) {
      return byDeadline;
    }
  }
  return cmpText(a.deal.slug, b.deal.slug);
}

export async function handleDeals(req: Request, source?: TableSource): Promise<Response> {
  const denied = accessGate(req);
  if (denied) return denied;
  try {
    const url = requireGet(req);
    const query = parseQuery(url, FIELDS);
    const watch60 = query.watch60 === true;
    if (watch60 && query.verdict != null && query.verdict !== "Watch") {
      return json(400, { error: "Invalid query parameter: verdict" }, "none");
    }
    const minScore = minScoreOf(typeof query.min_score === "string" ? query.min_score : undefined, watch60);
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
    const search = typeof query.search === "string" ? query.search.toLowerCase() : "";
    const ncb = source ?? ncbFromEnv();
    const [dealRows, scoreRows] = await Promise.all([ncb.readTable("deals"), ncb.readTable("scores")]);
    const latest = latestBySlug(scoreRows.map(projectScore));
    const listed: Listed[] = [];
    for (const deal of dealRows.map(projectDeal)) {
      if (typeof deal.slug !== "string") {
        continue;
      }
      const score = latest.get(deal.slug) ?? null;
      const verdict = typeof score?.v7_verdict === "string" ? score.v7_verdict : "";
      if (watch60 && verdict !== "Watch") {
        continue;
      }
      if (typeof query.verdict === "string" && verdict !== query.verdict) {
        continue;
      }
      if (minScore != null) {
        const scoreValue = typeof score?.v7_score === "number" ? score.v7_score : null;
        if (scoreValue == null || scoreValue < minScore) {
          continue;
        }
      }
      if (status != null && deal.browse_status !== status) {
        continue;
      }
      if (search) {
        const name = typeof deal.name === "string" ? deal.name.toLowerCase() : "";
        const slug = deal.slug.toLowerCase();
        if (!name.includes(search) && !slug.includes(search)) {
          continue;
        }
      }
      listed.push({ deal, score });
    }
    const sort = typeof query.sort === "string" ? query.sort : "";
    listed.sort((a, b) => compareListed(a, b, sort, watch60));
    const page = query.page as number;
    const limit = query.limit as number;
    return json(200, {
      page,
      limit,
      total: listed.length,
      watch60,
      deals: pageSlice(listed, page, limit).map((item) => ({ ...item.deal, latest_score: item.score })),
    }, "read");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleDeals(req);
}

export const config = {
  path: "/api/deals",
  method: "GET",
};
