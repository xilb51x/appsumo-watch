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


const CARD_SUMMARY_MAX = 100;
const FUNC_LABELS: Record<string, string> = {
  gbp_local_rank: "Google Business Profile and local-search ranking",
  missed_call_textback: "missed-call text-back and SMS follow-up",
  ai_phone_agent: "an AI phone receptionist",
  ebay_listing: "eBay listing management",
  etsy_pod: "Etsy print-on-demand listings",
  gig_fulfillment: "gig and freelance job fulfillment",
  review_mgmt: "review and reputation management",
  smb_outreach: "SMB outreach and follow-up",
  ops_ticketing: "ops ticketing and issue tracking",
  inventory_tracking: "inventory and stock tracking",
  sop_dashboards: "SOP and operations dashboards",
  watch_alert: "watch-and-alert monitoring",
  embeddable_widget: "embeddable widgets",
  data_feed: "data feeds",
  affiliate_directory: "affiliate or directory sites",
  faceless_video: "faceless short-form video",
  nag_automation: "recurring-task and reminder automation",
  web_to_app_wrapper: "turning a website into a mobile app",
  mobile_app_builder: "building mobile apps",
  course_ai_production: "AI-assisted course production",
  lms_hosting: "hosting courses and memberships",
  book_writer: "book and ebook writing",
  autoblog_publish: "auto-publishing articles to a blog or site",
  render_api: "an API that generates PDFs and images",
  private_llm_api: "a private LLM API",
  browser_rpa: "browser automation",
  ai_business_agent: "an AI business agent",
  storefront_builder: "online storefront building",
  social_trend_radar: "social trend tracking",
  social_scheduler: "social-media scheduling",
  ad_intel: "competitor ad tracking",
  ads_manager: "ad campaign management",
  lead_db: "lead databases",
  backend_builder: "backend and app building",
  landing_pages: "landing pages",
  design_assets: "design assets and templates",
  prompt_tool: "prompt tooling",
  marketing_workflows: "marketing workflows",
  chatbot_builder: "chatbot building",
  short_links: "short links",
  content_writing: "content writing",
  seo_keyword_backlink: "SEO keywords and backlinks",
};
const SUMMARY_FILLER = /^(look no further|meet \w+|introducing \w+|the ultimate solution|are you tired|frustrated with|hey[,!]?\s*hey|if only there was|thankfully|luckily|good thing|that's why|that's where)\b/i;
const SUMMARY_HOOK = /^(you('ve| have) got\b|still \w+|keeping \w+|running an?\b|posting consistently\b|stop losing\b|tired of\b|don't (want|let)\b|no more\b|imagine\b|sound familiar\b|if you('re| are)\b)/i;

/** AppSumo overviews often mash a headline into the next sentence with no period. */
function splitMissingPeriods(text: string): string {
  // Only split on a mashed headline followed by a clear sentence starter. Avoid "an AI that".
  return text.replace(
    /([a-z0-9])\s+((?:Keeping|Running|Posting|Stop|You(?:'ve| have)|Still|Automatically|Don't|Tired|If|When|Thankfully|Luckily|Good thing|That's)\b)/g,
    "$1. $2",
  );
}


function tidySentence(sentence: string): string {
  const text = sentence.replace(/\s+/g, " ").trim();
  if (text === "") return "";
  return /[.!?]$/.test(text) ? text : text + ".";
}

/** Cut at a word boundary. Never mid-word, and never leave a trailing conjunction or "e.g." tail. */
export function trimAtWord(text: string, max = CARD_SUMMARY_MAX): string {
  if (typeof text !== "string") return "";
  let t = text.replace(/\s+/g, " ").trim().replace(/\s*\(?\be\.g\.[^)]*\)?\s*$/i, "").trim();
  const tidy = (x: string) => x.replace(/[\s:;,/\-&+\u2013(]+$/g, "").replace(/\s+(and|or|with|for|to|of|the|a|an)$/i, "").trim();
  t = tidy(t);
  if (t.length <= max) return t;
  const cut = t.slice(0, max + 1);
  const at = cut.lastIndexOf(" ");
  return tidy(at > max * 0.5 ? cut.slice(0, at) : t.slice(0, max));
}

function firstSentences(text: string, maxSentences = 2, maxChars = CARD_SUMMARY_MAX): string {
  if (typeof text !== "string" || text.trim() === "") return "";
  let raw = splitMissingPeriods(text.replace(/\s+/g, " ").trim().split(/\bTL;DR\b/i)[0].trim());
  const parts = raw.match(/[^.!?]+[.!?]+|[^.!?]+$/g) || [raw];
  const out: string[] = [];
  let used = 0;
  for (const part of parts) {
    const sentence = part.trim().replace(/^[-•]\s*/, "");
    if (sentence.length < 20) continue;
    if (/[?]$/.test(sentence)) continue;
    if (SUMMARY_FILLER.test(sentence) || SUMMARY_HOOK.test(sentence)) continue;
    const cleaned = tidySentence(sentence);
    if (out.length && used + cleaned.length + 1 > maxChars) break;
    out.push(cleaned);
    used += cleaned.length + 1;
    if (out.length >= maxSentences) break;
  }
  return trimAtWord(out.join(" "), maxChars);
}

function fallbackCardSummary(deal: { name?: unknown } | null, v8: { primary_function?: unknown; runtime_model?: unknown } | null, facts: ProductFacts | null): string {
  const name = deal && typeof deal.name === "string" ? deal.name.trim() : "";
  if (!name) return "";
  const fn = v8 && typeof v8.primary_function === "string" ? v8.primary_function : "";
  const job = fn && fn !== "other" && Object.hasOwn(FUNC_LABELS, fn) ? FUNC_LABELS[fn] : "";
  const category = facts && typeof facts.category === "string" ? facts.category.trim() : "";
  const runtime = v8 && v8.runtime_model === "cloud" ? "cloud"
    : v8 && v8.runtime_model === "hybrid" ? "hybrid"
    : v8 && v8.runtime_model === "local_only" ? "local-only"
    : v8 && v8.runtime_model === "browser_extension" ? "browser extension"
    : "";
  if (job && job.startsWith("an ")) {
    return trimAtWord(name + " is " + job + (runtime ? " that runs as a " + runtime + " app" : "") + ".");
  }
  if (job) {
    return trimAtWord(name + " is a tool for " + job + (runtime ? ", running as a " + runtime + " app" : "") + ".");
  }
  if (category) {
    return trimAtWord(name + " is a " + category + " tool" + (runtime ? " that runs as a " + runtime + " app" : "") + ".");
  }
  if (runtime) return trimAtWord(name + " is a " + runtime + " tool.");
  return "";
}

/**
 * Concise 2-line card blurb from listing facts (overview / tagline) or a short v8 fallback.
 * Never invents facts or returns raw slugs / money-angle lines.
 */
/** Curated feature bullets for change detection. Missing slug or no bullets is an empty list. */
export function listedFeatures(slug: string, table?: ProductFactsTable): string[] {
  const facts = lookupProductFacts(slug, table);
  if (!facts || !Array.isArray(facts.features)) {
    return [];
  }
  return facts.features.filter((item): item is string => typeof item === "string" && item.trim() !== "");
}

/** AppSumo's own one-line card description (deals.tagline), tidied for a card. Empty when absent. */
export function dealTagline(deal: { tagline?: unknown } | null): string {
  const raw = deal && typeof deal.tagline === "string" ? deal.tagline.replace(/\s+/g, " ").trim() : "";
  return raw ? trimAtWord(raw, CARD_SUMMARY_MAX) : "";
}

/**
 * Card blurb shown to the user. AppSumo's own tagline first (it says what the tool does in one line),
 * then listing facts, then the short v8 fallback.
 */
export function cardSummaryFor(
  slug: string,
  deal: { name?: unknown; tagline?: unknown } | null,
  v8: { primary_function?: unknown; runtime_model?: unknown } | null,
  table?: ProductFactsTable,
): string {
  return dealTagline(deal) || signatureSummaryFor(slug, deal, v8, table);
}

/**
 * The pre-tagline blurb. Hide signatures use this so adding taglines does not un-hide every hidden deal.
 */
export function signatureSummaryFor(
  slug: string,
  deal: { name?: unknown } | null,
  v8: { primary_function?: unknown; runtime_model?: unknown } | null,
  table?: ProductFactsTable,
): string {
  const facts = lookupProductFacts(slug, table);
  const overview = facts && typeof facts.overview === "string" ? facts.overview : "";
  const tagline = facts && typeof facts.tagline === "string" ? facts.tagline.trim() : "";
  let text = firstSentences(overview, 2, CARD_SUMMARY_MAX);
  if (!text && tagline) text = trimAtWord(tagline, CARD_SUMMARY_MAX);
  if (!text) text = fallbackCardSummary(deal, v8, facts);
  return text;
}
