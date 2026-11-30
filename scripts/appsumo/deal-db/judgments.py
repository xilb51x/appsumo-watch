"""Hand judgments for the AppSumo rubric. Edited by Grok Bot (executor) 2026-10-25.
THEMES give the stack-level judgment (owned overlap, gap, passive fit, bots, side-hustle);
ASSIGN maps every slug to a theme plus a deal-specific note; OVR overrides any criterion
with a hand-written (score, reason) after reading the deal page."""

T = lambda s, r: (s, r)
THEMES = {
 'course': dict(label='Course / ebook / video lesson', owned=[], gap=T(0, 'Learning content, not a tool: adds no capability to the bot stack'),
   passive=T(0, 'Must be watched/read by James; automates nothing'), bots=[], sh=T(1, 'Knowledge only; no passive income mechanism by itself')),
 'course_mkt': dict(label='Marketing/business course or template pack', owned=[], gap=T(0, 'Marketing know-how he already has after 15 years in digital marketing'),
   passive=T(0, 'Must be consumed manually; automates nothing'), bots=['Marketing'], sh=T(0, 'Mostly freelance/agency playbooks = hands-on client services (do not count)')),
 'templates_canva': dict(label='Design template pack', owned=['Canva connector (user-Canva)', 'Presenti AI', 'Followr'], gap=T(1, 'Templates are nice-to-have; Canva + Followr AI media already produce social graphics'),
   passive=T(1, 'Each design is manual editing work'), bots=['Marketing'], sh=T(1, 'Template licenses normally forbid resale; usable only inside his own products')),
 'ai_writing': dict(label='AI writing', owned=['Followr', 'Vocable AI', 'HelloScribe', 'GetGenie', 'Bramework', 'Katteb', 'Wordplay', 'WordHero', 'Thundercontent'],
   gap=T(0, 'AI writing is his deepest pool (~4.15M verified words/month across owned tools)'), passive=T(2, 'Writers need prompting/review; only API/scheduled tools run unattended'),
   bots=['Marketing', 'Side Hustle'], sh=T(1, 'Content for his own funnels only; done-for-you content was ruled NO-GO')),
 'autoblog': dict(label='AI auto-blogging to WordPress', owned=['GetGenie', 'Bramework', 'Vocable AI', 'URL-Monitor'], gap=T(1, 'Auto-publishing to WordPress already possible via Vocable MCP / GetGenie / Bramework; indexing via URL-Monitor'),
   passive=T(4, 'Scheduled auto-publish runs unattended once set up'), bots=['Marketing', 'Side Hustle'],
   sh=T(2, 'Affiliate auto-blog is passive, but Google scaled-content-abuse policy makes AI-only sites risky; no confirmed WordPress site')),
 'books': dict(label='AI book writing', owned=['First Book ai', 'youbooks'], gap=T(0, 'First Book ai T4 already gives 20 full books/month plus youbooks 200k credits/month'),
   passive=T(2, 'Books need human editing before KDP'), bots=['Side Hustle'], sh=T(2, 'KDP/ebook products are passive, but already covered by owned tools')),
 'tts': dict(label='Text-to-speech / voiceover', owned=['Auto Speech Pro (dead, rated None)', 'Steve.AI (in-video voiceover)', 'NinjaTools'],
   gap=T(2, 'No live standalone TTS/voiceover tool in the stack (Auto Speech Pro is rated None)'), passive=T(3, 'Batch narration can run with little attention; most are web apps, not APIs'),
   bots=['Marketing', 'Side Hustle'], sh=T(2, 'Audiobook editions of First Book ai titles / faceless video narration are product angles, not services')),
 'music': dict(label='Music / SFX library', owned=['finetuning', 'Persona Music', 'Beatoven.ai', 'NinjaTools'], gap=T(0, 'finetuning API alone gives 5,000 generations/month plus a licensed library (Persona Music)'),
   passive=T(2, 'Library downloads are manual'), bots=['Marketing'], sh=T(1, 'Background music for his own videos only')),
 'audio_edit': dict(label='Audio/video editor', owned=['FlexClip', 'QuickReel'], gap=T(1, 'Editing is covered by FlexClip/QuickReel'), passive=T(1, 'Hands-on editing'), bots=['Marketing'], sh=T(0, 'No passive angle')),
 'image_gen': dict(label='AI image generation', owned=['PhotoGPT AI', 'Followr', 'MagicFit', 'SUPERMACHINE', 'NinjaTools', 'Airbrush'], gap=T(0, '~21,400 image credits/month already owned'),
   passive=T(2, 'Prompting/curation is manual; no API in most tiers'), bots=['Marketing', 'Side Hustle'], sh=T(1, 'Covered by owned tools for POD/Etsy drafts')),
 'image_edit': dict(label='Photo editing (background, upscale, watermark, colorize)', owned=['PhotoGPT AI (upscaling)', 'Depositphotos (background removal, one-time credits)', 'MagicFit'],
   gap=T(2, 'Partial: upscaling owned; batch background removal/watermarking for card photos is not a dedicated owned tool'), passive=T(2, 'Batch jobs still need uploads unless there is an API'),
   bots=['COMC Manager', 'Cardsmith eBay bot', 'Side Hustle'], sh=T(1, 'Helps his own card/Etsy listings; not a service')),
 'image_api': dict(label='Image/PDF templating API', owned=['Canva connector (manual autofill only)'], gap=T(3, 'No owned image-templating API: bots cannot render listing/pin/OG graphics from data unattended today'),
   passive=T(4, 'API renders images from JSON with no human in the loop'), bots=['Marketing', 'Cardsmith eBay bot', 'Side Hustle', 'Technology'],
   sh=T(2, 'Could auto-render Pinterest pins / listing graphics for his own Etsy, COMC and eBay listings (product use, not a service)')),
 'stock_media': dict(label='Stock photos/video/vectors', owned=['Depositphotos (100 one-time credits)', 'Generated Photos'], gap=T(1, 'Light: only one-time stock credits owned, but AI image tools cover most needs'),
   passive=T(1, 'Manual search/download'), bots=['Marketing'], sh=T(1, 'Stock licenses usually bar resale/POD use')),
 'design_assets': dict(label='Icons/illustrations/assets', owned=['Canva connector', 'Depositphotos'], gap=T(0, 'Canva library covers icons/illustrations'), passive=T(1, 'Manual'), bots=['Marketing'], sh=T(0, 'No passive angle')),
 'design_tool': dict(label='Design / branding tool', owned=['Canva connector', 'Presenti AI', 'Claritee', 'MagicFit'], gap=T(0, 'Canva + owned AI image tools cover design'), passive=T(1, 'Manual design work'), bots=['Marketing'], sh=T(0, 'Branding for clients = service (does not count)')),
 'video': dict(label='Video creation', owned=['Followr Studio', 'MagicFit', 'QuickReel', 'FlexClip', 'Steve.AI', 'NinjaTools', 'Inksprout'], gap=T(0, '~7,400 AI video credits/month + FlexClip already owned'),
   passive=T(2, 'Video tools need scripting/review'), bots=['Marketing'], sh=T(1, 'Covered by owned video tools')),
 'video_host': dict(label='Video hosting/player', owned=['FlexClip (1 TB hosting)', 'QuickReel'], gap=T(1, 'Hosting covered by FlexClip/YouTube'), passive=T(2, 'Set-and-forget hosting'), bots=['Marketing'], sh=T(0, 'No passive angle')),
 'video_util': dict(label='Video utility (recorder/downloader/blur)', owned=['FlexClip', 'QuickReel'], gap=T(1, 'Minor utility'), passive=T(1, 'Manual desktop/browser utility'), bots=['Marketing', 'Technology'], sh=T(0, 'No passive angle')),
 'social_sched': dict(label='Social scheduling', owned=['Followr', 'Followr Studio', 'QuickReel', 'Vocable AI'], gap=T(0, 'Followr already gives unlimited scheduled posts and 310 social sets'),
   passive=T(3, 'Scheduling is passive once queued'), bots=['Marketing'], sh=T(1, 'Done-for-you social content was ruled NO-GO')),
 'pinterest': dict(label='Pinterest automation', owned=['Followr (Pinterest publishing)'], gap=T(1, 'Followr already publishes to Pinterest; this adds feed-to-pin automation'),
   passive=T(4, 'Feed-driven pinning runs unattended'), bots=['Marketing', 'Side Hustle'], sh=T(2, 'Drives traffic to his own Etsy/affiliate pages (product use)')),
 'social_engage': dict(label='Social listening / engagement', owned=['replient.ai', 'ConversAI', 'X connector'], gap=T(1, 'Partially covered by replient + X connector'), passive=T(2, 'Replies need review'), bots=['Marketing'], sh=T(0, 'Engagement services = hands-on')),
 'influencer': dict(label='Influencer / creator marketplace', owned=['Influencify'], gap=T(0, 'Influencify owned; no campaign budget'), passive=T(0, 'Outreach and campaign management are hands-on'), bots=['Marketing'], sh=T(0, 'Hands-on')),
 'email_mkt': dict(label='Email marketing', owned=['SendFox T1 (API, 5,000 contacts)', 'Kit connector', 'FlexiFunnels', 'Pagemaker'], gap=T(0, 'Launch stack is FlexiFunnels + SendFox with $0 new spend'),
   passive=T(3, 'Automations run once built'), bots=['Marketing'], sh=T(1, 'Supports his own launches only; already covered')),
 'cold_email': dict(label='Cold email / outreach', owned=['LeadRocks', 'SendFox'], gap=T(0, 'Outbound sales is not part of his plan'), passive=T(1, 'Outreach needs replies handled by hand'), bots=['Marketing'],
   sh=T(0, 'Lead-gen/outreach services ruled NO-GO in appsumo-service-offers.md')),
 'lead_data': dict(label='Lead data / scraping for leads', owned=['LeadRocks (5,000 credits/month)', 'Influencify', 'BrowserAct', 'Bright Data connector'], gap=T(0, 'Lead data already owned and the use case is ruled out'),
   passive=T(1, 'Lead lists are only useful with hands-on outreach'), bots=['Marketing'], sh=T(0, 'Lead lists are NO-GO (Google Maps terms, TCPA) per Side Hustle')),
 'sms': dict(label='SMS / WhatsApp marketing', owned=['Hushed (2 lifetime numbers)'], gap=T(1, 'No SMS marketing tool owned, but no opted-in list to text'), passive=T(1, 'Needs consented contacts and compliance'), bots=['Marketing'], sh=T(0, 'TCPA risk; no audience')),
 'forms': dict(label='Forms / surveys / quizzes', owned=['MetaSurvey Plan 2 (5,000 responses/month, webhook + MCP)', 'FlexiFunnels forms', 'Pagemaker forms'], gap=T(0, 'MetaSurvey already has webhook + MCP'),
   passive=T(3, 'Forms collect passively'), bots=['Marketing'], sh=T(0, 'No new angle')),
 'landing_store': dict(label='Storefront / funnel / digital product sales', owned=['FlexiFunnels T4', 'Pagemaker T3', 'Claritee'], gap=T(0, 'FlexiFunnels T4 is the checkout (15,000 visits/month + bonus, Stripe/PayPal, webhooks)'),
   passive=T(3, 'Stores sell passively once built'), bots=['Marketing', 'Side Hustle'], sh=T(1, 'Another storefront adds nothing to the FlexiFunnels + SendFox launch stack')),
 'course_platform': dict(label='Course / membership platform', owned=['FlexiFunnels T4', 'Pagemaker T3'], gap=T(0, 'FlexiFunnels can deliver digital products'), passive=T(2, 'Courses sell passively but need content + support'),
   bots=['Side Hustle'], sh=T(1, 'Only if he builds a course; delivery already possible')),
 'community': dict(label='Community / webinar / live meeting', owned=['Nifty', 'Meetgeek'], gap=T(0, 'No need for live events'), passive=T(0, 'Live events and communities require him to show up'), bots=[], sh=T(0, 'Hands-on')),
 'wp_plugin': dict(label='WordPress plugin', owned=['GetGenie (WP plugin)', 'Bramework'], gap=T(0, 'Only useful with a WordPress site, which is not confirmed in his knowledge files'),
   passive=T(3, 'Plugins run passively once installed'), bots=['Technology', 'Marketing'], sh=T(1, 'Only matters if he launches a WP affiliate site')),
 'seo': dict(label='SEO tools', owned=['WriterZen', 'GetGenie', 'Textfocus (MCP, 30 calls/day)', 'ContextMinds', 'Vocable AI (MCP keywords)', 'URL-Monitor', 'Backlink Repository'],
   gap=T(0, 'SEO pool already has 7 tools including two MCP routes'), passive=T(2, 'Audits/rank checks need someone to act on them'), bots=['Marketing'], sh=T(0, 'SEO report service was ruled NO-GO')),
 'analytics': dict(label='Web analytics', owned=['FlexiFunnels analytics', 'JoyQR analytics', 'Two Minute Reports'], gap=T(1, 'No standalone site analytics, but his funnels have built-in stats and GA4 is free'),
   passive=T(3, 'Tracks passively'), bots=['Marketing'], sh=T(0, 'No passive angle')),
 'links_qr': dict(label='Short links / QR / bio links', owned=['JoyQR (60,000 scans/month, 1,000 dynamic codes, bio links)'], gap=T(0, 'JoyQR already covers QR + links + bio pages'),
   passive=T(3, 'Links run passively'), bots=['Marketing'], sh=T(0, 'No new angle')),
 'chatbot': dict(label='AI chatbot / voice agent for websites', owned=['Pickaxe (license inactive)', 'Team-GPT'], gap=T(1, 'He has no site traffic or support load needing a bot'),
   passive=T(3, 'Bots answer unattended once trained'), bots=['Marketing'], sh=T(0, 'Building chatbots for clients is a hands-on service (does not count)')),
 'scheduling': dict(label='Scheduling / booking', owned=['Sidekick Ai', 'Google Calendar connector'], gap=T(0, 'Calendar covered; STR bookings handled by Evolve'), passive=T(2, 'Booking pages are passive'), bots=['Project Manager'], sh=T(0, 'Paid bookings imply hands-on services')),
 'pm': dict(label='Project management / notes / whiteboard', owned=['Nifty (Open API + MCP connected)'], gap=T(0, 'Nifty is connected to the bots via MCP'), passive=T(1, 'PM tools are hands-on'), bots=['Project Manager'], sh=T(0, 'No passive angle')),
 'transcribe': dict(label='Meeting notes / transcription / voice', owned=['Meetgeek (API 100 req/day)', 'Laxis', 'PodNotes', 'RecapioGPT'], gap=T(0, 'Four transcription tools owned'),
   passive=T(1, 'He has few meetings; dictation is hands-on'), bots=['Project Manager'], sh=T(0, 'No passive angle')),
 'automation_glue': dict(label='Automation glue (iPaaS)', owned=['none (Activepieces expired, Pickaxe inactive); free fallback = self-hosted n8n/Activepieces on the box'],
   gap=T(4, 'Fills capability pool 20 (automation glue), which is NOT owned; but self-hosted n8n is a free fallback'), passive=T(5, 'Triggers/actions run unattended'),
   bots=['Technology', 'Marketing', 'Project Manager', 'Deal Watcher'], sh=T(1, 'Plumbing for his own funnels; not a product')),
 'rpa_scrape': dict(label='Browser automation / scraping / RPA', owned=['BrowserAct T1 (20,000 credits/month, API)', 'Notte T1 (100 browser-hours/month, API)', 'Bright Data connector'],
   gap=T(0, 'Scraping pool already has two High API tools'), passive=T(4, 'Scheduled runs are unattended'), bots=['Technology'], sh=T(0, 'Scraped-data products ruled NO-GO')),
 'ai_agent': dict(label='AI agent / assistant platform', owned=['Grok Bot fleet (13 bots)', 'Team-GPT', 'Pickaxe (inactive)'], gap=T(0, 'His bot fleet already is the agent layer'),
   passive=T(3, 'Agents can run unattended'), bots=['Technology'], sh=T(0, 'Selling agents to clients = service')),
 'dev': dict(label='Developer tool', owned=['Technology bot + Cursor/GitHub tooling'], gap=T(1, 'Developer utilities; marginal for a non-developer'), passive=T(1, 'Hands-on developer tooling'), bots=['Technology'], sh=T(0, 'No passive angle')),
 'esign': dict(label='E-signature / document workflows', owned=['Lawtrades Contract Library', 'Smart Clerk'], gap=T(1, 'No e-sign tool, but Evolve manages the STR so he signs few documents'), passive=T(1, 'Per-document manual work'), bots=['Budget Manager'], sh=T(0, 'No passive angle')),
 'pdf': dict(label='PDF editor', owned=['BLACKBOX OCR', 'Smart Clerk (PDF to Excel)'], gap=T(1, 'No full PDF editor, but free editors exist and need is occasional'), passive=T(1, 'Desktop editing is manual'), bots=['Budget Manager', 'Technology'], sh=T(0, 'No passive angle')),
 'legal': dict(label='Legal templates', owned=['Lawtrades Contract Library'], gap=T(0, 'Lawtrades already owned'), passive=T(0, 'Manual'), bots=[], sh=T(0, 'No passive angle')),
 'hr': dict(label='HR / hiring / team', owned=[], gap=T(0, 'He has no employees'), passive=T(0, 'Not applicable'), bots=[], sh=T(0, 'No angle')),
 'invoicing': dict(label='Invoicing / payments', owned=['HoneyBill T2', 'Smart Clerk T3', 'Tabby T3'], gap=T(0, 'Invoicing/bookkeeping pool owned'), passive=T(2, 'Recurring invoices can run passively'), bots=['Budget Manager'], sh=T(0, 'Invoicing implies client work')),
 'biz_plan': dict(label='Business planning / valuation', owned=['Eurekaa', 'Team-GPT'], gap=T(0, 'Bots can draft plans with existing AI tools'), passive=T(0, 'One-off planning'), bots=['Side Hustle'], sh=T(0, 'No passive angle')),
 'security': dict(label='Security / privacy', owned=[], gap=T(1, 'Personal security utilities; not in capability pools'), passive=T(2, 'Runs in background'), bots=['Technology'], sh=T(0, 'No angle')),
 'monitoring': dict(label='Uptime / domain monitoring', owned=['Netumo (20 sites, API)', 'URL-Monitor'], gap=T(0, 'Netumo covers 20 sites with API'), passive=T(4, 'Monitoring is unattended'), bots=['Technology'], sh=T(0, 'No angle')),
 'presentations': dict(label='Presentations', owned=['Presenti AI T2', 'AiPPT T2'], gap=T(0, 'Two presentation tools owned'), passive=T(1, 'Manual'), bots=['Marketing'], sh=T(0, 'No angle')),
 'ads': dict(label='Paid ads', owned=['Adscook T2', 'Adsby T1', 'SpeedPPC', 'Fraud Blocker T3', 'Creative Score T3'], gap=T(0, 'Ads pool owned and he has no ad budget'), passive=T(1, 'Ad spend needs oversight and money'), bots=['Marketing'], sh=T(0, 'Ad management for clients = service')),
 'sheets_ai': dict(label='Spreadsheet AI / automation', owned=['Two Minute Reports T3 (API + MCP)', 'bots write Google Sheets directly'], gap=T(1, 'Bots already read/write Sheets; marginal'), passive=T(3, 'Scheduled sheet jobs can run unattended'),
   bots=['Budget Manager', 'Stock Option Screener', 'Technology'], sh=T(1, 'Sheets templates could be sold as products')),
 'charts': dict(label='Charts / data visualization', owned=['Two Minute Reports'], gap=T(1, 'Bots can chart with Python; marginal'), passive=T(2, 'Embeds refresh passively'), bots=['Budget Manager'], sh=T(0, 'No angle')),
 'support': dict(label='Customer support / website widgets', owned=['Pickaxe (inactive)'], gap=T(0, 'No customer-support load'), passive=T(1, 'Support is hands-on'), bots=[], sh=T(0, 'Hands-on')),
 'reviews': dict(label='Reviews / testimonials / feedback', owned=['MetaSurvey'], gap=T(0, 'Review collection is client-service territory (More Good Reviews ruled NO-GO)'), passive=T(2, 'Widgets collect passively'), bots=['Marketing'], sh=T(0, 'Reputation services ruled NO-GO')),
 'personal': dict(label='Personal productivity utility', owned=[], gap=T(0, 'Personal convenience, not a stack capability'), passive=T(0, 'Manual use'), bots=[], sh=T(0, 'No angle')),
 'email_privacy': dict(label='Email identity / aliases', owned=['ProxiedMail', 'Shroud.email', 'Paced Email', 'Mutant Mail'], gap=T(0, 'Four alias tools owned'), passive=T(3, 'Passive'), bots=['Technology'], sh=T(0, 'No angle')),
 'ai_inbox': dict(label='AI email inbox assistant', owned=['Gmail connector + Grok Bot drafting', 'EmailWritr'], gap=T(0, 'Bots already draft email via the Gmail connector'), passive=T(2, 'Drafts still need approval'), bots=['Project Manager'], sh=T(0, 'No angle')),
 'hosting': dict(label='Web hosting bundle', owned=['FlexiFunnels/Pagemaker hosting'], gap=T(1, 'Funnels are hosted by FlexiFunnels/Pagemaker already'), passive=T(3, 'Hosting is passive'), bots=['Technology'], sh=T(1, 'Only if he starts a WP site')),
 'trading': dict(label='Trading', owned=['ProBors T1', 'Kavout T3', 'X connectors', 'Finance-xai connector'], gap=T(1, 'See deal note'), passive=T(2, 'See deal note'), bots=['Stock Option Screener'], sh=T(0, 'Trading tools are for his own account')),
 'rss_monitor': dict(label='Website/RSS monitoring feeds', owned=['SendFox RSS-to-email', 'BrowserAct scheduled runs', 'RecapioGPT (YouTube recaps)', 'Paced Email digests'],
   gap=T(2, 'Partial: bots can already curl/scrape on schedules, but a hosted change-tracker with filters + Telegram/RSS output is not owned'), passive=T(5, 'Fully unattended alerts'),
   bots=['Deal Watcher', 'Stock Option Screener', 'PSA Set Monitoring', 'Marketing'], sh=T(0, 'Card-price alert newsletter was ruled NO-GO; personal monitoring only')),
}

# slug -> (theme, deal-specific note)
ASSIGN_TXT = r"""
testimonialsltd|reviews|Testimonial collection + wall widgets; no API/webhook/MCP on any tier; review collection is client-service territory
utobo-email|email_mkt|All-in-one email API/broadcast/automation/cold outreach; SendFox already owned for list email; cold outreach is hands-on
webclaw|rpa_scrape|Scrape/crawl/extract API + 12-14 tool MCP; BrowserAct T1 (20k credits), Notte T1 and Bright Data/Exa connectors already cover it; AGPL core is free to self-host
zavi-ai|personal|Voice dictation into any text field; manual personal-use tool, no automation value for bots
captionbolt|video|Burned-in caption tool; QuickReel T4 already has AI subtitles, Oxolo subtitles; API/MCP only on T3 $219
courseglade-lms|course_platform|WordPress LMS plugin (Stripe/Woo); needs a WP site; FlexiFunnels delivers digital products
framekit|landing_store|AI portfolio site builder for photographers/creatives; FlexiFunnels T4 + Pagemaker T3 already host his sites
cx-genie|chatbot|AI support chatbot + live chat + help desk (Oct 28 2026 relaunch); no site traffic or support load; Pickaxe/Team-GPT owned
kwhero|seo|AI SEO content/keyword tool + LLM-presence metrics (Oct 28 2026 relaunch); SEO pool already has 7 tools; SEO report service NO-GO
mini-course-generator|course_platform|AI micro-course builder with MCP (Oct 28 2026 relaunch); T1 has no paywall; FlexiFunnels T4 already sells/delivers courses
notiq|lead_data|Google Maps lead sourcing + verified emails + AI cold email (Oct 28 2026); lead lists/outreach ruled NO-GO
subscribr|video|YouTube ideation/scriptwriting (Oct 28 2026 relaunch); T1 has 0 script credits; vendor free plan covers basic ideation; VidTechy T1 owned
1-million-email-subscriber-playbook|course_mkt|James Clear list-growth playbook ebook
aahsheet|autoblog|Sheets-driven GEO/SEO content automation; overlaps GetGenie/Vocable
academy-lms|course_platform|WordPress LMS plugin; needs a WP site
acti|transcribe|Mobile AI keyboard for dictation across apps
adaptlypost|social_sched|13-platform scheduler; Followr already does this
agently|ai_agent|Mac desktop AI assistant (Jarvis); his bots already cover this
ai-emaily|ai_inbox|Unified inbox with AI drafting
ai-toolbox|personal|Chrome extension to organise ChatGPT/Claude/Gemini chats
airbrush-ai-image-generator|image_gen|ALREADY OWNED (Airbrush code-based x1)
aivolut-books|books|AI book writer; First Book ai covers
aiwritebook|books|KDP-ready book workspace; First Book ai T4 covers
alumni-bundle|video|1-year bundle of three returning partners (text-to-video, PM, hosting)
amymind|pm|AI mind maps
animazer|video|Promo video maker
answerly-banner|support|Website announcement banner widget
anychat|support|Omnichannel chat widget
apix-drive|automation_glue|No-code integrations, 50,000 actions/month on T1
approvemes-ultimate-contract-template-library|legal|Free contract templates
approvethis|pm|Approval workflows for teams
appsumo-75-no-code-business-ideas|course|Free ideas ebook
appsumo-essential-marketing-start-guide|course_mkt|Free marketing guide for freelancers/agencies
appsumo-facebook-advertising|course_mkt|Free FB ads course
appsumo-masterclass-series|course_mkt|Free masterclasses
appsumo-productivity-boosted|course|Free productivity framework comparison
appsumos-freelancing-and-consulting-side-hustle|course_mkt|Freelancing course (hands-on services)
audiohero|music|300,000+ royalty-free tracks/SFX
auto-affiliate-links|wp_plugin|Auto-inserts affiliate links in WordPress posts
avomap|video|Animated route maps (could show Ladson STR location)
backgroundcut|image_edit|Background removal, 500 credits/month
backlink-checker|seo|Backlink monitoring; Backlink Repository/URL-Monitor overlap
behumanonline|community|Virtual conference platform
better-sheets|sheets_ai|Google Sheets tutorials/templates membership
betterclaw|ai_agent|No-code BYOK agents; T1 has no MCP/webhook
bit-assist|support|Chat-channel widget
bit-form|forms|WordPress form builder
bizreply|social_engage|Keyword mention tracking + AI replies
branding5-evergreen|biz_plan|AI brand positioning; $199 entry
brandolia|design_tool|AI brand identity generator
breezedoc|esign|E-signature
bunnydoc|esign|E-signature (his older BunnyDoc code is marked Not owned)
buzzhooks|video|Viral video/image ad generator
candyicons|design_assets|AI app icon maker
capitalconnectorai|lead_data|Investor database (startup fundraising)
chaos-control|personal|Personal goals/task organiser
chartbrick|charts|Charts from Notion/Sheets
chrome-tab-reminder|personal|$2.99 Chrome tab reminder
clawdia|esign|AI contract/proposal tailoring
clickmoat|ads|Click-fraud blocking; Fraud Blocker T3 owned
coaches-course-creators-canva-template-bundle|templates_canva|Canva templates for coaches
codesmash|dev|Deploy apps to AWS/GitHub
collection-10-saas-acquisition-ebooks|course|Free SaaS acquisition ebooks
columns-ai|charts|Data stories from sheets
connectsafely|cold_email|LinkedIn AI commenting/lead gen
consently|security|Cookie banner/consent (GDPR) - US funnels rarely need it
contral|dev|AI coding tutor
creator-lookup|influencer|Influencer database 400M creators
cutme-short|links_qr|URL shortener + bio links; JoyQR overlap
dale|cold_email|Personalised demo videos for prospects
darkmysite|wp_plugin|WordPress dark mode
dashform|forms|Agent-readable forms
deftform|forms|Form builder
dijibot|autoblog|Auto daily content for webmasters
divmagic|dev|Copy website designs/code (Chrome ext)
docpro|legal|2,800+ legal templates; $179 entry
domain-monitor|monitoring|Domain/website monitoring; Netumo overlap
drawtify|design_tool|Online vector editor
easy-text-marketing-platform|sms|SMS marketing platform
editordo|dev|Static site IDE/host
elkqr|links_qr|QR code manager; JoyQR overlap
epicpxls|design_assets|Website templates
equitest|biz_plan|Business valuation engine; $100
ethos|design_tool|Brand asset management
everyones-talking-about-social-proof|course_mkt|Free social proof guide
ezycommunity|community|Community + course + apps
facebook-instagram-ad-domination|course_mkt|FB/IG ads course
featureshift|support|Feature request board for SaaS
feedback-link|reviews|Testimonials/reviews collection
feedbeo|community|Live polls for meetings
flat-icons-27900-icons|design_assets|32,000 icons
flexclip|video|ALREADY OWNED (FlexClip 2 codes -> Plan 2)
flipbooklets|design_tool|PDF to flipbook
fliplinkme|design_tool|PDF to flipbook with analytics; $129
flow-ai|cold_email|LinkedIn lead-gen outreach
flowlance|landing_store|Digital storefront
fluxtore|wp_plugin|WP funnels (his older fluXtore codes marked Not owned)
flymsg|ai_writing|Text expander + AI writer
focusmate|personal|Free coworking sessions
follow-it|rss_monitor|Follow sites/feeds with AI filters; email/RSS/Telegram delivery
forento-ltd|course_platform|Course/coaching platform
formdesigner|forms|Forms/quizzes/booking
formly-forms-surveys-quizzes|forms|AI forms; $99
formrobin|forms|AI forms
formwise|ai_agent|AI agents from knowledge base; sell access
fox-signals|trading|Crypto trading signals app
foyer|chatbot|Website voice agent
friday-code|dev|Desktop AI app builder; $139
fusebase|pm|Client portals/workspaces
fuzen|dev|AI CRM/ERP app builder
garmingo-voice|transcribe|On-device dictation/transcription
git-aset|design_assets|Design asset library
gitdoc|dev|Docs from repos
gobrunch|community|Interactive meeting rooms
google-sheets-template-pack|sheets_ai|19 free Google Sheets templates (CRM, budget, tasks)
goose-vpn|security|VPN
graficto|design_tool|Infographics maker; $109
grigora|landing_store|Website builder
group-collector|cold_email|Facebook group member lead capture
gspeech|tts|Website TTS player; T1 has no audio download
headroom|dev|Free 1-year token compression for Claude Code/Codex
headway|personal|Book summaries app
hedy-ai|transcribe|Live conversation AI coach; $179
hello-aria|pm|Tasks/reminders via WhatsApp/Telegram
hey-oliver|support|Website engagement popups/chat
honeybill|invoicing|ALREADY OWNED (HoneyBill T2)
honeylog|analytics|AI crawler/server log analytics
hostinger-bundle|hosting|1-year hosting + AI agent + email, new users only, non-refundable
how-jack-butcher-productized-himself|course|Free productized-self case study
how-to-sell-appsumo-product|course_mkt|Free AppSumo launch guide (for vendors)
how-to-start-scale-an-etsy-shop-a-beginners-guide|course|Etsy beginner ebook ($18)
how-to-use-seo-data|course_mkt|Free SEO content-planning guide
imagecolorizer|image_edit|Colorise/restore old photos
imagedino|image_api|Image templates rendered from data via API/URLs
imgupscaler|image_edit|Batch AI upscaler; PhotoGPT upscaling owned
inkfluence-ai|books|AI book writer
inprivy-secure-and-easy-sharing|security|Secure secret sharing
inro|social_engage|Instagram DM automation
insecureweb|security|Dark-web/brand monitoring; $87
instacharts|charts|Charts from spreadsheets/JSON
intellifluence|influencer|Free influencer platform (his older code marked Not owned)
interactive-shell|dev|Web terminals
intouch|email_mkt|Email/SMS/RCS campaigns
invoiless|invoicing|Invoicing
ivyforms|forms|WP multi-page forms
jem-social|influencer|Hire creators marketplace
joyqr|links_qr|ALREADY OWNED (JoyQR); no longer in current listing
just-go-with-it|course|Free founder talk
kalium|wp_plugin|WordPress theme
keyshift-ai|ai_writing|AI rewrite shortcuts on desktop
killerplayer|video_host|Ad-free YouTube player
kingsumo-pro-plus-exclusive|lead_data|Free Plus giveaway tool (his older KingSumo marked Not owned)
kingsumo|lead_data|Viral giveaways (free)
kiwiform|forms|Form builder
kiwilaunch|scheduling|iPhone bookings/payments
kortex|personal|NotebookLM/AI chat capture extension
kpi-karta|hr|KPI strategy maps for teams
labrika|seo|SEO audits
leadocean|lead_data|GTM contact data API/MCP (prior Watch; lead data is NO-GO)
leadrocks-plus-exclusive|lead_data|ALREADY OWNED (LeadRocks code x1)
leadrocks|lead_data|ALREADY OWNED (LeadRocks code x1)
learn-to-code-in-google-sheets-an-introduction-to-google-scripts|course|Apps Script basics ebook ($5)
linkcentral|wp_plugin|WP affiliate short links
linke|links_qr|Branded links/bio pages
linkila|links_qr|Branded short URLs
litlyx|analytics|Simple web analytics
local-rank-tracker|seo|Google Maps rank tracking for local businesses (client service); $239
local-scraper-lead-generation-software|lead_data|Maps lead scraper (Google Maps terms)
loveboard|reviews|Video testimonials wall
mailmunch|email_mkt|Forms/popups + email
marketplace-blurweb-app|video_util|Blur sensitive data while screen sharing
marketplace-brandy|design_tool|Brand asset portal
marketplace-create-stunning-ar-and-interactive-3d-product|design_tool|3D/AR product viewer
marketplace-exclusive-addons|wp_plugin|Elementor add-ons
marketplace-graphue-presentation-templates|presentations|Slide templates
marketplace-ideabuddy|biz_plan|Business planning software
marketplace-image-storage-plan|video_host|Video/image hosting
marketplace-internal-linking-related-contents|wp_plugin|WP internal linking
marketplace-music-for-videos|music|Music license for videos
marketplace-musicsesame-stock-music-library|music|Stock music library
marketplace-nichesss|ai_writing|Niche content/ideas generator
marketplace-pinflux-best-pinterest-marketing-and-automation-tool|pinterest|Pinterest automation; $99
marketplace-qwikbanners|ads|Display banner maker
marketplace-rtila-growth-hacking-marketing-automation-software|rpa_scrape|Desktop web automation/scraper; $109
marketplace-screentovideo|video_util|Screen recorder/editor
marketplace-seo-checker-for-windows|seo|$9 Windows SEO crawler
marketplace-textsniper|personal|$6.49 Mac OCR app
marketplace-the-link-chest-by-seo-buddy|seo|Backlink opportunity list (his older code marked Not owned)
marketplace-vocal|transcribe|Voice notes by email
marketplace-wordhero|ai_writing|ALREADY OWNED (WordHero code x1)
marketplace-writecream|ai_writing|AI writer
markupgo|image_api|HTML/URL to image/PDF API, 1,000 credits/month on T1
measuremate|analytics|GA4/GTM/BigQuery automation
meet-the-founders-a-youtube-livestream-series|course|Free founder livestreams
meeting-reminders|scheduling|Meeting reminders by email/SMS/WhatsApp
memogram|design_tool|QR photo/video collection from guests
metasurvey-plus-exclusive|forms|ALREADY OWNED (MetaSurvey 3 codes -> Plan 2)
metasurvey|forms|ALREADY OWNED (MetaSurvey 3 codes -> Plan 2)
million-dollar-email-templates-20|course_mkt|Free AppSumo email templates
million-dollar-email-templates|course_mkt|Free email templates
million-dollar-weekend-journal|course|Free workbook
million-dollar-weekend-the-lost-chapter|course|Free chapter
million-dollar-weekend|course|$7 book
mint-marketing-plan|course_mkt|Free marketing roadmap
miromiro|dev|Extract design systems from websites
monthly1k|course|$49 business course
more-good-reviews|reviews|Ruled NO-GO by Side Hustle (prior Watch)
mqtt-broker|dev|IoT MQTT broker
mystrika|cold_email|Cold email platform; $125
nativerest|dev|API client app
neuronwriter-success-story-first-chapter|course|Free founder story
no-code-mba-deal|course|No-code course; $159
noahs-youtube-tips|course_mkt|Free YouTube marketing tips
nodeland|pm|Visual knowledge whiteboard
notioly|design_assets|Notion-style illustrations
notion-agency-kit|course_mkt|Notion agency template
notion-template-creator-dashboard|course_mkt|Notion creator dashboard template
notte|rpa_scrape|ALREADY OWNED (Notte T1)
nuwtonic|seo|Rank + GEO tracking (prior Watch)
okaysend|esign|Client document collection
one-accessibility|wp_plugin|WP accessibility plugin
onlinecoursehost|course_platform|Course hosting; $99
only-sheets|sheets_ai|Sell protected Google Sheets via Stripe/Gumroad
open-elms|course_platform|AI e-learning generator
opengraph|image_api|OG images + short links at scale
orchestra-ads|ads|AI agents for ads/marketing
organizational-fit-index|hr|Free employee-fit assessment
original-unique-empowering-quotes-templates|templates_canva|4,340 quote templates
part-time-youtuber-academy-pdf-templates|course_mkt|Free YouTube PDFs
passwordlink|security|Self-destructing links; $99.99
pdf-reader-pro-for-windows|pdf|Windows PDF editor
peekshot|rss_monitor|Scheduled/bulk screenshots; API only on T3
peoplebox|hr|Performance management
per-my-last-email|course_mkt|Freelancer email templates
personeoai|hr|AI roleplay training
picbolt|design_tool|Screenshot beautifier
pin-generator-automated-pinterest-marketing|pinterest|Pinterest pins from product feeds; $99 (prior Skip)
plug-this-ai|dev|AI Chrome extension builder
plutusdoc|esign|AI document workflow tracking
power-formulas|sheets_ai|AI formulas in Google Sheets
presengage|community|AI co-presenter for live talks
prismical|transcribe|Local transcription with MCP (MCP/webhooks only T2+)
productbridge|support|Product feedback/roadmaps for SaaS
produktly|support|Product tours/changelogs for SaaS
promet-ai|biz_plan|AI business plans with DCF
proxiedmail|email_privacy|ALREADY OWNED (ProxiedMail Plus)
reading-indicator-reading-progress-bar-for-wordpress|wp_plugin|$12 WP reading bar
release0|chatbot|AI chatbot builder
remote-work-academy|course|Free remote work interviews
reoon-email-verifier|cold_email|Email verification credits
reoon-yellowpages-scraper|lead_data|Yellow Pages scraper (lead lists)
resumeupai|hr|ALREADY OWNED (ResumeUp.AI T3, rated None)
robomotion-rpa|rpa_scrape|RPA platform; $119 entry, ends Nov 29
salesblink|cold_email|Cold email
savemyleads|automation_glue|Lead-form to app integrations, 5,000 leads/month T1 (lead-ad focused)
say-what-email-templates-for-service-based-businesses|course_mkt|Freelancer email templates
screpy-plus-exclusive|seo|SEO analysis (Plus)
screpy|seo|SEO analysis + rank tracking
scrollsequence|wp_plugin|WP scroll animations
searchiq|wp_plugin|Site search
seline|analytics|Privacy analytics
selldone|landing_store|Online store builder; $109
sendfox-plus-exclusive|email_mkt|ALREADY OWNED (SendFox Plus exclusive tier)
sendfox|email_mkt|ALREADY OWNED (SendFox T1)
seo-generator|wp_plugin|Programmatic WP landing pages (spintax)
sheetany|landing_store|Sheets to website
sheetify-crm|sheets_ai|Sheets CRM (no reviews)
sheetxai|sheets_ai|AI spreadsheet automation; T1 10 daily automations
shoplentor|wp_plugin|WooCommerce builder
siteskite|wp_plugin|AI WordPress builder
skillplate|course_platform|AI agent builds products/sites/campaigns
slidefill|presentations|Decks from spreadsheet data
smart-spreadsheets|sheets_ai|Sheets automation
smatleads|lead_data|Local lead finder for agencies
snappy-it|image_gen|Garment photo to on-model/flat lay
social-media-canva-template-bundle|templates_canva|500 Canva social templates
socialbu|social_sched|Social scheduler
socialslides|templates_canva|Social templates
soku|ads|AI ads agent
speechactors|tts|1M lifetime TTS characters (one-time)
spokk|reviews|Google review collection
stackby|sheets_ai|Spreadsheet-database with API; $109, 30-day refund
starting-from-zero|course_mkt|Free freelance business guide
stepsy|pm|SOP screenshot guides
sticker-mule-pro|landing_store|Free 1-year Sticker Mule Pro (store, email, shipping)
story-chief|social_sched|Multi-channel publishing; Vocable overlap
subpage-deal|email_mkt|Lead magnets/gated content
support-board|chatbot|Support desk + AI chatbot
support-genix|support|WP support tickets
surfast-video-downloader|video_util|Video downloader
switchy|links_qr|Retargeting short links
syncupp|pm|Gamified PM with GPS attendance
tagdeo|links_qr|Trackable QR codes
tech-tools-with-doc-williams-a-webinar-series|course|Free webinar series
texau|lead_data|LinkedIn/Maps automations (lead lists)
the-acquisition-playbook|course|Free post-acquisition guide
the-notion-app-system|pm|Notion system template
the-sauce-plus-exclusive|community|Free Plus community
the-ultimate-agency-masterclass|course_mkt|Agency course (client services)
the-wheel-screener|trading|Wheel strategy (CSP/CC) options screener (prior Watch)
tidycal|scheduling|Booking pages, $29
tiny-talk|chatbot|AI chatbots for sites/WhatsApp
tool-demos-with-appsumo-partners|course|Free partner AMAs
top-the-serps|course_mkt|$9 SEO tools guide
tough-tongue-ai|chatbot|AI voice agents for calls/sales
tradesgnl|trading|TradingView/Telegram to MT5 auto-trading (forex/CFD brokers)
trainwel|hr|Team LMS
transferchain-pass|security|Password manager
trebble-online-audio-editor|audio_edit|Audio/video editor
twidgetio-9714b219|dev|Visual web app/API builder
ultimate-guide-buying-and-selling-online-businesses|course|$9 business buying guide
unlimphotos|stock_media|12M stock photos
unlimvideos|stock_media|Stock video
unmixr-ai|tts|TTS + transcription + dubbing
updf|pdf|PDF editor all platforms
usearticle|autoblog|Daily auto-published affiliate posts; T1 3 sites x 100 blogs
vanchat|chatbot|Shopify AI support bot
vectorgrove-|stock_media|2M vectors
vectorgrove|stock_media|Free vectors tier
vibe-app-scanner|dev|Security scan for AI-built apps
videomule|video|Narrated how-to videos
vidpenguin2|seo|Video ranking software
visitor-tracking|analytics|Unlimited-site visitor tracking
vitals-for-mac|personal|Mac activity monitor
vizologi-plus-exclusive|biz_plan|Business strategy insights
vocable-ai|ai_writing|ALREADY OWNED (Vocable AI T3)
voicina|video|Video translation/dubbing
vois|tts|Offline desktop TTS
waitlister|email_mkt|Waitlist forms + email
warmysender|cold_email|Cold email + 200M contact DB
watermarkup|image_edit|$15 batch watermarking
webabilityio|wp_plugin|Accessibility compliance widget
white-linen-canva-coaching-service-provider-template-bu|templates_canva|Canva coaching templates
wideo|video|Template video maker
wiz-write|transcribe|Voice-to-AI dictation
wordplay-long-form-ai-writer|ai_writing|ALREADY OWNED (Wordplay code x1)
worklenz|pm|Project management
workllm|ai_agent|Team AI workspace
wp-301-redirects|wp_plugin|WP redirects/404s
wp-emaillog|wp_plugin|WP email log
wp-force-ssl|wp_plugin|WP SSL
wp-links|wp_plugin|WP link manager
wp-login-lockdown|wp_plugin|WP login security
wp-reset|wp_plugin|WP reset/recovery
wp-scheduled-posts|wp_plugin|WP scheduling
wp-simple-author-box|wp_plugin|WP author box
wp-social|wp_plugin|WP social login/share
wp-video-magic|video_host|WP video hosting
wpautoblogcom|autoblog|AI articles auto-posted to WordPress
wpcaptcha|wp_plugin|WP captcha
wpsmartpay|invoicing|WP payment forms
writerzen|seo|ALREADY OWNED (WriterZen code x1)
writeseed-ai-content-writer|ai_writing|LinkedIn/blog autopilot
xinterview|hr|AI video interviews
zylvie|landing_store|Zero-commission digital product sales
"""
ASSIGN = {}
for line in ASSIGN_TXT.strip().splitlines():
    s, th, note = line.split('|', 2)
    ASSIGN[s] = (th, note)

OWNED = {s for s, (th, n) in ASSIGN.items() if n.startswith('ALREADY OWNED')}
NOGO = {'more-good-reviews', 'notiq', 'leadocean', 'local-rank-tracker', 'local-scraper-lead-generation-software', 'reoon-yellowpages-scraper', 'smatleads', 'texau', 'capitalconnectorai'}

# Hand overrides after reading pages (criterion -> (score, reason)); 'verdict' -> (verdict, reason)
OVR = {
 'the-wheel-screener': {
   'gap': (3, 'Partly fills the options-data gap: daily screened cash-secured-put/covered-call contracts with a proprietary score for S&P 500 + Mag 7 (T1); NOT options flow, macro or short interest'),
   'passive': (3, 'Daily dataset is passive to read, but T1 has no CSV export, API access in the LTD is unverified (founder only linked wheelscreener.com/docs) and Schwab connection is roadmap-only ("We\'re also working with Tradier, TradeStation, and Schwab")'),
   'bots': (3, 'Stock Option Screener (wheel candidates), Budget Manager (premium-income tracking)'),
   'vendor': (2, 'Only 3 reviews, 3.67 avg; a 1-star review reports repeated query errors; founder answers most questions; founded date not disclosed'),
   'sh': (0, 'For his own trading only')},
 'fox-signals': {
   'gap': (0, 'Crypto-only signals per reviews/founder ("We don\'t provide gold / indices"); James trades options at Schwab, so no trading-gap fill'),
   'passive': (1, 'Signals arrive in the app only, no API/Telegram feed for bots'), 'bots': (0, 'None: Stock Option Screener does not trade crypto'),
   'verdict': ('Skip', 'Crypto-only signal app with no API; does not fit his Schwab options trading or any data gap.')},
 'tradesgnl': {
   'gap': (0, 'Executes TradingView/Telegram signals on MetaTrader 5 brokers; Schwab is not MT5, so it cannot serve his options account'),
   'passive': (2, 'Runs 24/7 on a Windows VPS with MT5 + connector EA (per Q&A); extra infra'), 'bots': (0, 'None fit'),
   'verdict': ('Skip', 'MT5 forex/CFD trade copier; irrelevant to options at Schwab and ends today (Plus access ends Oct 25).')},
 'follow-it': {
   'passive': (5, 'Set feeds once; filtered updates arrive by email/RSS/Telegram with no attention'),
   'bots': (4, 'Deal Watcher (AppSumo/retailer change feeds), Stock Option Screener (filtered news/RSS e.g. Fed/BLS release pages), PSA Set Monitoring (site-change tracking), Marketing'),
   'api': (2, 'T1 "API feeds: Hello Plan features" is feed-source access, not a confirmed developer API; output is RSS/email/Telegram which bots can read'),
   'sh': (0, 'Card-price alert newsletter ruled NO-GO; publisher features are not in the reader LTD')},
 'markupgo': {
   'api': (5, 'T1 includes "Full API access" with 1,000 credits/month and 10 templates'),
   'bots': (4, 'Cardsmith eBay bot / COMC Manager (listing graphics, PDF packing slips), Marketing (pins/OG images), Side Hustle (STR welcome-kit PDF generation), Technology'),
   'sh': (3, 'Could auto-generate the GO-rated STR welcome-kit template PDFs and listing images for his own products'),
   'vendor': (3, '37 reviews, 4.84 avg, 2,673 buyers, founder answers Q&A; one review says it cannot overlay text on an existing PDF; founded date not disclosed')},
 'imagedino': {
   'api': (4, 'T1 includes API access + developer docs; MCP and signed/dynamic URLs only from T2 ($79)'),
   'vendor': (1, 'Founded 2026-05, only 2 reviews, 67 buyers: very new vendor')},
 'opengraph': {'vendor': (1, 'Only 2 reviews; small vendor')},
 'apix-drive': {
   'gap': (3, 'Fills automation-glue pool 20 (not owned): T1 = 250 connections, 50,000 actions/month, 1-minute interval; founder confirms incoming webhooks + native SendFox destination. But capability-pools.md already names free self-hosted n8n/Activepieces as the fallback, and a reviewer says it lacks delay/schedule/loops/logic'),
   'api': (3, 'Webhooks in/out and custom HTTP requests confirmed by founder in Q&A; no MCP; entry-tier list itself only says "All integrations: Yes"'),
   'verdict': ('Watch', 'Best gap-filler on the list (hosted automation glue with native SendFox + webhooks, 4.62 from 42 reviews), but it is a Plus-exclusive deal (Plus membership status unverified) and free self-hosted n8n already covers the gap; buy only if James wants zero-maintenance hosted glue.'),
   'passive': (5, 'Hosted triggers run unattended'),
   'bots': (4, 'Technology, Marketing (FlexiFunnels/MetaSurvey webhooks to SendFox/Sheets), Project Manager (Nifty), Deal Watcher')},
 'savemyleads': {
   'gap': (2, 'Only 1-step lead-form automations (a reviewer notes "You can only create 1 step automations"); mainly Facebook/TikTok lead ads he does not run'),
   'passive': (4, 'Runs unattended'), 'bots': (2, 'Marketing only')},
 'headroom': {
   'gap': (1, 'Reduces Claude Code/Codex token usage; only matters if James codes with Claude Pro/ChatGPT Plus himself; bots run on Grok Bot'),
   'passive': (3, 'Runs locally in the background once installed'), 'bots': (1, 'Technology (only if he uses Claude Code/Codex on his own machine)'),
   'verdict': ('Skip', 'Free tier is a 1-year Limited License for Claude/Codex users; no confirmed use in his stack. Claim only if he codes with Claude Code himself.')},
 'google-sheets-template-pack': {
   'gap': (1, 'Free CRM/budget/task Sheets templates; Budget Manager already keeps its own sheets'), 'passive': (1, 'Templates are manual'),
   'verdict': ('Skip', 'Free but adds nothing his bots do not already do in Sheets.')},
 'sticker-mule-pro': {'verdict': ('Skip', 'Free 1-year Limited License store/email/shipping platform; duplicates FlexiFunnels + SendFox and lapses after a year.')},
 'watermarkup': {
   'gap': (2, 'Batch watermarking card photos (150-200 photos in minutes) is not in his stack'),
   'passive': (1, 'Desktop/web batch tool; no API, so a human must run it'),
   'bots': (2, 'COMC Manager / Cardsmith eBay bot only if James runs the batch by hand')},
 'backgroundcut': {'api': (1, 'T1 feature list (500 credits/month, bulk processing, AI editor) shows no API; API is only mentioned elsewhere on the page'),
   'passive': (2, 'Bulk upload in the web app; no API in T1 so a human runs it')},
 'pin-generator-automated-pinterest-marketing': {'verdict': ('Skip', 'Prior Oct 23 Skip stands: $99 uses the whole November budget and Followr already publishes to Pinterest.')},
 'nuwtonic': {
   'gap': (1, 'Adds AI-search (GEO) prompt tracking (20 prompts/month T1) on top of 7 owned SEO tools; he has 1 domain to track at most'),
   'verdict': ('Skip', 'Downgraded from prior Watch: GEO tracking is novel but SEO is saturated in his stack, the SEO-report service is NO-GO and T1 caps at 1 domain / 8 content generations a month.')},
 'leadocean': {'verdict': ('Skip', 'Downgraded from prior Watch: lead data is ruled NO-GO by Side Hustle and LeadRocks is already owned.')},
 'more-good-reviews': {'verdict': ('Skip', 'Ruled NO-GO by Side Hustle (reputation service = hands-on client work).')},
 'gspeech': {'limits': (1, 'T1 has 0 AI credits, no audio download and 1 website: only a site read-aloud player; useful TTS starts at T2 $159')},
 'speechactors': {'limits': (1, 'T1 is 1M characters for lifetime use (one-time pool, not monthly)')},
 'vois': {'gap': (2, 'Offline unlimited desktop TTS would replace dead Auto Speech Pro'), 'passive': (2, 'Desktop app; no API so a human runs exports')},
 'unmixr-ai': {'vendor': (2, '136 reviews but 3.96 avg; 823 questions suggest heavy support load')},
 'usearticle': {'vendor': (1, 'Only 2 reviews; ending soon')},
 'stackby': {
   'gap': (1, 'Spreadsheet-database with API/MCP; Nifty + Google Sheets already store bot data'),
   'price': (0, '$109 T1 exceeds the ~$100 November discretionary budget; 30-day refund only')},
 'robomotion-rpa': {'price': (0, '$119 T1 exceeds the ~$100 November budget; T1 has 0 cloud execution hours (needs his own machine running)')},
 'betterclaw': {'gap': (0, 'His Grok Bot fleet already provides agents; T1 has only 2 agents, 3 connectors, no MCP/webhook')},
 'prismical': {'api': (1, 'MCP and automations/webhooks are listed only from T2 ($149); T1 has none')},
 'sheetxai': {'limits': (1, 'T1: 10 daily automations and no bulk generation/scraping (those start at T2 $149)')},
 'peekshot': {'api': (1, 'URL-to-screenshot API and webhooks only on T3 ($177); T1 has scheduled/bulk screenshots via UI'),
   'gap': (1, 'BrowserAct/Notte can already screenshot pages via API')},
 'hostinger-bundle': {'verdict': ('Skip', '1-year Limited License, non-refundable, new Hostinger users only; no confirmed site to host.')},
 'alumni-bundle': {'verdict': ('Skip', '1-year Limited License with 0-day refund; video/PM/hosting all covered by owned tools.')},
 'only-sheets': {'sh': (2, 'Could sell Google Sheets templates (e.g. STR or card-collection trackers) as passive products'),
   'gap': (1, 'FlexiFunnels already sells digital downloads; sheet copy-protection is the only addition'), 'vendor': (1, 'Only 1 review')},
 'auto-affiliate-links': {'sh': (2, 'Passive affiliate monetisation for a WordPress blog, if he ever runs one')},
 'aiwritebook': {'vendor': (4, '208 reviews, 4.73 avg')},
 'kingsumo-pro-plus-exclusive': {'verdict': ('Skip', 'Free for Plus members, but giveaways are list-building campaigns that need active promotion; his older KingSumo code is marked Not owned.')},
 'sendfox-plus-exclusive': {'verdict': ('Skip', 'Already owned (SendFox Plus-exclusive tier is in his account).')},
}

# ---- Q&A-verified additions (full Q&A pulled via qa_fetch.py, Oct 25) ----
OVR['the-wheel-screener'].update({
  'overlap': (4, 'No owned tool screens option chains (ProBors/Kavout rate stocks, not CSP/CC contracts)'),
  'passive': (2, 'Data is T+1 only ("we can only show T+1 data at the earliest", no OPRA redistribution license); no CSV export on T1; no watchlist ("we also have no symbol-wide way of tracking"); Schwab link promised "by the end of the year" (Nov 2025) but as of Jun 2026 only Tradier exists'),
  'vendor': (2, '3 reviews, 3.67 avg (2x5, 1x1); founder answers every question but missed several promised dates; delta-filter bug confirmed Mar 2026; full options screener spun off to option-screener.com, NOT in this deal'),
  'verdict': ('Skip', 'Only deal touching his options gap, but it is wheel-only, T+1 data, no Schwab link after a missed 2025 promise, and 3.67 from 3 reviews; his Stock Option Screener bot gains little over free Schwab chains.')})
for k in ('markupgo','imagedino','opengraph'):
  OVR.setdefault(k,{})['gap'] = (2, 'Hosted image/PDF templating API not owned, BUT the box already renders HTML to PNG/PDF for free with headless Chrome (tested Oct 25: /usr/bin/google-chrome --screenshot / --print-to-pdf worked), so bots can make pins, listing graphics and welcome-kit PDFs today with no new tool; what is left is hosted public image URLs / magic URLs')
OVR['markupgo']['limits'] = (3, 'T1 1,000 credits/month, but founder: "1 PDF = 3 credits, 1 image = 1 credit" (so ~333 PDFs or 1,000 images/mo); 10 templates; cannot edit existing PDFs; image-transform API only on MarkupGo-generated images')
OVR['markupgo']['vendor'] = (3, '37 reviews, 4.84 avg, 2,673 buyers; founder answers Q&A, but one Nov 2025 thread says "6 days and no support"; no MCP ("we don\'t have an MCP connector yet")')
OVR['markupgo']['verdict'] = ('Skip', 'Well-reviewed HTML-to-PDF/image API, but the box already does HTML to PNG/PDF free with headless Chrome, so it fills no real gap for James.')
OVR['imagedino']['verdict'] = ('Skip', 'Brand-new vendor (2 reviews, founded 2026-05) selling template-to-image rendering the box already does for free with headless Chrome.')
OVR['apix-drive']['api'] = (3, 'Webhooks in/out and custom webhook requests confirmed by founder; no MCP ("our system does not have MCP, but it is in the plans", Jul 2026); SendFox as SOURCE only returns unsubscribes (Jul 2026), SendFox as destination works')
OVR['apix-drive']['vendor'] = (4, '42 reviews, 4.62; founder answers all 432 questions (newest Oct 2026); Mar 2025 thread notes slowed new integrations ("we have slightly reduced the number of new integrations")')

# ---- Oct 26 2026 daily run ----
OVR['captionbolt']={'vendor': (1, '0 reviews, 19 buyers, launched Oct 26 2026; vendor founded 2023-10'),
  'verdict': ('Skip', 'Captions are already covered by QuickReel T4 (unlimited AI subtitle styles) and Oxolo; T1 $29 has 60 min/month, no API/webhook/MCP (only T3 $219), no code stacking.')}
OVR['courseglade-lms']={'vendor': (2, '0 reviews, 7 buyers; vendor founded 2015-08'),
  'verdict': ('Skip', 'WordPress-only LMS plugin with no API in the tiers; he has no confirmed WP site and FlexiFunnels T4 already delivers digital products.')}
OVR['framekit']={'vendor': (0, '0 reviews, 6 buyers; vendor founded 2025-02'),
  'api': (2, 'Page text mentions MCP but entry-tier list does not confirm it'),
  'verdict': ('Skip', 'Creative-portfolio site builder at $89 T1 (1 site, 600 one-time AI credits, no custom fonts); duplicates FlexiFunnels T4/Pagemaker T3 and eats almost all of the $100 November budget.')}

# ---- Oct 27 2026 daily run ----
OVR['testimonialsltd']={'vendor': (1, '0 reviews, 2 buyers, launched Oct 26 2026; bootstrapped 1-10 person vendor (Newark, DE), founded 2024-05'),
  'api': (0, 'No API, webhook or MCP on any tier per the deal page'),
  'verdict': ('Skip', 'Testimonial widgets with no API on any tier, 5 video slots and powered-by badge on the $69 Solo tier; review collection was ruled a NO-GO side hustle and his STR reviews live on Evolve/Airbnb.')}
OVR['utobo-email']={'vendor': (2, '0 reviews, 13 buyers; pre-seed 1-10 person vendor (San Francisco), founded 2021-01'),
  'api': (3, 'Vendor site lists REST API, SMTP relay, SDKs (Node, Python, Go, Ruby) and inbound email; tier inclusion of the API not confirmed on the deal page'),
  'verdict': ('Skip', 'SendFox already handles his list email and Kit funnel; the new parts (cold outreach, 100 B2B leads/month) are hands-on lead-list work ruled NO-GO; 0 reviews.')}
OVR['webclaw']={'vendor': (1, '0 reviews, 8 buyers; bootstrapped 1-10 person vendor (Rome), founded 2026-04; open-source repo 0xMassi/webclaw ~2.4k GitHub stars'),
  'api': (5, 'REST API (POST /v1/scrape etc.), 12-14 tool MCP server, CLI; open-source AGPL-3.0 core self-hostable'),
  'limits': (3, 'T1 5,000 credits/month (1 credit = 1 page) + 25,000 one-time, 8 research runs/month; same monthly credits as the $19/mo Starter plan'),
  'gap': (1, 'Scraping is already covered by BrowserAct T1 (20,000 credits/month, MCP), Notte T1 (100 browser hours) and the Bright Data/Exa connectors; free 500-credit plan and free self-host exist'),
  'verdict': ('Skip', 'Good developer scraping API with MCP, but his stack already scrapes via BrowserAct T1, Notte and Bright Data; the free tier or free self-host covers any gap; vendor is 7 months old with 0 reviews.')}
OVR['zavi-ai']={'vendor': (0, '0 reviews, 4 buyers; bootstrapped 1-10 person vendor (Delhi), founded 2025-10; free app tier exists'),
  'verdict': ('Skip', 'Personal voice dictation with a free daily tier on the vendor site; no automation or bot value, BYOK only on the $239+ tiers.')}

# ---- Oct 28 2026 daily run ----
OVR['captionbolt']['verdict'] = ('Skip', 'Price rose Oct 28 ($29 -> $39 T1, Plus $35.10); captions already covered by QuickReel T4 and Oxolo; T1 still 60 min/month with no API/webhook/MCP (only T3, now $229), no code stacking.')
OVR['courseglade-lms']['verdict'] = ('Skip', 'Price rose Oct 28 ($49 -> $59 T1, Plus $53.10); WordPress-only LMS plugin with no API in the tiers; no confirmed WP site and FlexiFunnels T4 already delivers digital products.')
OVR['framekit']['verdict'] = ('Skip', 'Price rose Oct 28 ($89 -> $99 T1, Plus $89.10); creative-portfolio site builder duplicating FlexiFunnels T4/Pagemaker T3 and would eat the whole $100 November budget.')
OVR['cx-genie']={'vendor': (2, '77 reviews 4.16 (11 one-star); seed-stage 51-200 person vendor (Singapore), founded 2020-10; Jun 2026 Q&A threads report KB answers failing for a year, half-working white label, mobile app removed; Trustpilot 3.5 from 7 reviews'),
  'api': (4, 'T1 lists "API and SDK access"; public API v2 (create training data, chat with bot, customers, conversations) per vendor blog Mar 2025; no MCP; webhook scope unverified'),
  'limits': (4, 'T1 10,000 conversations/month, 20 bots, 50 KB documents, 5 seats; no help desk/tickets/white label until T2/T3; retail Starter is $39.99/mo for 5,000 conversations'),
  'verdict': ('Skip', 'Solid limits for $69, but James has no website traffic or support load to answer; the only passive angle is selling bots to clients (hands-on service); recent Q&A shows unresolved KB-answer bugs.')}
OVR['kwhero']={'vendor': (2, '82 reviews 4.21; bootstrapped 1-10 person vendor (Tallinn), founded 2018-10; 2024-25 Q&A has "abandoned?" threads and stale keyword data until v2.0 (Aug 2025); 41 unanswered threads; newest Q&A Feb 2026 unanswered'),
  'api': (1, 'No public API documented; "Keyword Research Agent inside MCP chat" is an in-app chat, not a confirmed external MCP server (unverified); WordPress publishing only'),
  'limits': (3, 'T1 25 AI credits/month (250 with own OpenAI key), 50 keyword lookups/day, 10 SERP analyses/day, 2,500 metrics credits; retail Basic is $59/mo'),
  'verdict': ('Skip', 'Seventh tool in an SEO pool he already owns (WriterZen, Vocable MCP, Textfocus MCP, GetGenie...); no API for bots; SEO reports are a NO-GO side hustle and he has no live content site.')}
OVR['mini-course-generator']={'vendor': (4, '224 reviews 4.76; bootstrapped 1-10 person vendor (Tallinn), founded 2021-01; founder answers fast (Jun 2026), but SMTP/language requests open since Jan 2026'),
  'api': (3, 'MCP server on all AppSumo tiers (founder, Jun 11 2026); Zapier/Make/Pabbly per founder; NO REST API in the deal and webhooks are a retail Pro feature'),
  'limits': (2, 'T1: 30 courses/collections, 75 AI credits/month, 5 GB video, 100 MB per video; NO paywall ("Grant access after payment: No"), no PDF export, no PDF-to-course, no certificates; selling needs 2 codes ($198)'),
  'gap': (1, 'AI micro-course generation + MCP is new, but FlexiFunnels T4 already hosts unlimited courses (25,000 members) and bots can write course content with owned AI writers'),
  'sh': (1, 'Paid courses need 2 codes ($198, $178.20 Plus); a topic course still needs his expertise and support, so not fully passive'),
  'verdict': ('Skip', 'Well-reviewed and has MCP, but the $99 T1 cannot take payments (paywall starts at 2 codes = $198), FlexiFunnels T4 already sells courses, and no course product is in his plan.')}
OVR['notiq']={'vendor': (0, '0 reviews, 8 buyers, launched Oct 28 2026; unverified bootstrapped 1-10 person vendor (Stockholm), founded 2025-06'),
  'api': (0, 'T1 "API/MCP: No"; API/MCP only from T3 ($289)'),
  'verdict': ('Skip', 'Google Maps lead scraping + cold email outreach for agencies: lead lists and outreach were ruled NO-GO (Google Maps terms, CAN-SPAM/TCPA, hands-on replies); T1 has no API.')}
OVR['subscribr']={'vendor': (4, '164 reviews 4.85; bootstrapped 1-10 person vendor (New Orleans), founded 2023-01; founders active in Q&A (Jul 2026); building a separate paid video product'),
  'api': (1, 'T1 "API access: No" and "Subscribr for AI apps: No"; API from T4 ($459) per founder May 2026'),
  'limits': (1, 'T1: 200 ideation chats/month, 50,000 research words, 0 script credits, 0 thumbnails, 0 video credits, 1 channel; scripts start at T2 ($129, 20 credits ~4 ten-minute scripts)'),
  'gap': (1, 'YouTube outlier research is not deeply owned (VidTechy T1 does topic/keyword research), but the vendor free plan already gives 3 idea batches + 10 intel searches/month'),
  'passive': (1, 'Ideation/scripting still needs James to record or produce and publish videos'),
  'verdict': ('Skip', 'T1 $79 is ideation-only (0 scripts, 0 thumbnails, no API); the free plan covers light ideation, and owned VidTechy, LeadScripts, Followr Studio and QuickReel cover scripts and video.')}
