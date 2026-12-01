// GET /api/runs — recent pipeline runs. The trigger column is run_trigger.

import { accessGate } from "./_shared/auth.mts";
import { errorResponse, json, parseQuery, requireGet, type QueryField } from "./_shared/http.mts";
import { ncbFromEnv, type TableSource } from "./_shared/ncb.mts";
import { RUN_COLUMNS, RUN_TRIGGERS, cmpText, cmpTimeDesc, pageSlice, projectRun, type Row } from "./_shared/shape.mts";

const FIELDS: readonly QueryField[] = [
  { name: "page", kind: "int", min: 1, max: 10000, default: 1 },
  { name: "limit", kind: "int", min: 1, max: 100, default: 50 },
  { name: "run_trigger", kind: "enum", values: RUN_TRIGGERS },
];

function recent(a: Row, b: Row): number {
  const byFinish = cmpTimeDesc(a.finished_at, b.finished_at);
  if (byFinish !== 0) {
    return byFinish;
  }
  const byStart = cmpTimeDesc(a.started_at, b.started_at);
  if (byStart !== 0) {
    return byStart;
  }
  return cmpText(b.run_id, a.run_id);
}

export async function handleRuns(req: Request, source?: TableSource): Promise<Response> {
  const denied = accessGate(req);
  if (denied) return denied;
  try {
    const url = requireGet(req);
    const query = parseQuery(url, FIELDS);
    const trigger = typeof query.run_trigger === "string" ? query.run_trigger : undefined;
    const ncb = source ?? ncbFromEnv();
    const runs = (await ncb.readTable("runs")).map((row) => {
      const projected = projectRun(row);
      for (const key of Object.keys(projected)) {
        if (!(RUN_COLUMNS as readonly string[]).includes(key)) {
          delete projected[key];
        }
      }
      return projected;
    }).filter((row) => trigger == null || row.run_trigger === trigger);
    runs.sort(recent);
    const page = query.page as number;
    const limit = query.limit as number;
    return json(200, { page, limit, total: runs.length, runs: pageSlice(runs, page, limit) }, "read");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleRuns(req);
}

export const config = {
  path: "/api/runs",
  method: "GET",
};
