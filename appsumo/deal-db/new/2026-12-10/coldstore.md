# ColdStore  
https://appsumo.com/products/coldstore/

**Why in this batch:** RADAR (labs); rating 3.67 -> 4  
**Fetched:** 2026-12-10T12:10:48-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $14.0 (Plus price on listing: $12.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.00 from 4 reviews; distribution {'1': 1, '2': 0, '3': 0, '4': 0, '5': 3}; questions 10; buyers 37
- Vendor founded: 2026-10-25; dates {'start_date': '2026-11-26T11:40:35.117926-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T10:55:57.165713-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $14.0 (Lifetime Deal): Devices: 5; Team Seat: 1; Organization Storage: No; Organization Policies: No; Admin Approved Recovery: No
- **2 Codes** $28.0 (Lifetime Deal): Devices: 25; Team Seat: 5; Organization Storage: Yes; Organization Policies: Yes; Admin Approved Recovery: Yes
- **3 Codes** $42.0 (Lifetime Deal): Devices: 50; Team Seat: 10; Organization Storage: Yes; Organization Policies: Yes; Admin Approved Recovery: Yes
- **4 Codes** $56.0 (Lifetime Deal): Devices: 75; Team Seat: 15; Organization Storage: Yes; Organization Policies: Yes; Admin Approved Recovery: Yes
- **5 Codes** $70.0 (Lifetime Deal): Devices: 100; Team Seat: 20; Organization Storage: Yes; Organization Policies: Yes; Admin Approved Recovery: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **3** - 3/5 entry-tier items are No/0. Key: Devices: 5; Team Seat: 1; Organization Storage: No; Organization Policies: No
- Vendor health: **0** - 4 reviews, 4.00 avg; founded 2026-10
- Price/budget fit: **4** - Entry $14 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What happens to a project folder when it moves?** It's replaced by a small placeholder in the same place, so you can always see what's in the cloud. Open it or click Bring back and the whole project comes back exactly, including git history.
- **Does ColdStore ever delete my files?** No. A project's local copy is only swapped for a placeholder after every chunk has been read back from storage and checked. Clean up and uninstall move things to the Trash, so you can put them back.
- **What if I'm still working on something?** Projects open in an editor or terminal are skipped, and so are caches of apps that are running. You can also set any project to "Keep on this Mac".
- **Can my storage provider or the license server see my code?** No. Everything is encrypted with AES-256-GCM on your device first. Your provider sees only pack files. The license server receives counts and versions, never names, paths, contents or keys.
- **Can I always get my projects back?** Bringing projects back always works, whatever your plan. Your projects stay in your own storage, in a documented format.
- **Can I use it on more than one computer?** Yes. Sign in with your email on up to 5 devices. Mac and Windows share the same storage, so a project moved on one can come back on the other.

### Top Q&A
- 2026-12-07 **Coldstore Excryption and Audited infomraiton?** You have a list stating that Coldstore is encrypted with AES-256-GCM, so neither you nor Coldstorage can see our files or information. Files will be split and uploaded. I would like to know how I can verify that it is truly encrypted with AES-256-GCM
  - founder: Your files are encrypted on your own computer before upload, and only your recovery key can open them. We never see them. To check it yourself: - In the app: update ColdStore, then open Settings > Security > Check my encryption. It shows that only your key opens your storage, a wrong key is refused, no file names are visible, and any change to the 
- 2026-12-02 **How to login?** I just purchased this coldsotre, but there's a problem. I'm not able to log in or sign in. Is that kind of bug or what? It's not sending me any code to my email. How can I log in?
  - founder: Hi, sorry about the wait, and thanks for flagging it. We've confirmed that some custom-domain emails aren't receiving the sign-in code, and we're fixing it now. Please don't redeem your codes again and don't ask for a refund: your codes are already safely tied to your email. In the meantime, send us a private message (or email support) with the ema
- 2026-12-01 **Coldstore Future plans? and how it handles larger files?** I have seen some of the cloud storage, like pCloud and others, they have some kind of limitation per file, like 1 GB; it doesn't allow if the file is larger than 1 GB. So, your product, Cold Store, will split the file and then store them on our selec
  - founder: Large files: ColdStore never uploads a file in one piece. Every file is split into 4 MB encrypted chunks before it leaves your computer, so per-file limits like pCloud's 1 GB don't apply. A 50 GB file is stored as many small pieces and comes back whole and verified. If we ever shut down which we will not happen but: your projects are in your own st
- 2026-11-29 **pCloud** Could you pls integrate ColdStore with pCloud? It's a Sumoling's commonly used storage. Box.com would also be very interesting ;)
  - founder: Sure! Thanks for the suggestion. We’ll consider pCloud and Box.com for upcoming updates. We appreciate your feedback and are always looking for ways to improve the experience!
- 2026-11-27 **IceDrive** Can I use this with IceDrive.net
  - founder: Hello Arcane, Right now only support s3, your google drive, External SSD & HDD, Your NAS Our team will check IceDrive.net and put in road map so Yes next month end we will have icedrive.net Thanks

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py coldstore` then `python3 qa_scan.py coldstore`._
