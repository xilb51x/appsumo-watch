# Spaces  
https://appsumo.com/products/spaces/

**Why in this batch:** RADAR (labs); price $49.0 -> $59.0; Plus price $44.1 -> $53.1; tiers [['License Tier 1', 49.0], ['License Tier 2', 129.0], ['License Tier 3', 249.0], ['License Tier 4', 399.0]] -> [['License Tier 1', 59.0], ['License Tier 2', 149.0], ['License Tier 3', 289.0], ['License Tier 4', 459.0]]  
**Fetched:** 2026-12-30T13:38:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: None days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 5
- Vendor founded: 2025-02-20; dates {'start_date': '2026-12-10T03:59:35.345652-06:00', 'end_date': None, 'schema_end_date': '2027-12-30T12:38:14.362013-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): Connected accounts: 1; Actions/month: 1,000
- **License Tier 2** $149.0 (Lifetime Deal): Connected accounts: 3; Actions/month: 3,000
- **License Tier 3** $289.0 (Lifetime Deal): Connected accounts: 6; Actions/month: 6,000
- **License Tier 4** $459.0 (Lifetime Deal): Connected accounts: 10; Actions/month: 10,000

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/n8n but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Connected accounts: 1; Actions/month: 1,000
- Vendor health: **0** - 0 reviews; founded 2025-02
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Spaces do?** Spaces connects your business accounts on Instagram, WhatsApp, LinkedIn, Messenger and Telegram to the AI agent you already use. Your agent reads new messages and replies to customers in the same chat. On TikTok, it can see your profile and videos and post for you after you approve.
- **Will my accounts get banned?** Platforms restrict automation on personal accounts, and no tool can promise an account will never be restricted. Spaces lowers the risk on every message with daily limits for each channel, natural pacing, a warm-up for new accounts and an automatic pause when something looks wrong.
- **Which AI agents work with Spaces?** Spaces works with ChatGPT, Claude, Grok, Grokbot, Instinct, Muse, Claude Duet, Perplexity, Poke, Lindy, n8n, Cursor, Codex, OpenClaw, Hermes and more. Chat apps act when you ask them, while always-on agents like Claude Code, Codex, OpenClaw and Hermes can keep answering on their own.
- **How do I connect Instinct, Grokbot or ChatGPT to WhatsApp or Instagram?** Paste one setup line into your agent, such as "Set up Spaces for me by following spacesos.com/agents/instinct". It connects itself and sends you a link for each app: scan a QR code for WhatsApp, or sign in for Instagram. The same works for ChatGPT, Grokbot, Muse and other agents, with no code needed
- **Which tier should I pick?** Pick the tier that matches how many accounts you want to connect in total: 1 on Tier 1, 3 on Tier 2, 6 on Tier 3 and 10 on Tier 4. One account is one WhatsApp number, one Instagram profile or one LinkedIn profile, so to connect all three, pick Tier 2. Each account comes with 1,000 actions a month, a
- **Will my agent message people on its own?** Spaces only sends what your agent writes, and your agent follows the notes you give it. You can ask your agent to hold replies as drafts, take over any chat yourself, or pause all sending at any time.

### Top Q&A
- 2026-12-28 **Does Tier 1 connect 1 account in total, or 1 account per platform (WhatsApp, Instagram, LinkedIn)?** 1. What counts as one action: each message sent, each one read, or each API call? 2. What happens after 1,000 actions in a month? 3. Do you use the official WhatsApp, Instagram and LinkedIn APIs? Is there a risk of my account being restricted? 4. Can
  - founder: Hi! Tier 1 connects 1 account in total, so one WhatsApp number, one Instagram profile or one LinkedIn profile. For all three, pick Tier 2. 1. Sending counts, reading doesn't. A text message, comment, like, follow or invitation is 1 action, a photo or file is 2, a voice note 3 and a video 5. 2. Your count resets every month. If you need more before 

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py spaces` then `python3 qa_scan.py spaces`._
