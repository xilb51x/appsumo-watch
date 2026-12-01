"""taxonomy_v8.py - deterministic lookup tables for v8 (no AI/model calls).
FUNC  : functional capability tags (what a tool DOES), used for both deals and owned tools. Replaces AppSumo-subcategory pools (bug 1).
STREAMS: passive-income models a deal can enable even if James has not started them (POTENTIAL_STREAM, bug 10).
"""
import re
I = re.I
# ordered by specificity: the first match on the deal's headline text is its primary function
FUNC = [
 ('gbp_local_rank',      r'google business profiles?|\bgbp\b|google maps? (rank|grid)|local rank|map pack|grid rank|local seo'),
 ('missed_call_textback', r'text[- ]?back|missed[- ]call text|sms (follow-?ups?|automation)|two-way (sms|text)'),
 ('ai_phone_agent',      r'phone (receptionist|agent|calls?)|missed calls?|answers? (the )?(phone|calls)|ai receptionist|voice agent'),
 ('ebay_listing',        r'\bebay\b'),
 ('etsy_pod',            r'\betsy\b|print[- ]on[- ]demand|\bpod\b|\bstl\b (files?|models?)|3d[- ]print\w*|printables?|digital (downloads?|products?) (for|on) etsy'),
 ('gig_fulfillment',     r'fiverr|upwork|freelanc\w+ (gigs?|marketplace)|(seo|website|site|social media|competitor) audits?|audit reports?|white[- ]?label reports?|data (cleanup|cleaning)|report generators?'),
 ('review_mgmt',         r'review (management|requests?|replies|responses|monitor\w*|generation)|reputation (management|monitor\w*)|reply to (google )?reviews|collect\w* reviews'),
 ('smb_outreach',        r'cold (email|outreach)|outreach (automation|campaigns?|sequences?)|email (finder|verification)|lead (gen\w*|discovery)|prospect\w* (for|and) (outreach|email)|local business(es)? (leads?|outreach)'),
 ('ops_ticketing',       r'ticket(s|ing)?\b|issue (tracking|tracker|reporting)|help ?desk|checklists?|work orders?|maintenance requests?|incident (reporting|management)|inspections?'),
 ('inventory_tracking',  r'inventory|stock (levels?|control|tracking)|barcodes?|warehouse|asset tracking|purchase orders?|reorder(ing)?'),
 ('sop_dashboards',      r'\bsops?\b|standard operating procedures?|multi-?location|multi-?store|franchise|shift (scheduling|management)|employee (scheduling|training|onboarding)|ops dashboards?|operations (dashboards?|management)|kpi dashboards?|store (operations|management)'),
 ('watch_alert',         r'monitor\w* (your )?(websites?|prices?|changes?|competitors?|mentions?|uptime|rankings?)|(price|change|uptime|brand|mention|rank|stock) (tracker|tracking|monitor\w*|alerts?)|get (alerted|notified)|alerts? (when|on|for)|website change'),
 ('embeddable_widget',   r'embed\w* widgets?|widgets? (for|on) (your )?(website|site)|embeddable|review widgets?|chat ?widget|booking widget'),
 ('data_feed',           r'data feeds?|\bcomps\b|price (history|data|feed|comparison)|market data|datasets?\b|scraped data'),
 ('affiliate_directory', r'affiliate (sites?|links?|products?|marketing|programs?)|directory (site|builder|software)|niche (sites?|directory)|listing (site|directory)'),
 ('faceless_video',      r'faceless|short[- ]form videos?|\bshorts\b|\breels\b|tiktok|carousels?|text[- ]to[- ]video|ai video (generator|maker)|video (generator|maker)|viral videos?|clip\w* (long )?videos?'),
 ('nag_automation',      r'workflow automation|automate (repetitive|recurring|manual|boring|routine) (tasks?|work)|no-code automation|scheduled (tasks|reports)|recurring (tasks|reminders)|automatic reminders?'),
 ('web_to_app_wrapper',  r'(websites?|wordpress|shopify|woocommerce|web ?sites?|stores?) (in)?to (native )?(mobile |android and ios |ios and android )?apps?|convert\w* .{0,30}(sites?|stores?) .{0,25}apps?'),
 ('mobile_app_builder',  r'react native|testflight|(build|create|generate|ship|publish)\w* .{0,40}(ios|android|mobile|native) apps?|(ai|no-code) (mobile )?app builder|apps? to (the )?(app store|google play)'),
 ('course_ai_production',r'(ai|generate[sd]?|create[sd]?|build[s]?|turn[s]?) .{0,40}(courses?|lessons?)\b.{0,80}(quiz|video|avatar|tutor|voice)|ai tutor|course (creator|generator|authoring)'),
 ('lms_hosting',         r'\blms\b|course hosting|unlimited (# of )?courses|course members|membership (site|area|features)|scorm|learning management'),
 ('book_writer',         r'\b(e-?books?|kdp|book (writer|writing|generator|covers?)|audiobooks?|(non)?fiction books?|manuscripts?)\b'),
 ('autoblog_publish',    r'auto-?blog\w*|blog autopilot|auto-?publish\w*|publish\w* (straight |directly )?to (your )?wordpress|wordpress rest|schedul\w+ (and )?publish\w*'),
 ('render_api',          r'html(,| or| and)? (url|markdown|templates?)?.{0,40}(to|into) (png|jpe?g|webp|pdf|images?)|pdf generation|render\w* api|\bog images?|open graph'),
 ('private_llm_api',     r'openai-compatible|fine-?tun\w+ (your own |a )?(ai |llm |language )?models?|\brag\b|private ai|llm api|hosted (ai|llm) models?'),
 ('browser_rpa',         r'browser automation|\brpa\b|taskbots?|web scraping|scrapers?'),
 ('ai_business_agent',   r'ai (team|employees?|ceo|co-?founder|workforce)|autonomous (ai )?agents?|runs? (your|a) business|plans?, builds? and hosts?|builds? and hosts?'),
 ('storefront_builder',  r'(build|create|launch|design)\w* .{0,30}(online )?(stores?|storefronts?|shops?)\b|e-?commerce (store|site) builder|ai store builder|dropship\w*'),
 ('social_trend_radar',  r'go(es)? viral|viral(-| )(posts?|content|radar|explorer)|trend(ing)? (radar|alerts|posts?|content)|posts growing fastest'),
 ('social_scheduler',    r'schedul\w+ (social )?posts?|social media (scheduler|scheduling|posting|management)|auto-?post\w*'),
 ('ad_intel',            r'competitor(s\'?)? ads|ad (library|spy|intelligence)|ads? (tracking|monitor\w*)'),
 ('ads_manager',         r'(meta|facebook|google) ads (manager|campaigns?)|runs? (and adjusts )?(meta )?ads'),
 ('lead_db',             r'b2b (contacts?|leads?|data|profiles)|gtm data|verified (work )?(emails?|phones?)|lead (database|lists?|finder)|contact database|people and compan(y|ies) profiles'),
 ('backend_builder',     r'\bbackend\b|xano|api builder|visual endpoints?|no-code (api|database)'),
 ('landing_pages',       r'landing pages?|sales funnels?|funnels?|sales pages?|website builder|page builder'),
 ('design_assets',       r'illustrations?|\bsvg\b|icon (sets?|library)|mockups?|stock (photos?|images?|footage)'),
 ('prompt_tool',         r'prompt (improver|library|optimi\w+|generator|engineer\w*)|better prompts'),
 ('marketing_workflows', r'\bicp\b|\bvsl\b|webinar scripts?|marketing (workflows?|playbooks?)'),
 ('chatbot_builder',     r'chatbot builder|ai chatbots?|support (bot|agent)'),
 ('short_links',         r'short links?|url shortener|branded links?|qr codes?'),
 ('content_writing',     r'ai writ\w+|copywrit\w+|seo (articles?|content|blog)|blog posts?|long-?form content'),
 ('seo_keyword_backlink',r'keyword research|backlinks?|on-page seo|content optimi\w+|serp'),
]
FUNC = [(k, re.compile(v, I)) for k, v in FUNC]

# Verified owned-tool corrections (bug 9). Source: cart-due-diligence-2026-12-01.md + capabilities.csv plan_limits.
OWNED_FUNC_ADD = {'FlexiFunnels': {'landing_pages', 'lms_hosting'}}          # T4: unlimited courses, 25,000 course members
OWNED_FUNC_DROP = {'FlexiFunnels': {'course_ai_production'}}               # hosts courses; does NOT produce them

# capabilities.csv active-status filter (bug 8)
INACTIVE_RX = re.compile(r'license (status )?inactive|codes? expired (before|unredeemed|unactivated)|all codes expired|expired unactivated|site did not load|not owned', I)
INACTIVE_USEFULNESS = {'Not owned', 'None'}

# POTENTIAL_STREAM catalog (bug 10). base = how scalable/passive the income model is once built (0-5), judged per model, not per deal.
# build_once: the asset earns after a one-off build (UI-driven setup is OK). client: needs selling to / serving clients (penalised).
STREAMS = [
 # needs: {function tag: base 0-5 when that tag is the deal's PRIMARY function}; a stream reached only via a secondary tag gets best base - 1.5.
 # group = opportunity bucket in reports. build_once: earns after a one-off UI build. client: hands-on client work (-1 unless resale signals, see below).
 # requires: 'resale' = stream only active if the deal has white-label/sub-account/unlimited-client/self-serve signals; 'no_resale' = fallback when it has none.
 dict(id='local_rank_and_rent', group='smb_whitelabel', needs={'gbp_local_rank': 4.0}, build_once=False, client=False,
      model='Rank-and-rent / owned local lead-gen sites; own-use GBP rank tracking + auto replies',
      path='MCP + AI agent tracks Maps grids, posts GBP updates, answers reviews on schedule; bot reads ranks via MCP'),
 dict(id='white_label_saas_ladder', group='smb_whitelabel', requires='resale', build_once=False, client=False,
      needs={'gbp_local_rank': 4.0, 'ai_phone_agent': 3.5, 'missed_call_textback': 3.5, 'review_mgmt': 3.5, 'smb_outreach': 3.5, 'ad_intel': 3.0, 'ads_manager': 3.0,
             'social_scheduler': 3.0, 'ai_business_agent': 3.5, 'embeddable_widget': 3.5},
      model='Self-serve white-label SaaS / value ladder: e.g. $49/mo unlimited-location local SEO tracking on a white-label URL, upsell automated web / content / review-reply / receptionist packages',
      path='Customer self-signs on the white-label portal; bots run reports, alerts, replies and upsell sequences; human only for exceptions'),
 dict(id='white_label_service_resale', group='smb_whitelabel', requires='no_resale', needs={'ai_phone_agent': 3.0, 'ad_intel': 2.5}, build_once=False, client=True,
      model='Hands-on resale to local businesses (no white-label / self-serve tier found)',
      path='Needs manual client acquisition and service; penalised'),
 dict(id='smb_productized_marketing', group='smb_outreach', build_once=False, client=False,
      needs={'smb_outreach': 4.0, 'lead_db': 3.0, 'review_mgmt': 3.5, 'missed_call_textback': 3.5, 'ai_phone_agent': 3.0, 'ads_manager': 3.0, 'gbp_local_rank': 3.5},
      model='Automated SMB outreach + productized monthly marketing (lead discovery -> verified outreach -> automated audit / fix-it funnel -> SEO/social/ads/review/receptionist package)',
      path='Bots find and verify leads, send compliant outreach, run the audit funnel, deliver the monthly package through white-label portals. Flag: cold email needs consent/CAN-SPAM handling'),
 dict(id='fiverr_gig_fulfillment', group='marketplace', build_once=False, client=False,
      needs={'gig_fulfillment': 3.5, 'render_api': 3.0, 'seo_keyword_backlink': 2.5, 'content_writing': 2.5, 'design_assets': 2.5, 'faceless_video': 3.0, 'book_writer': 2.5, 'private_llm_api': 2.5},
      model='Automated Fiverr/Upwork gigs: audits, reports, graphics, copy, video, data cleanup, SEO checks fulfilled by bots',
      path='Order intake -> bot runs the tool by API/MCP -> delivers report/asset; human only for QA. Flag: marketplace AI-disclosure rules'),
 dict(id='etsy_pod_products', group='marketplace', needs={'etsy_pod': 4.0, 'design_assets': 2.5, 'storefront_builder': 3.0}, build_once=True, client=False,
      model='Etsy digital / print-on-demand / STL products generated and listed by bots',
      path='Generate -> mockup -> list through API; marketplace handles delivery. Flag: AI disclosure and resale-licence checks'),
 dict(id='ebay_listing_comps', group='marketplace', needs={'ebay_listing': 4.0, 'data_feed': 2.5}, build_once=False, client=False,
      model='eBay listing / repricing / comps automation',
      path='Bots pull comps, price, list and reprice on schedule'),
 dict(id='faceless_media', group='faceless_social', build_once=False, client=False,
      needs={'faceless_video': 4.0, 'social_scheduler': 3.5, 'social_trend_radar': 3.0},
      model='Faceless short-form video / carousel / viral-content engines pushing affiliate links, products or ad/view revenue',
      path='Trend radar -> script -> video/carousel -> scheduler publishes; affiliate link or product in bio/caption'),
 dict(id='watch_alert_subscriptions', group='watch_widget_data', needs={'watch_alert': 4.0, 'ad_intel': 3.0, 'social_trend_radar': 3.0}, build_once=False, client=False,
      model='Automated "watch & alert" subscriptions (price / competitor / mention / change alerts sold as a monthly feed)',
      path='Scheduled API/MCP pulls -> alert digest -> email/SMS to subscriber; no human step'),
 dict(id='embeddable_smb_widgets', group='watch_widget_data', needs={'embeddable_widget': 3.5, 'review_mgmt': 3.0}, build_once=True, client=False,
      model='Embeddable SMB widgets (review, booking, chat) sold as a low-price subscription',
      path='One build, embed snippet per customer, automated billing/onboarding'),
 dict(id='data_comps_feeds', group='watch_widget_data', needs={'data_feed': 3.5, 'lead_db': 3.0, 'ad_intel': 2.5}, build_once=False, client=False,
      model='Paid data / comps / lead-list feeds served by API or scheduled export',
      path='API/MCP pulls -> cleaned dataset -> subscription delivery. Flag: data licence and verified-email compliance'),
 dict(id='consumer_mobile_app', group='apps_courses_sites', needs={'mobile_app_builder': 4.0}, build_once=True, client=False,
      model='Subscription / ad-supported consumer apps (Vigil-type)',
      path='Generate app -> cloud builds -> stores; RevenueCat subscriptions; bots ship updates via MCP/source'),
 dict(id='site_to_app_wrapper', group='apps_courses_sites', needs={'web_to_app_wrapper': 2.5}, build_once=True, client=False,
      model='Wrap an owned content site/store as an app for an extra install channel', path='Point at an existing site; app syncs content automatically'),
 dict(id='ai_course_products', group='apps_courses_sites', needs={'course_ai_production': 4.0, 'lms_hosting': 2.0}, build_once=True, client=False,
      model='Evergreen AI-produced courses / digital training products',
      path='Feed docs/YouTube -> AI course (video, voice, quiz, tutor) -> sell via FlexiFunnels/Stripe; tutor answers learners'),
 dict(id='affiliate_directory_sites', group='apps_courses_sites', needs={'affiliate_directory': 4.0, 'autoblog_publish': 4.0}, build_once=False, client=False,
      model='Programmatic / affiliate / directory sites (auto-published content + affiliate links)',
      path='Keyword research -> article/listing -> scheduled publish; affiliate links monetise'),
 dict(id='kdp_publishing', group='apps_courses_sites', needs={'book_writer': 3.5}, build_once=True, client=False,
      model='KDP / ebook / audiobook royalties', path='Generate manuscript + cover + metadata -> upload; royalties recur'),
 dict(id='micro_saas_hosted_api', group='micro_saas_ai', needs={'render_api': 3.5, 'private_llm_api': 3.5, 'backend_builder': 3.5}, build_once=True, client=False,
      model='Micro-SaaS / paid API wrapper / generated PDF & image products',
      path='Bots call the hosted API; wrap it in a paid endpoint, template shop or document generator'),
 dict(id='ai_run_niche_business', group='micro_saas_ai', needs={'ai_business_agent': 4.0, 'storefront_builder': 4.0}, build_once=False, client=False,
      model='AI-run niche businesses / stores (site, SEO, social, ads run by agents)',
      path='Agent plans, builds, hosts and markets on a heartbeat; human approves spend only'),
 # ---- RTM_OPS: Thomas Tire / East Coast Ready to Mount. Not a side hustle: value = hours saved / store issues prevented. ----
 dict(id='rtm_issue_ticketing', group='rtm_ops', ops=True, needs={'ops_ticketing': 4.0}, build_once=True, client=False,
      model='RTM_OPS: in-store issue tracking, ticketing, checklists, inspections, work orders',
      path='Staff log issues/checklists on phone; bot triages, nags owners, escalates overdue items'),
 dict(id='rtm_inventory', group='rtm_ops', ops=True, needs={'inventory_tracking': 4.0}, build_once=True, client=False,
      model='RTM_OPS: inventory / stock tracking, reorder alerts, purchase orders across locations',
      path='Counts or POS sync -> low-stock alerts -> bot drafts reorder'),
 dict(id='rtm_sop_dashboards', group='rtm_ops', ops=True, needs={'sop_dashboards': 3.5}, build_once=True, client=False,
      model='RTM_OPS: SOPs, training, multi-location dashboards and management monitoring',
      path='One dashboard per store/KPI; bot posts a daily exceptions digest to management'),
 dict(id='rtm_store_monitoring', group='rtm_ops', ops=True, needs={'watch_alert': 3.5}, build_once=True, client=False,
      model='RTM_OPS: monitoring and alerts (site/uptime/price/review) for the shops',
      path='Scheduled checks -> alert to manager phone'),
 dict(id='rtm_oneoff_automation', group='rtm_ops', ops=True, needs={'nag_automation': 3.5, 'browser_rpa': 2.0}, build_once=True, client=False,
      model='RTM_OPS: one-off automations for nagging recurring tasks (reminders, reports, data entry)',
      path='Cloud workflow/scheduler runs the chore; no PC runtime'),
]
ENABLER = {'browser_rpa', 'prompt_tool', 'chatbot_builder', 'marketing_workflows', 'content_writing', 'seo_keyword_backlink',
           'landing_pages', 'lms_hosting', 'short_links', 'ads_manager'}   # plumbing, not an income stream by itself -> POTENTIAL 1.0
GROUP_LABEL = {'smb_whitelabel': 'Self-serve SMB / white-label SaaS', 'smb_outreach': 'Automated SMB outreach + productized marketing',
               'marketplace': 'Marketplace gigs / Etsy / eBay', 'faceless_social': 'Faceless social & traffic', 'watch_widget_data': 'Watch & alert / widgets / data feeds',
               'apps_courses_sites': 'Apps / courses / affiliate & directory sites', 'micro_saas_ai': 'Micro-SaaS & AI-run businesses', 'rtm_ops': 'RTM_OPS (Thomas Tire / East Coast RTM)'}
# resale detection (tier rows + plan names), see score_v8.resale_info
STRONG_RESALE_KEY = re.compile(r'white[- ]?label (rank tracker )?(url|portal|dashboard|domain|app|site|agent)|agency dashboard|sub-?accounts?|client (portal|accounts?|dashboard|workspaces?)|reseller|resell|own domain and email', I)
WEAK_RESALE_KEY = re.compile(r'white[- ]?label|agency (license|plan|dashboard|tier)', I)
UNLIMITED_CLIENT_KEY = re.compile(r'locations?|businesses|clients?|brands?|stores?|workspaces?|sub-?accounts?|profiles?', I)
SELF_SERVE_TEXT = re.compile(r'self-serve|self serve|automated onboarding|client(s)? can (sign up|onboard|self)|white[- ]?label (portal|dashboard|url|domain)|resell(er)?|sub-?accounts?', I)
OPS_FIT = re.compile(r'multi-?location|multi-?store|franchise|locations?\b|store managers?|field (teams?|staff)|frontline|mobile app|shop floor|shifts?', I)

ASSET = {   # carried over from v7 (PRODUCE lens)
 'ebook/book': r'\b(e-?books?|kdp|audiobooks?|books?)\b', 'video': r'\b(videos?|shorts|reels|youtube|faceless)\b',
 'audio/voice': r'\b(podcasts?|voice ?overs?|text[- ]to[- ]speech|tts|music|songs?)\b',
 'images/design': r'\b(images?|graphics|illustrations?|logos?|art(work)?|print[- ]on[- ]demand|pod|mockups?|stickers?|printables?)\b',
 'site/store/app': r'\b(websites?|landing pages?|online stores?|storefronts?|directory|directories|web ?apps?|mobile apps?|no-code app|funnels?)\b',
 'course/membership': r'\b(online courses?|course builder|lms|memberships?|digital products?|courses?)\b',
 'content/seo': r'\b(blog posts?|articles?|seo content|programmatic|auto-?blog|newsletters?)\b',
 'templates/assets': r'\b(templates?|stock (photos?|footage|media)|fonts?|presets?)\b', 'agent/chatbot': r'\b(ai agents?|chatbots?|gpts?|assistants?)\b'}
ASSET = {k: re.compile(v, I) for k, v in ASSET.items()}

# capabilities.csv capability_pool -> v8 function tags (owned side); regex on key_features adds the rest
POOL2FUNC = {'ai_writing': {'content_writing'}, 'seo_keywords': {'seo_keyword_backlink'}, 'landing_pages': {'landing_pages'}, 'books_ebooks': {'book_writer'},
 'social_posting': {'social_scheduler'}, 'Social posting': {'social_scheduler'}, 'scraping_data': {'browser_rpa'}, 'lead_data': {'lead_db'}, 'ads_mgmt': {'ads_manager'},
 'automation_glue': set(), 'ai_chat_agents': {'chatbot_builder'}, 'qr_links': {'short_links'}, 'stock_media': {'design_assets'}, 'phone_sms': set()}
# infra James already runs outside AppSumo (t62u stack + connected accounts); counted as owned for overlap only
OWNED_EXTRA = [('NoCodeBackend', {'backend_builder'}), ('Supabase', {'backend_builder'}), ('Cloudflare Workers/D1', {'backend_builder'}),
               ('Netlify/Vercel hosting', {'landing_pages'}), ('Notte', {'browser_rpa'}), ('GitHub Actions', set())]
