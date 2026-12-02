# Stooges  
https://appsumo.com/products/stooges/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-02T13:11:46-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime BYOK at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 3
- Vendor founded: 2016-07-18; dates {'start_date': '2026-11-25T10:50:55.129985-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T12:06:15.374892-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime BYOK** $69.0 (Lifetime Deal): Stooges in a cast: Up to 6; AI providers: Anthropic, OpenAI, Google, xAI, Meta; MCP connector: Yes; Web search during rounds: Yes; Saved casts (presets): Yes; Custom Stooges: Yes; Non-Theatrical View: Yes; Where your work is saved: Your Google Drive or GitHub

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP connector: Yes
- Real limits: **5** - 0/8 entry-tier items are No/0. Key: Stooges in a cast: Up to 6; AI providers: Anthropic, OpenAI, Google, xAI, Meta; Where your work is saved: Your Google Drive or GitHub
- Vendor health: **2** - 1 reviews, 5.00 avg; founded 2016-07
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime mean here?** You keep Lifetime BYOK for as long as Stooges operates. If Stooges ever shuts down, we give 30 days' notice, and your work stays in your own Google Drive or GitHub.
- **Do I need my own AI API keys?** Yes. Rounds run on your keys from Anthropic, OpenAI, Google, xAI or Meta, and those providers bill you directly; each seat needs a key for its model's provider.
- **Which models can I use?** Current models from Anthropic, OpenAI, Google, xAI and Meta, including their top models. The list grows as the providers release new ones.
- **Why does it sign in with Google?** Stooges saves each conversation to your own Google Drive, so accounts use Google sign-in. You can also keep your work in a GitHub repository you choose.
- **Can I use Stooges from Claude or ChatGPT?** Yes. The MCP connector is included: add https://connector.stooges.ai/mcp in Claude, ChatGPT, Claude Code, Codex or Grok and start rounds from your chat.
- **How long does a round take?** Usually a few minutes: the lead answers, the reviewers critique, and the lead revises.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py stooges` then `python3 qa_scan.py stooges`._
