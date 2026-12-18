# TeamBrain  
https://appsumo.com/products/teambrain/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-18T06:32:05-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 9; buyers 19
- Vendor founded: 2026-06-01; dates {'start_date': '2026-11-22T21:48:07.518285-06:00', 'end_date': None, 'schema_end_date': '2027-12-18T05:28:27.250956-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Seats: 1; Workspaces: 3; Guests: 10; Storage: 5 GB; Built-in AI requests/mo: 200
- **Starter** $98.0 (Lifetime Deal): Seats: 5; Workspaces: 5; Guests: 50; Storage: 10 GB; Built-in AI requests/mo: 500
- **Business** $147.0 (Lifetime Deal): Seats: 10; Workspaces: 10; Guests: 100; Storage: 30 GB; Built-in AI requests/mo: 1,000
- **Pro** $196.0 (Lifetime Deal): Seats: 20; Workspaces: 20; Guests: 250; Storage: 75 GB; Built-in AI requests/mo: 2,000
- **Max** $245.0 (Lifetime Deal): Seats: 50; Workspaces: 75; Guests: 1,000; Storage: 200 GB; Built-in AI requests/mo: 5,000

### Pre-fill: overlap and gap
- AppSumo subcategory `remote-collaboration` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Seats: 1; Workspaces: 3; Guests: 10; Storage: 5 GB
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I have to move my team off the AI they already use?** No. Your team keeps working in Claude, ChatGPT or whatever they already use, and connects it to TeamBrain.
- **Which AI does it work with?** Claude, ChatGPT and other major AI clients, plus anything that connects over MCP or TeamBrain's API.
- **Is it hard to set up if I'm not technical?** No. You add TeamBrain as a connector in your AI and paste in your workspace address, once.
- **Is my data safe?** Your workspace is private to your team, with access controls and encryption in transit, and no AI is trained on your data.
- **Can I get my data out?** Yes. Everything is plain markdown, so you can download every file any time, including the day you leave.
- **Do guests take up seats?** No. Guests are clients and outside collaborators who can read and comment in a workspace without using one of your seats.

### Top Q&A
- 2026-11-28 **Can TeamBrain find Portuguese decisions from an English query?** Keeping decisions next to the documents and tasks they affect is a good idea. In a team split between Brazil and the US, can someone ask in English why a task changed and get the original Portuguese decision with a link to its source?
  - founder: Hey, great question, and that's exactly the kind of team TeamBrain is built for! Short answer: yes, through your connected AI. When someone logs a decision, they can attach it to the task or doc it affects. It's saved in whatever language it was written in, so a Portuguese decision stays in Portuguese. When someone on the US side asks Claude or Cha
- 2026-12-06 **Is a Spanish-language interface on the TeamBrain roadmap?** I'm using TeamBrain with Spanish-language documents and would like to know whether the web app itself is planned in Spanish. If it is, is there a tentative release window?
  - founder: Hi Cuauhtémoc Not yet. The interface is English-only today and a Spanish version isn't scheduled, so I can't give a date. Your Spanish docs are fully supported though, and your connected AI reads and writes them in Spanish. I've noted the request, and if more buyers ask for it, it moves up the list. Thanks for asking. — Kai
- 2026-12-03 **Is there a free trial or a hands-on demo of TeamBrain before buying the Solo plan?** I'd like to test Markdown import, ZIP export, and a connected AI before buying. Is there a trial or demo workspace where I can try those three workflows? If available, how do I access it, how long does it last, and does it require a card?
  - founder: No free trial or public demo right now, but AppSumo's 60-day money-back guarantee works as one: buy Solo, try all three, and get a full refund if it's not right for you. One heads-up so there are no surprises: Markdown import works through your connected AI (no import button yet), and the ZIP export covers docs and files, but not tasks or comments 
- 2026-12-03 **Can I bulk-import an Obsidian folder as editable Markdown documents?** On the AppSumo Solo plan, can I import an individual .md file and a whole folder or vault as editable documents, with subfolders and attachments? What happens to relative links, Obsidian [[wikilinks]], embedded images, and YAML front matter? If bulk 
  - founder: Honest answer: there's no import button in the app yet. What works today: any Markdown document can be created through your connected AI. Point Claude Code (or another AI with access to your files) at your vault and ask it to recreate each note in TeamBrain at the same folder path. It uses our create_doc tool, and images can be uploaded and embedde
- 2026-12-03 **What does the full ZIP export include, and do links and attachments work offline?** Can a Solo owner export the entire organization in one ZIP? When I open the exported files in Obsidian or Typora, do links between notes, embedded images, and links to PDFs resolve locally without signing in? Does the ZIP include all attachments, inc
  - founder: Here's what the export covers today, honestly. Yes, an org owner (including Solo) can export the whole organization in one ZIP, with one folder per workspace. You choose docs, assets, or both. Included: every document as a .md file in its folder structure, and the asset gallery files (images, PDFs and other uploads) in their original format. Not in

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

_Next: read full Q&A with `python3 qa_fetch.py teambrain` then `python3 qa_scan.py teambrain`._
