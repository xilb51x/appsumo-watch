// GET/POST /api/hidden
// One shared hide list for the dashboard operator. POST {slug, action:"hide"|"unhide"}
// or {slugs:[...], action} to hide or unhide up to MAX_BATCH deals in one request.
// The signature is computed here from the current deal so the client cannot store a stale one.
// Cache-Control is no-store. A missing Blobs store returns 503 and the browser keeps its own copy.

import { HttpError, errorResponse, json } from "./_shared/http.mts";
import { openHiddenStore, signedDeal, type HiddenStore } from "./_shared/hidden-store.mts";
import { ncbFromEnv, readV8, type TableSource } from "./_shared/ncb.mts";
import { listedFeatures, signatureSummaryFor, type ProductFactsTable } from "./_shared/product-facts.mts";
import { SLUG_RE, projectDeal, type Row } from "./_shared/shape.mts";
import { forgetHide, rememberHide } from "../../public/hidden-state.js";

const MAX_BATCH = 100;
const MAX_BODY = 200 + MAX_BATCH * 90;

function methodNotAllowed(): Response {
  const res = json(405, { error: "Method not allowed" }, "none");
  res.headers.set("Allow", "GET, POST");
  return res;
}

async function readBody(req: Request): Promise<Record<string, unknown>> {
  const text = await req.text();
  if (text.length > MAX_BODY) {
    throw new HttpError(400, "Invalid body");
  }
  try {
    const parsed = JSON.parse(text) as unknown;
    if (parsed == null || typeof parsed !== "object" || Array.isArray(parsed)) {
      throw new HttpError(400, "Invalid body");
    }
    return parsed as Record<string, unknown>;
  } catch (err) {
    if (err instanceof HttpError) {
      throw err;
    }
    throw new HttpError(400, "Invalid body");
  }
}

function payload(records: { slug: string; signature: string; hidden_at: string }[]) {
  return { hidden: records, hidden_count: records.length };
}

/** Current signatures for the given slugs, from one read of deals and scores_v8. */
async function signaturesFor(slugs: string[], source: TableSource, facts?: ProductFactsTable): Promise<Map<string, string>> {
  const [dealRows, v8Read] = await Promise.all([source.readTable("deals"), readV8(source)]);
  const want = new Set(slugs);
  const deals = new Map<string, Row>();
  for (const row of dealRows.map(projectDeal)) {
    if (typeof row.slug === "string" && want.has(row.slug)) deals.set(row.slug, row);
  }
  const latest = new Map<string, Row>();
  for (const score of v8Read.rows) {
    if (typeof score.slug !== "string" || !want.has(score.slug) || score.is_latest !== true) {
      continue;
    }
    const prev = latest.get(score.slug);
    const nextAt = typeof score.scored_at === "string" ? score.scored_at : "";
    const prevAt = prev && typeof prev.scored_at === "string" ? prev.scored_at : "";
    if (prev == null || (nextAt !== "" && (prevAt === "" || nextAt > prevAt))) {
      latest.set(score.slug, score);
    }
  }
  const out = new Map<string, string>();
  for (const slug of slugs) {
    const deal = deals.get(slug);
    if (deal == null) {
      throw new HttpError(404, "Deal not found");
    }
    const v8 = latest.get(slug) ?? null;
    // The hide signature uses the pre-tagline summary, the same one the deals list signs.
    const summary = signatureSummaryFor(slug, deal, v8, facts);
    const signed = signedDeal(deal, v8 ?? {}, summary, listedFeatures(slug, facts));
    const sig = signed.material_sig;
    if (typeof sig !== "string" || sig === "") {
      throw new HttpError(502, "NCB request failed");
    }
    out.set(slug, sig);
  }
  return out;
}

function slugsFrom(body: Record<string, unknown>): string[] | null {
  const raw = Array.isArray(body.slugs) ? body.slugs : [body.slug];
  if (raw.length === 0 || raw.length > MAX_BATCH) {
    return null;
  }
  const out: string[] = [];
  for (const slug of raw) {
    if (typeof slug !== "string" || !SLUG_RE.test(slug)) {
      return null;
    }
    if (!out.includes(slug)) out.push(slug);
  }
  return out;
}

export async function handleHidden(req: Request, store?: HiddenStore | null, source?: TableSource, facts?: ProductFactsTable): Promise<Response> {
  try {
    if (req.method !== "GET" && req.method !== "POST") {
      return methodNotAllowed();
    }
    const url = new URL(req.url);
    if (url.search !== "") {
      return json(400, { error: "Unknown query parameter" }, "none");
    }
    const hiddenStore = store === undefined ? await openHiddenStore() : store;
    if (hiddenStore == null) {
      return json(503, { error: "Hidden deals are saved on this browser until the site store is available." }, "none");
    }
    if (req.method === "GET") {
      const records = await hiddenStore.read();
      return json(200, payload(records), "none");
    }
    const body = await readBody(req);
    const slugs = slugsFrom(body);
    const action = body.action;
    if (slugs == null) {
      return json(400, { error: "Invalid slug" }, "none");
    }
    if (action !== "hide" && action !== "unhide") {
      return json(400, { error: "Invalid action" }, "none");
    }
    let next = await hiddenStore.read();
    if (action === "unhide") {
      for (const slug of slugs) next = forgetHide(next, slug);
    } else {
      const sigs = await signaturesFor(slugs, source ?? ncbFromEnv(), facts);
      const at = new Date().toISOString();
      for (const slug of slugs) next = rememberHide(next, slug, sigs.get(slug) ?? "", at);
    }
    if (next.length > 2000) {
      return json(400, { error: "Too many hidden deals" }, "none");
    }
    await hiddenStore.write(next);
    return json(200, payload(next), "none");
  } catch (err) {
    return errorResponse(err);
  }
}

export default async function handler(req: Request): Promise<Response> {
  return handleHidden(req);
}

export const config = {
  path: "/api/hidden",
};
