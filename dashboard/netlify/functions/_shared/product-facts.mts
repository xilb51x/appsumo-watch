// Compact AppSumo listing excerpts for the Detail "What it does" section.
// The JSON is data, not NCB state. Lookups never invent fields, and a missing slug returns null.

import facts from "./product-facts.json" with { type: "json" };

export interface ProductFacts {
  tagline?: string;
  overview?: string;
  features?: string[];
  best_for?: string[];
  alternatives?: string[];
  integrations?: string[];
  category?: string;
  terms?: string[];
}

export type ProductFactsTable = Record<string, ProductFacts>;

const DEFAULT_FACTS = facts as ProductFactsTable;

export function lookupProductFacts(slug: string, table: ProductFactsTable = DEFAULT_FACTS): ProductFacts | null {
  if (typeof slug !== "string" || !Object.hasOwn(table, slug)) {
    return null;
  }
  const row = table[slug];
  return row && typeof row === "object" ? row : null;
}
