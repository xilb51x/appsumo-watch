"""overrides_v8.py - verified-facts layer (same role as v7 judgments.ASSIGN). Only facts the regex layer cannot read reliably.
Every entry cites its source: CDD = /workspace/appsumo/reports/cart-due-diligence-2026-12-01.md (live pulls Dec 1 2026, 12:57-1:02 PM ET).
Keys: functions (primary first), runtime, credit_model (+credit_note), self_running_agent, route_by_tier (list of kind-sets, cheapest tier first).
New deals get NO override: they run on the regex layer and are labelled 'regex' in the output.
"""
OVR = {
 # bug 1: functional tags (what the tool does), replacing AppSumo subcategory pools
 'local-rank-tracker': dict(functions=['gbp_local_rank', 'review_mgmt', 'ai_business_agent'], resale_note='each customer GBP needs manager access (founder, CDD s2); T5 keywords 1,000 account-wide, 15,000 AI credits/mo; white-label tracker URL is T5 only'),                     # CDD s2: GBP/Maps grid rank, listing protection, AI agent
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

# v8.1: hand-read mis-tags. A deal whose regex function tag is wrong on a read of its own card_description is forced to 'other' (Watch) until hand-tagged.
# format: slug -> what it actually is (source: stored deal JSON card_description, read Dec 1 2026)
MISTAG = {}
