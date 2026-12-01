// GET /api/owned — owned_tools with the public column list only.

import { accessGate } from "./_shared/auth.mts";
import { errorResponse, json, parseQuery, requireGet, type QueryField } from "./_shared/http.mts";
import { ncbFromEnv, type TableSource } from "./_shared/ncb.mts";
import { FORBIDDEN_KEYS, OWNED_COLUMNS, cmpText, pageSlice, projectOwned } from "./_shared/shape.mts";

const FIELDS: readonly QueryField[] = [
  { name: "page", kind: "int", min: 1, max: 10000, default: 1 },
  { name: "limit", kind: "int", min: 1, max: 100, default: 100 },
];

export async function handleOwned(req: Request, source?: TableSource): Promise<Response> {
  const denied = accessGate(req);
  if (denied) return denied;
  try {
    const url = requireGet(req);
    const query = parseQuery(url, FIELDS);
    const ncb = source ?? ncbFromEnv();
    const tools = (await ncb.readTable("owned_tools")).map(projectOwned);
    for (const tool of tools) {
      for (const key of Object.keys(tool)) {
        if (FORBIDDEN_KEYS.has(key) || !(OWNED_COLUMNS as readonly string[]).includes(key)) {
          delete tool[key];
        }
      }
    }
    tools.sort((a, b) => cmpText(a.name, b.name) || cmpText(a.slug, b.slug));
    const page = query.page as number;
    const limit = query.limit as number;
    return json(200, { page, limit, total: tools.length, owned_tools: pageSlice(tools, page, limit) }, "read");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleOwned(req);
}

export const config = {
  path: "/api/owned",
  method: "GET",
};
