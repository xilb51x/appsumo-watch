// GET/POST /api/hidden
// One shared hide list for the dashboard operator. POST {slug, action:"hide"|"unhide"}.
// The signature is computed here from the current deal so the client cannot store a stale one.
// Cache-Control is no-store. A missing Blobs store returns 503 and the browser keeps its own copy.

import { HttpError, errorResponse, json } from "./_shared/http.mts";
import { openHiddenStore, signedDeal, type HiddenStore } from "./_shared/hidden-store.mts";
import { ncbFromEnv, readV8, type TableSource } from "./_shared/ncb.mts";
import { cardSummaryFor, listedFeatures, type ProductFactsTable } from "./_shared/product-facts.mts";
import { SLUG_RE, projectDeal, type Row } from "./_shared/shape.mts";
import { forgetHide, rememberHide } from "../../public/hidden-state.js";

const MAX_BODY = 2000;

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

async function signatureFor(slug: string, source: TableSource, facts?: ProductFactsTable): Promise<string> {
  const [dealRows, v8Read] = await Promise.all([source.readTable("deals"), readV8(source)]);
  const deal = dealRows.map(projectDeal).find((row) => row.slug === slug);
  if (deal == null) {
    throw new HttpError(404, "Deal not found");
  }
  let latest: Row | null = null;
  for (const score of v8Read.rows) {
    if (score.slug !== slug || score.is_latest !== true) {
      continue;
    }
    const nextAt = typeof score.scored_at === "string" ? score.scored_at : "";
    const prevAt = latest && typeof latest.scored_at === "string" ? latest.scored_at : "";
    if (latest == null || (nextAt !== "" && (prevAt === "" || nextAt > prevAt))) {
      latest = score;
    }
  }
  const summary = cardSummaryFor(slug, deal, latest, facts);
  const signed = signedDeal(deal, latest ?? {}, summary, listedFeatures(slug, facts));
  const sig = signed.material_sig;
  if (typeof sig !== "string" || sig === "") {
    throw new HttpError(502, "NCB request failed");
  }
  return sig;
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
    const slug = body.slug;
    const action = body.action;
    if (typeof slug !== "string" || !SLUG_RE.test(slug)) {
      return json(400, { error: "Invalid slug" }, "none");
    }
    if (action !== "hide" && action !== "unhide") {
      return json(400, { error: "Invalid action" }, "none");
    }
    const current = await hiddenStore.read();
    const next = action === "unhide"
      ? forgetHide(current, slug)
      : rememberHide(current, slug, await signatureFor(slug, source ?? ncbFromEnv(), facts), new Date().toISOString());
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
