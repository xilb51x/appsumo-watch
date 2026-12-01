// GET /api/deals — paginated deal list joined to the latest v7 score and, when NCB has it, the latest
// v8.1 score (scores_v8). If scores_v8 cannot be read the list still works on v7 alone.

import { errorResponse, json, parseQuery, requireGet, type QueryField } from "./_shared/http.mts";
import { ncbFromEnv, readV8, type TableSource } from "./_shared/ncb.mts";
import {
  DEAL_SORTS,
  OPPORTUNITIES,
  RUNTIME_MODELS,
  V8_VERDICTS,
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
  { name: "v8_verdict", kind: "enum", values: V8_VERDICTS },
  { name: "runtime", kind: "enum", values: RUNTIME_MODELS },
  { name: "stream", kind: "enum", values: OPPORTUNITIES },
  { name: "resale", kind: "bool" },
  { name: "delayed_unlock", kind: "bool" },
];

interface Listed {
  deal: Row;
  score: Row | null;
  v8: Row | null;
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

function v8Rank(v8: Row | null): number {
  const at = (V8_VERDICTS as readonly string[]).indexOf(typeof v8?.v8_verdict === "string" ? v8.v8_verdict : "");
  return at < 0 ? V8_VERDICTS.length : at;
}

function compareListed(a: Listed, b: Listed, sort: string, watch60: boolean, v8Default: boolean): number {
  const mode = sort || (watch60 ? "watch60" : v8Default ? "v8" : "score");
  let diff = 0;
  if (mode === "v8") {
    // v8.1 order: verdict (Buy, Test, Verify, Watch, Owned, Skip, none), then v8 score high to low.
    diff = v8Rank(a.v8) - v8Rank(b.v8) || cmpNum(a.v8?.v8_score, b.v8?.v8_score, "desc");
  } else if (mode === "score" || mode === "watch60" || mode === "score_asc") {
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
    const [dealRows, scoreRows, v8Read] = await Promise.all([
      ncb.readTable("deals"),
      ncb.readTable("scores"),
      readV8(ncb),
    ]);
    const latest = latestBySlug(scoreRows.map(projectScore));
    const latestV8 = latestBySlug(v8Read.rows);
    const listed: Listed[] = [];
    for (const deal of dealRows.map(projectDeal)) {
      if (typeof deal.slug !== "string") {
        continue;
      }
      const score = latest.get(deal.slug) ?? null;
      const v8 = latestV8.get(deal.slug) ?? null;
      if (typeof query.v8_verdict === "string" && v8?.v8_verdict !== query.v8_verdict) {
        continue;
      }
      if (typeof query.runtime === "string" && v8?.runtime_model !== query.runtime) {
        continue;
      }
      if (typeof query.stream === "string" && v8?.opportunity !== query.stream) {
        continue;
      }
      const hasResale = typeof v8?.best_resale_tier === "string" && v8.best_resale_tier.trim() !== "";
      if (typeof query.resale === "boolean" && hasResale !== query.resale) {
        continue;
      }
      if (typeof query.delayed_unlock === "boolean" && (v8?.delayed_unlock === true) !== query.delayed_unlock) {
        continue;
      }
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
      listed.push({ deal, score, v8 });
    }
    const sort = typeof query.sort === "string" ? query.sort : "";
    listed.sort((a, b) => compareListed(a, b, sort, watch60, v8Read.available));
    const page = query.page as number;
    const limit = query.limit as number;
    return json(200, {
      page,
      limit,
      total: listed.length,
      watch60,
      v8_available: v8Read.available,
      deals: pageSlice(listed, page, limit).map((item) => ({ ...item.deal, latest_score: item.score, latest_v8: item.v8 })),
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
