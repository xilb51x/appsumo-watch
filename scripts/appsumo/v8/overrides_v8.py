"""overrides_v8.py - verified-facts layer (same role as v7 judgments.ASSIGN). Only facts the regex layer cannot read reliably.
Every entry cites its source: CDD = /workspace/appsumo/reports/cart-due-diligence-2026-12-01.md (live pulls Dec 1 2026, 12:57-1:02 PM ET).
Keys: functions (primary first), runtime, credit_model (+credit_note), self_running_agent, route_by_tier (list of kind-sets, cheapest tier first),
      verdict (hand-audited final verdict: Buy|Test|Watch|Skip; an ended deal is still Skip), audited (YYYY-MM-DD), audit_note (plain-English what-it-is + why).
New deals get NO override: they run on the regex layer and are labelled 'regex' in the output.
"""
OVR = {
 # bug 1: functional tags (what the tool does), replacing AppSumo subcategory pools
 'local-rank-tracker': dict(functions=['gbp_local_rank', 'review_mgmt', 'ai_business_agent'], resale_note='each customer GBP needs manager access (founder, CDD s2); T5 keywords 1,000 account-wide, 15,000 AI credits/mo; white-label tracker URL is T5 only'),                     # CDD s2: GBP/Maps grid rank, listing protection, AI agent
 'off-grid-ai': dict(functions=['private_llm_api'], runtime='local_only'),                          # AW-14 hand audit Dec 10 2026: free-to-use local AI app (chat, dictation, meetings, memory, image/video) + local OpenAI-compatible server 127.0.0.1:7878/v1; runs on the buyer's own devices
 'coursebox': dict(functions=['course_ai_production', 'lms_hosting']),                               # CDD s14: AI course producer + hosted LMS
 'courseglade-lms': dict(functions=['lms_hosting'], runtime='hybrid', ),                             # CDD s3: WordPress-only LMS plugin on your own WP hosting
 'appmysite': dict(functions=['web_to_app_wrapper', 'mobile_app_builder']),                          # CDD s16: website/WP/Shopify -> native apps, custom app
 'structura': dict(functions=['autoblog_publish', 'content_writing']),                               # CDD s10: blog autopilot, headless API/webhooks
 'the-marketing-vault': dict(functions=['marketing_workflows', 'content_writing']),                  # CDD s3: 40+ AI marketing workflows, exports files
 'twidgetio-9714b219': dict(functions=['backend_builder']),                                          # CDD s18: no-code API/backend builder (Xano alternative)
 'neuroblock': dict(functions=['private_llm_api'], runtime='cloud'),                                 # CDD s15: cloud workspace; desktop app optional
 'opengraph': dict(functions=['render_api', 'short_links'], credit_model='one_time_pool',
                   credit_note='OG image limits are one-time caps on hosted images, not monthly (CDD s8)'),
 # bug 3: runtime
 'zerowork': dict(functions=['browser_rpa'], runtime='local_only'),                                  # CDD s3: "TaskBots run on your computer... not in our cloud"; cloud = paid 2027 add-on
 'prompt-architects': dict(functions=['prompt_tool'], runtime='browser_extension'),                  # CDD s4: extension needed inside ChatGPT/Claude/Gemini; no API
 'chromepilot': dict(functions=['browser_rpa'], runtime='browser_extension'),                     # AppSumo Watch memory Nov 30: local Chrome extension -> no-PC rule
 'fluxnative': dict(functions=['mobile_app_builder'], runtime='hybrid'),                             # CDD s17: desktop app OR remote MCP; cloud builds
 # bug 5: credit model
 'brainer': dict(functions=['ai_business_agent', 'content_writing', 'social_scheduler', 'ads_manager'], self_running_agent=True,
                 credit_model='monthly_refill+one_time+delayed_unlock',
                 credit_note='one-time pool, 30% instant / 70% unlocks day 60 = last refund day; monthly refill 250-5,000 (CDD s5)'),  # ~6h heartbeat, runs itself
 'olvara': dict(functions=['ai_phone_agent'], resale_note='600-minute pool is one-time and shared across all clients, so resale margin is capped (CDD s13)', credit_model='one_time_pool', credit_note='minutes never expire but never refill (CDD s13)'),
 'viralhunt-9ff89db2': dict(functions=['social_trend_radar']),                                       # CDD s7: radar only, does not schedule/publish
 'leadocean': dict(functions=['lead_db']),
 'rival-ads': dict(functions=['ad_intel']),                                                          # CDD s3: REST API + MCP on every tier
 'aivolut-books': dict(functions=['book_writer'], route_by_tier=[[], [], [], []]),                    # CDD s1: FAQ "We don't currently offer a public API or MCP"
 'runner-ai': dict(functions=['storefront_builder', 'ai_business_agent']),
 'wpautoblogcom': dict(functions=['autoblog_publish', 'content_writing']),
 'blogtextify': dict(functions=['autoblog_publish', 'content_writing']),
 'markupgo': dict(functions=['render_api']),
 'liniqo-0d3ec1ed': dict(functions=['design_assets']),
}

# Dec 3 2026 hand audit of the 46 deals the old scorer parked in 'Verify' (James t92u/t93u). Sources: live AppSumo deal JSON pulled Dec 3 2026 ~4:35 PM ET
# (asdeal.fetch_deal: tiers, terms, FAQ, reviews, dates), the v8.2 API cache/overrides, and /workspace/appsumo/capabilities.csv. `verdict` is final unless the deal ends.
OVR_AUDIT_2026_12_03 = {
 'wp-301-redirects': dict(functions=['seo_keyword_backlink', 'watch_alert'], runtime='hybrid', credit_model='feature_license', credit_note='no credits; 20 sites, 5 full scans/mo',
      verdict='Watch', audited='2026-12-03', audit_note='WordPress plugin that catches 404s/typos and auto-redirects, scans broken/outgoing links, remote dashboard for 20 sites, white-label. Not a directory/affiliate builder (regex mis-tag). Useful site-maintenance add-on for any WP affiliate/RTM site, but no income stream by itself, LTD API not stated, and 7 one-star reviews warn it generated junk redirect pages. $49 one tier.'),
 'agency-handy': dict(functions=['ops_ticketing', 'sop_dashboards'], runtime='cloud', credit_model='feature_license', credit_note='AI credits are one-time (2,000 at T1, never refill); core portal/invoicing is not credit-based; webhooks 5,000 events/mo',
      verdict='Watch', audited='2026-12-03', audit_note='White-label client portal for agencies: clients, projects, orders, invoices and payments, API+MCP on every tier. White-label/custom domain only from T3 ($419). Nifty already covers projects/clients for James; only worth it if he sells a productized service that needs a branded order portal. Deal ends Dec 4 2026.'),
 'robinreach': dict(functions=['social_scheduler', 'content_writing'], runtime='cloud', credit_model='monthly_refill', credit_note='200 AI posts + 20 AI images/mo at T1; API/MCP only from T2 ($179)',
      verdict='Skip', audited='2026-12-03', audit_note='Social scheduler/publisher for 13 platforms driven by Claude/ChatGPT over MCP (75+ actions). Not a faceless-video tool (regex mis-tag). Duplicates owned Followr (unlimited scheduling) and PosteAhora (scheduler with API+MCP); API/MCP needs T2 $179. Deal ends Dec 4 2026.'),
 'adaptlypost': dict(functions=['social_scheduler', 'content_writing'], runtime='cloud', credit_model='monthly_refill', credit_note='200 AI credits/mo at T1 (25 accounts, 3 workspaces)',
      verdict='Skip', audited='2026-12-03', audit_note='Social calendar/scheduler that adapts one post per platform with AI captions/images; API on all tiers. Not faceless video (regex mis-tag). Duplicates owned Followr + PosteAhora (API+MCP). Ends Dec 17 2026.'),
 'bulkpublish': dict(functions=['social_scheduler'], runtime='cloud', credit_model='monthly_refill', credit_note='20 posts/day (600/mo), 1 channel per platform, API 1,000 req/day',
      verdict='Skip', audited='2026-12-03', audit_note='Compose-once scheduler for 15 networks incl. Google Business, REST API + hosted MCP, single user. Duplicates owned PosteAhora (API+MCP) and Followr; 0 reviews, vendor founded Mar 2026.'),
 'hyperleap-ai': dict(functions=['chatbot_builder', 'embeddable_widget', 'ai_business_agent'], runtime='cloud', credit_model='one_time_pool', credit_note='AI credits are one-time (1,500 at T1, top-ups paid); BYOK unlimited from T2 ($149)',
      verdict='Watch', audited='2026-12-03', audit_note='AI front-desk agent for websites, WhatsApp, Instagram and Messenger that answers, qualifies and books; client sub-accounts from T2. Credits are a one-time pool unless BYOK (T2+); owned Pickaxe covers basic embeddable chat agents; 3 reviews. Watch for a chatbot resale offer.'),
 'poppy-ai': dict(functions=['content_writing', 'marketing_workflows'], runtime='cloud', credit_model='monthly_refill', credit_note='500 credits/mo at T1 ($289); API only at T5 ($2,269)',
      verdict='Skip', audited='2026-12-03', audit_note='Visual AI canvas: drop YouTube/PDF/voice notes and generate scripts/posts in your voice. Not faceless video (regex mis-tag). $289 entry, API locked to the $2,269 tier, overlaps owned AI writers (Vocable, Thundercontent, GetGenie). Ends Dec 4 2026.'),
 'screpy-plus-exclusive': dict(functions=['seo_keyword_backlink', 'watch_alert'], runtime='cloud', credit_model='monthly_refill', credit_note='7 projects, 150 daily-tracked keywords/project, 3 keyword queries/day',
      verdict='Watch', audited='2026-12-03', audit_note='AI SEO audit + rank tracking + pagespeed/uptime monitoring with white-label PDF reports (Plus-exclusive tier set of Screpy). Fits an automated SMB SEO-report offer, but the LTD does not state API/MCP access (vendor has both), and 60 one-star reviews cite a downgraded product and no support. Ask the founder whether the LTD includes API/MCP; if yes, this becomes a Test.'),
 'sticker-mule-pro': dict(functions=['storefront_builder', 'etsy_pod'], runtime='cloud', credit_model='expiring_pool', credit_note='FREE ($0), 1 year of access (not lifetime), brand-new Sticker Mule accounts only, non-refundable because free',
      verdict='Test', audited='2026-12-03', audit_note='All-in-one storefront from Sticker Mule (est. 2010): store with Sticker Mule print-and-ship fulfillment (stickers, labels, apparel, acrylics), email/SMS campaigns, shipping, giveaways. Free for 1 year: a zero-cost print-on-demand storefront to test demand before any laser buy. Claim it free; nothing to refund.'),
 'formaloo': dict(functions=['backend_builder', 'landing_pages', 'chatbot_builder'], runtime='cloud', credit_model='monthly_refill', credit_note='1,000 AI credits at T1; 1 workspace, 1 team member, 100 external seats',
      verdict='Watch', audited='2026-12-03', audit_note='No-code forms, client portals and business apps with AI agents that process submissions; API, GraphQL, webhooks and MCP on every tier. Not review management (regex mis-tag). Overlaps owned MetaSurvey (forms) and Twidget.io (backend); white-label from T2 $209. Ends Dec 4 2026.'),
 'otter-ab': dict(functions=['landing_pages', 'watch_alert'], runtime='cloud', credit_model='feature_license', credit_note='unlimited visitors and tests; 1 website/10 concurrent tests at T1',
      verdict='Watch', audited='2026-12-03', audit_note='Website A/B testing: test headlines/pages with a visual editor or Claude/ChatGPT and measure leads, signups or revenue; API+MCP. Useful to lift conversions on affiliate/RTM sites once they have traffic; no income stream by itself; 6 reviews, vendor founded Jul 2025.'),
 'pin-generator-automated-pinterest-marketing': dict(functions=['social_scheduler', 'affiliate_directory', 'design_assets'], runtime='cloud', credit_model='expiring_pool', credit_note='1 and 2 codes = 600/2,000 pin credits per month for 1 year only (Lifetime access: No); only 3 codes ($297) is lifetime',
      verdict='Watch', audited='2026-12-03', audit_note='Hands-off Pinterest machine: AI designs pins, writes titles/descriptions, picks boards and publishes on schedule from a blog, Etsy, Shopify or Amazon feed. Strong passive-traffic fit for affiliate/POD sites, but only the 3-code $297 tier is lifetime, the LTD does not state API/MCP, and 11 of 95 reviews are 1-2 stars. Test only at 3 codes once a Pinterest-fed site exists.'),
 'screpy': dict(functions=['seo_keyword_backlink', 'watch_alert'], runtime='cloud', credit_model='monthly_refill', credit_note='5 projects at Plan 1',
      verdict='Watch', audited='2026-12-03', audit_note='Same Screpy product as the Plus-exclusive listing (SEO audit, rank tracking, uptime, white-label PDF). Same concerns: LTD API/MCP not stated, support/downgrade complaints. If Screpy is ever bought, the Plus-exclusive listing has more projects per dollar.'),
 'mycatalog': dict(functions=['storefront_builder', 'inventory_tracking'], runtime='cloud', credit_model='monthly_refill', credit_note='100 AI credits/mo, 1 store, 1,000 products, 2 inventory locations at 1 code',
      verdict='Watch', audited='2026-12-03', audit_note='Product catalog to branded storefront with payments, coupons, orders and multi-location stock; REST API. Could host a trading-card or POD catalog, but 0 reviews and vendor founded Mar 2026; James already sells cards on eBay.'),
 'press-ranger': dict(functions=['lead_db', 'smb_outreach'], runtime='cloud', credit_model='monthly_refill', credit_note='CSV exports 0 at 1 code; MCP only from 3 codes ($222)',
      verdict='Skip', audited='2026-12-03', audit_note='Journalist/podcast database with AI pitching and press-release distribution. Hands-on PR outreach (not passive), MCP only from $222, and reviews report a stale contact database and angry recipients. Ends Dec 4 2026.'),
 'fusebase': dict(functions=['sop_dashboards', 'ops_ticketing', 'ai_business_agent'], runtime='cloud', credit_model='monthly_refill', credit_note='1,000 AI automation credits/mo at 1 code; MCP from 3 codes ($237)',
      verdict='Watch', audited='2026-12-03', audit_note='AI work OS: internal/client workspaces and portals, AI agents, hosted n8n/Firecrawl, 607 reviews. Overlaps owned Nifty (projects/clients) and brainer.ceo agents; MCP only from 3 codes. Watch for a multi-location RTM SOP/portal need. Ends Dec 23 2026.'),
 'beamfar': dict(functions=['watch_alert'], runtime='cloud', credit_model='monthly_refill', credit_note='10 sites, 1-min checks, 5 heartbeats, 20 servers, read-only API 20k req/mo',
      verdict='Watch', audited='2026-12-03', audit_note='Uptime/SSL/DNS/cron monitoring confirmed from two regions, plus exploit/vulnerability watch; read-only API + MCP. Could back a website-care plan, but 0 reviews, vendor founded Nov 2026, and owned Netumo already monitors sites.'),
 'liteo-crm': dict(functions=['inventory_tracking', 'smb_outreach'], runtime='cloud', credit_model='feature_license', credit_note='no credits; seats/workspaces only',
      verdict='Watch', audited='2026-12-03', audit_note='Small-business CRM: quotes, invoices, receipts, equipment tracked per site/room and service-interval reminders that open the next deal; REST API + MCP. Interesting for RTM-style repeat service, but 6 reviews and a Feb 2026 vendor; no income stream on its own.'),
 'more-good-reviews': dict(functions=['review_mgmt', 'embeddable_widget'], runtime='cloud', credit_model='monthly_refill', credit_note='5,000 review requests/mo and 20 locations per code; email + SMS requests; agency white-label needs 5 codes ($395)',
      verdict='Buy', audited='2026-12-03', audit_note='Automated review generation: asks customers by email/SMS after a charge or signup, sends them to a branded review page, syncs and AI-replies to Google + Facebook reviews, embeds review widgets; REST API + MCP on every code (FAQ). Fills a real gap (no owned review tool), runs hands-off for RTM locations and for a local SMB reputation offer; 81 reviews at 4.93; passes every automated check (auto-verify = Buy). Buy 1 code ($79, 60-day refund); stack to 5 codes ($395) only if a white-label review offer sells.'),
 'invoiless': dict(functions=['backend_builder'], runtime='cloud', credit_model='feature_license', credit_note='unlimited invoices/estimates/customers; 3 businesses per code',
      verdict='Skip', audited='2026-12-03', audit_note='Invoicing/estimates/expense tracking with an API. Not inventory tracking (regex mis-tag). Duplicates owned HoneyBill + Smart Clerk + Tabby; no income stream.'),
 'social-media-canva-template-bundle': dict(functions=['design_assets'], runtime='cloud', credit_model='feature_license', credit_note='one-time download of 500 Canva templates',
      verdict='Skip', audited='2026-12-03', audit_note="A pack of 500 Canva social-post templates, not software. The API hit came from the seller's unrelated form product. James owns Canva and Followr Studio."),
 'quizlead': dict(functions=['landing_pages'], runtime='cloud', credit_model='monthly_refill', credit_note='500 leads/mo, 50 AI credits at T1',
      verdict='Watch', audited='2026-12-03', audit_note='Conditional-logic quiz funnels that capture leads, webhooks/Zapier. Not inventory tracking (regex mis-tag). Overlaps owned MetaSurvey + FlexiFunnels; 0 reviews, vendor founded Jul 2025.'),
 'companyscribe': dict(functions=['sop_dashboards'], runtime='cloud', credit_model='byok', credit_note='BYOK AI; 1 client workspace at T1, white-label from T2 ($99)',
      verdict='Watch', audited='2026-12-03', audit_note='Turns calls, recordings, docs and a client website into a branded step-by-step SOP manual (white-label from T2); MCP. Could productize done-for-you SOP manuals or document RTM store procedures, but 0 reviews and a vendor founded Oct 2026.'),
 'approvethis': dict(functions=['nag_automation'], runtime='cloud', credit_model='monthly_refill', credit_note='25 approval requests/mo at T1',
      verdict='Skip', audited='2026-12-03', audit_note='No-login approval workflows (approve by email/web form) with Slack/QuickBooks/BigCommerce sync. Not inventory tracking (regex mis-tag). 25 requests/mo is tiny, no income stream and no RTM need it solves better than email.'),
 'notiq': dict(functions=['lead_db', 'smb_outreach'], runtime='cloud', credit_model='monthly_refill', credit_note='200 verified emails/mo at T1; API/MCP only from T2 ($179)',
      verdict='Watch', audited='2026-12-03', audit_note='Finds local businesses on Google Maps, verifies emails and lets AI agents send cold email and handle replies. Fits an SMB outreach funnel, but API/MCP needs T2 $179, cold email needs CAN-SPAM handling, and owned LeadRocks covers lead data. Ends Dec 29 2026.'),
 'decloak-web-security-intelligence': dict(functions=['watch_alert'], runtime='cloud', credit_model='feature_license', credit_note='50 pages/scan, 5 scans/domain/day at Starter; API + white-label PDF only from Pro ($158)',
      verdict='Watch', audited='2026-12-03', audit_note='Website security scanner (exposed keys, misconfigs, vulnerable libraries, subdomain takeover) with compliance mapping. A white-label SMB security-report offer is possible from Pro $158; 11 reviews, vendor founded May 2026.'),
 'webclaw': dict(functions=['data_feed', 'browser_rpa'], runtime='cloud', credit_model='monthly_refill+one_time', credit_note='5,000 credits/mo + 25,000 one-time at T1',
      verdict='Skip', audited='2026-12-03', audit_note='Scrape/crawl API that returns clean Markdown for AI agents (1 credit per page), REST + MCP. Duplicates owned BrowserAct and Notte (scraping, High usefulness).'),
 'dialora': dict(functions=['ai_phone_agent'], runtime='cloud', credit_model='monthly_refill', credit_note='120 call minutes/mo at T1; REST API/MCP only from T3 ($289)',
      verdict='Watch', audited='2026-12-03', audit_note='AI voice agent that answers calls 24/7, qualifies and books appointments. Real gap for RTM missed calls, but API only from $289, 20 of 108 reviews are 1-2 stars, and minutes are thin at lower tiers. Ends Dec 4 2026.'),
 'siteskite': dict(functions=['web_to_app_wrapper', 'watch_alert'], runtime='cloud', credit_model='monthly_refill', credit_note='1 site, 500 AI credits/mo at T1; white-label from T3 ($299)',
      verdict='Watch', audited='2026-12-03', audit_note='WordPress management platform: AI site generation, sandboxes, updates, backups, monitoring and client reports, MCP. Useful for running many WP affiliate/RTM sites; 7 reviews and a Nov 2025 vendor; T1 covers 1 site only.'),
 'how-to-use-seo-data': dict(functions=['content_writing'], runtime='cloud', credit_model='feature_license', credit_note='free eBook download',
      verdict='Skip', audited='2026-12-03', audit_note="A free SEO-content eBook, not a tool; the API hit is the publisher's (SEO PowerSuite) unrelated product."),
 'pixeldrive': dict(functions=['render_api', 'design_assets'], runtime='cloud', credit_model='one_time_pool', credit_note='30,000 LIFETIME image credits at T1 (one-time, no monthly refill)',
      verdict='Skip', audited='2026-12-03', audit_note='Template-to-image generation API + 26-tool MCP (banners, ads, OG cards). Not inventory tracking (regex mis-tag). Duplicates owned MarkupGo (HTML/template to PNG/PDF API); credits are a one-time pool.'),
 'sbl': dict(functions=['smb_outreach', 'lead_db'], runtime='cloud', credit_model='monthly_refill', credit_note='10,000 outreach credits + 900 lead-gen credits/mo at T1',
      verdict='Skip', audited='2026-12-03', audit_note='AI LinkedIn (later email/WhatsApp) outreach that handles DMs and books calls. LinkedIn automation risks account bans and is hands-on sales, not passive; owned LeadRocks covers lead data. Ends Dec 4 2026.'),
 'clienthub': dict(functions=['ops_ticketing', 'sop_dashboards'], runtime='cloud', credit_model='feature_license', credit_note='no credits; 5 clients/projects/team at 1 code',
      verdict='Watch', audited='2026-12-03', audit_note='Client portal for freelancers/agencies: Kanban, messaging, tickets, file sharing, time tracking; REST API + MCP. Overlaps owned Nifty; 0 reviews, vendor founded Jan 2025.'),
 'alertondown': dict(functions=['watch_alert'], runtime='cloud', credit_model='feature_license', credit_note='75 monitors, 60s checks, 3 status pages at 1 code',
      verdict='Watch', audited='2026-12-03', audit_note='Uptime/API/SSL/domain/blacklist/cron monitoring with multi-region quorum, on-call escalation and white-label status pages; API + webhooks + MCP. Owned Netumo already monitors; 0 reviews, vendor founded 2026.'),
 'salesblink': dict(functions=['smb_outreach', 'lead_db'], runtime='cloud', credit_model='monthly_refill', credit_note='2,000 AI credits/mo, 50,000 sends at 1 code',
      verdict='Skip', audited='2026-12-03', audit_note='Cold-email automation (AI sequences, warmup, verification). The AppSumo deal ENDED Nov 30 2026 (live page Dec 3: has_ended=true); owned LeadRocks/SendFox cover the rest.'),
 'fliplinkme': dict(functions=['landing_pages', 'short_links'], runtime='cloud', credit_model='feature_license', credit_note='100 flipbooks at Plan 1',
      verdict='Watch', audited='2026-12-03', audit_note='Turns PDFs into branded, shareable flipbooks with lead capture, analytics and embeds; API on every plan. Not SMB outreach (regex mis-tag). Nice delivery format for digital products/lead magnets, but $129 for a nice-to-have.'),
 'brilliant-directories': dict(functions=['affiliate_directory', 'lms_hosting'], runtime='cloud', credit_model='feature_license', credit_note='1 site; 250 members and 50 instant business records at T1',
      verdict='Watch', audited='2026-12-03', audit_note='Hosted directory and membership-site builder (members, paid listings, digital downloads, email); 911 reviews at 4.94, vendor since 2009. A niche local directory is a real passive stream, but API/MCP/webhooks only from Tier 5 ($499), so bots cannot run it cheaply. Ends Dec 4 2026.'),
 'pointics': dict(functions=['embeddable_widget'], runtime='hybrid', credit_model='feature_license', credit_note='3 site activations at T1',
      verdict='Watch', audited='2026-12-03', audit_note='WordPress/WooCommerce loyalty plugin (points, referrals, VIP tiers). Only matters if a Woo store exists; 1 review, vendor founded Aug 2026.'),
 'darvix-ai': dict(functions=['ai_business_agent', 'chatbot_builder'], runtime='cloud', credit_model='monthly_refill', credit_note='150 AI credits/mo at T1',
      verdict='Watch', audited='2026-12-03', audit_note='Six AI "employees" that run an SMB website chat, bookings, inbox and campaigns. Not review management (regex mis-tag). 150 credits/mo is thin; 0 reviews, vendor founded Jun 2026; overlaps brainer.ceo.'),
 'prycheck': dict(functions=['watch_alert'], runtime='local_only', credit_model='feature_license', credit_note='1 computer per code',
      verdict='Skip', audited='2026-12-03', audit_note='Desktop scanner that shows which AI tools can reach files, screen, mic and keys on a Mac/PC. The API/MCP hit is the text it scans for (API keys, MCP configs), not an API it offers. Personal security utility, no bot or income use.'),
 'clientcee-all-in-one-crm-for-agencies': dict(functions=['ops_ticketing', 'smb_outreach'], runtime='cloud', credit_model='feature_license', credit_note='1 team member at Solo',
      verdict='Watch', audited='2026-12-03', audit_note='Agency CRM: leads, proposals, contracts, projects and invoicing, driven from Claude/ChatGPT over MCP. Overlaps owned Nifty; 0 reviews.'),
 'formly-forms-surveys-quizzes': dict(functions=['landing_pages'], runtime='cloud', credit_model='monthly_refill', credit_note='unlimited forms/responses, 50 AI forms/mo at 1 code',
      verdict='Watch', audited='2026-12-03', audit_note='Form/survey/quiz builder with logic and payments; MCP stated as coming. Not SMB outreach (regex mis-tag). Overlaps owned MetaSurvey. Ends Dec 4 2026.'),
 'ranktide': dict(functions=['seo_keyword_backlink', 'gbp_local_rank'], runtime='cloud', credit_model='byok', credit_note='BYOK or credits at cost ($1 per 1,000); 1,000 welcome credits; API from Growth ($149), white-label from Pro ($279)',
      verdict='Watch', audited='2026-12-03', audit_note='SEO + AI-search visibility tracker built on OpenSEO: rank tracking, Google Maps grid, audits, content briefs, white-label reports. Fits a local rank/SEO report offer, but API needs $149, white-label $279, usage is pay-at-cost, and only 4 reviews (vendor Jul 2026).'),
 'firmadev': dict(functions=['backend_builder'], runtime='cloud', credit_model='unclear_capacity', credit_note='pay-per-envelope pricing on the vendor; AppSumo row shows the per-envelope rate as "No"',
      verdict='Watch', audited='2026-12-03', audit_note='E-signature API (send/sign contracts by API or no-code, white-label signing, eIDAS). Useful plumbing for a productized service contract flow; deal terms on envelope volume are unclear; 2 reviews.'),
 'ai-content-writer': dict(functions=['autoblog_publish', 'content_writing'], runtime='hybrid', credit_model='byok', credit_note='BYOK (OpenAI/Gemini/Claude/OpenRouter keys); 1 site at PERSONAL',
      verdict='Watch', audited='2026-12-03', audit_note="WordPress auto-blogging plugin: topic research, autopilot campaigns, SEO-plugin integration, AI images. Runs on James's own WP hosting with his own AI keys; 0 reviews; WPAutoBlog (Buy) already covers this function."),
 'quotebeacon': dict(functions=['embeddable_widget', 'gbp_local_rank'], runtime='cloud', credit_model='monthly_refill', credit_note='300 leads per site per month, 1 website at 1 code; white-label at higher codes',
      verdict='Watch', audited='2026-12-03', audit_note='Instant price-estimate widget for trade websites: visitors get a price range in 30 seconds and you get the lead with job details; Zapier/webhooks. A good lead-capture piece for rank-and-rent sites or a tire-quote widget for RTM, but 1 review and a vendor founded Nov 2026.'),
}
for _s, _o in OVR_AUDIT_2026_12_03.items():
    OVR[_s] = dict(OVR.get(_s, {}), **_o)

# v8.1: hand-read mis-tags. A deal whose regex function tag is wrong on a read of its own card_description is forced to 'other' (Watch) until hand-tagged.
# format: slug -> what it actually is (source: stored deal JSON card_description, read Dec 1 2026)
MISTAG = {}
