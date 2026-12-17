// Site-wide hide list. One JSON document, infrequent writes.
// Netlify Blobs keeps the operator's phone and desktop on the same list.
// There is no per-user identity on the read API (the passcode gate is Investigate-only),
// so this is one shared list, the same way the deal catalog is one shared list.
// When Blobs is unavailable the caller gets null and the browser keeps the list locally.

import { featureFingerprint, materialSignature, normalizeHidden, reconcileHidden } from "../../../public/hidden-state.js";

export { reconcileHidden };

export interface HiddenRecord {
  slug: string;
  signature: string;
  hidden_at: string;
}

export interface HiddenStore {
  read(): Promise<HiddenRecord[]>;
  write(records: readonly HiddenRecord[]): Promise<void>;
}

const BLOB_STORE = "appsumo-watch-hidden";
const BLOB_KEY = "hidden-deals";

export function memoryHiddenStore(initial: readonly unknown[] = []): HiddenStore {
  let records = normalizeHidden(initial) as HiddenRecord[];
  return {
    async read() {
      return records.map((rec) => ({ ...rec }));
    },
    async write(next) {
      records = normalizeHidden(next) as HiddenRecord[];
    },
  };
}

interface BlobLike {
  get(key: string, options: { type: "json" }): Promise<unknown>;
  setJSON(key: string, value: unknown): Promise<unknown>;
}

export function blobHiddenStore(blobs: BlobLike): HiddenStore {
  return {
    async read() {
      const data = await blobs.get(BLOB_KEY, { type: "json" });
      return normalizeHidden(data) as HiddenRecord[];
    },
    async write(records) {
      await blobs.setJSON(BLOB_KEY, { v: 1, hidden: normalizeHidden(records) });
    },
  };
}

/** Opens the site Blobs store, or null when this process is not on Netlify. */
export async function openHiddenStore(): Promise<HiddenStore | null> {
  try {
    const { getStore } = await import("@netlify/blobs");
    const store = getStore(BLOB_STORE);
    return blobHiddenStore(store as BlobLike);
  } catch {
    return null;
  }
}

export function signedDeal(deal: Record<string, unknown>, v8: Record<string, unknown>, cardSummary: string, features: readonly string[]): Record<string, unknown> {
  const feature_fp = featureFingerprint(features);
  const signed: Record<string, unknown> = { ...deal, latest_v8: v8, card_summary: cardSummary, feature_fp };
  signed.material_sig = materialSignature(signed);
  return signed;
}
