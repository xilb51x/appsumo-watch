// GET /api/events — recent change feed, newest first.

import { accessGate } from "./_shared/auth.mts";
import { errorResponse, json, parseQuery, requireGet, type QueryField } from "./_shared/http.mts";
import { ncbFromEnv, type TableSource } from "./_shared/ncb.mts";
import { EVENT_KINDS, cmpText, cmpTimeDesc, pageSlice, parseSlug, projectEvent, type Row } from "./_shared/shape.mts";

const FIELDS: readonly QueryField[] = [
  { name: "page", kind: "int", min: 1, max: 10000, default: 1 },
  { name: "limit", kind: "int", min: 1, max: 100, default: 50 },
  { name: "slug", kind: "string", max: 80 },
  { name: "kind", kind: "enum", values: EVENT_KINDS },
];

function newest(a: Row, b: Row): number {
  const diff = cmpTimeDesc(a.at, b.at);
  if (diff !== 0) {
    return diff;
  }
  const byRun = cmpText(b.run_id, a.run_id);
  if (byRun !== 0) {
    return byRun;
  }
  return cmpText(a.slug, b.slug);
}

export async function handleEvents(req: Request, source?: TableSource): Promise<Response> {
  const denied = accessGate(req);
  if (denied) return denied;
  try {
    const url = requireGet(req);
    const query = parseQuery(url, FIELDS);
    const slug = typeof query.slug === "string" ? parseSlug(query.slug) : undefined;
    const kind = typeof query.kind === "string" ? query.kind : undefined;
    const ncb = source ?? ncbFromEnv();
    const rows = (await ncb.readTable("events")).map(projectEvent).filter((row) => {
      if (slug != null && row.slug !== slug) {
        return false;
      }
      if (kind != null && row.kind !== kind) {
        return false;
      }
      return true;
    });
    rows.sort(newest);
    const page = query.page as number;
    const limit = query.limit as number;
    return json(200, { page, limit, total: rows.length, events: pageSlice(rows, page, limit) }, "read");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleEvents(req);
}

export const config = {
  path: "/api/events",
  method: "GET",
};
