#!/usr/bin/env python3
"""PROPOSAL (v4) scoring model for AppSumo Watch - JAMES-DIRECTED CORRECTION to v3 (Oct 28 2026).
James (owner) overrides the Chief of Staff's v3 approval on one point: "just because something has no traffic doesn't mean
it shouldn't be purchased and traffic generated for it" (transportation before the job; a computer before the work-from-home job).
v4 adds a tool-role classification and stops penalizing ENABLERS for the traffic/audience/listings they exist to create.
Does not touch v1-v3 files. Reads scores.json (v1), scores_v2.json, scores_v3.json, seen.json, raw/*.json; imports score_v3 for the
CBDO rubric data. Writes scores_v4.csv + scores_v4.json. AppSumo Watch never buys or enters payment; Budget Manager gates spend.
"""
import csv, json, os, sys
from datetime import date, timedelta
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import judgments as J
import score_v3 as V3
from score_v2 import NOGO_THEMES

STATUS = 'PROPOSAL v4 - James-directed correction to v3; Budget Manager still gates any spend; nothing bought'
NOV_DISCRETIONARY, S18_TEST_CAP = 100, 50
FIT_W, OPP_WEIGHT, FIT_MAX, CRIT = V3.FIT_W, V3.OPP_WEIGHT, V3.FIT_MAX, V3.CRIT   # combined score formula unchanged from v3

# ---- thresholds (set from principle before scoring; sensitivity reported in SCORING-V4.md) ----
BUY_OPP = 65            # CBDO's own Buy bar. v3's extra +5 (70) hedged unverified conversion rates; v4 values the 60-day refund as that hedge instead.
BUY_TOTAL_OPERATOR = 60 # OPERATORS keep v3's total >= 60. ENABLERS drop it: the 55-pt stack-fit half rewards current usage (gap/overlap) = "no job yet, no car".
BUY_REFUND_DAYS = 60
WATCH_OPP = 55
WATCH_FIT_TOTAL, WATCH_FIT_GAP = 60, 3
RAMP = [0.25, 0.50, 0.75, 1.0, 1.0, 1.0]   # AppSumo Watch assumption (est): months 1-3 ramp to CBDO's month-4 run rate, then flat

# ---- role classification ----
ENABLER_THEMES = {
 'pinterest': 'traffic', 'social_sched': 'traffic/distribution', 'seo': 'traffic (SEO)', 'autoblog': 'content + SEO traffic', 'ai_writing': 'content',
 'books': 'product (books)', 'video': 'content', 'video_util': 'content', 'tts': 'content', 'music': 'content assets', 'stock_media': 'content assets',
 'audio_edit': 'content', 'image_gen': 'content/product images', 'image_api': 'content/product images (automated)', 'image_edit': 'listing images',
 'design_tool': 'content/product design', 'design_assets': 'content assets', 'templates_canva': 'content/product templates', 'course_platform': 'product (courses)',
 'automation_glue': 'automation', 'rpa_scrape': 'automation', 'ai_agent': 'automation', 'rss_monitor': 'content/distribution automation'}
OPERATOR_THEMES = {
 'analytics': 'analytics on existing traffic', 'chatbot': 'needs site visitors', 'support': 'needs customers/visitors', 'forms': 'captures existing traffic',
 'landing_store': 'converts existing traffic', 'email_mkt': 'mails an existing list', 'sms': 'texts an existing list', 'community': 'needs an existing audience',
 'reviews': 'needs existing customers', 'links_qr': 'routes existing traffic', 'ads': 'optimizes paid traffic (no paid ads rule)', 'social_engage': 'engages an existing audience',
 'influencer': 'needs a campaign budget', 'cold_email': 'outreach (NO-GO)', 'lead_data': 'lead lists (NO-GO)', 'scheduling': 'needs existing clients',
 'invoicing': 'needs existing customers', 'video_host': 'serves existing viewers'}
ROLE_OVERRIDE = {   # hand classification for the 18 CBDO-assessed deals (what job it does for the passive lines)
 'pin-generator-automated-pinterest-marketing': ('ENABLER', 'traffic: auto-publishes Pinterest pins from a site/store feed'),
 'mini-course-generator': ('ENABLER', 'product: bot drafts sellable micro-courses via MCP'),
 'apix-drive': ('ENABLER', 'automation glue'), 'follow-it': ('ENABLER', 'distribution: RSS digest newsletter'),
 'robomotion-rpa': ('ENABLER', 'automation / know-how product packs'), 'marketplace-rtila-growth-hacking-marketing-automation-software': ('ENABLER', 'automation (scraping bots)'),
 'webclaw': ('ENABLER', 'automation (scrape/crawl API)'), 'kwhero': ('ENABLER', 'content: SEO articles'), 'captionbolt': ('ENABLER', 'content: captions'),
 'subscribr': ('ENABLER', 'content: YouTube scripts'), 'courseglade-lms': ('ENABLER', 'product delivery: WordPress LMS'),
 'framekit': ('OTHER', 'portfolio sites; no business line'), 'cx-genie': ('OPERATOR', 'support chatbots need site traffic / client support'),
 'savemyleads': ('OPERATOR', 'routes leads from paid lead ads (no paid ads rule = no input)'), 'utobo-email': ('OPERATOR', 'mails an existing list; cold outreach NO-GO'),
 'notiq': ('OTHER', 'lead scraping + cold email (NO-GO)'), 'testimonialsltd': ('OPERATOR', 'needs existing customers; testimonial service NO-GO'),
 'zavi-ai': ('OTHER', 'personal voice dictation')}

# ---- v4 enabler re-derivation for the 18 CBDO deals ----
# Only points CBDO docked for CURRENT zero traffic / audience / listings are restored. Everything else is CBDO's score, unchanged.
ADJ = {
 'pin-generator-automated-pinterest-marketing': dict(pts={'TFD': +3, 'DE': +2}, wait_removed=True,
    note=('CBDO\'s own "after 5 live Etsy listings" bump (+3 time-to-first-dollar 4->7, +2 demand evidence 10->12 = 67) applied today. '
          'Reason: Pinterest traffic is what makes listings sell, so the listings are an output of this enabler, not a precondition. '
          'Pin Generator works from any website URL, sitemap or RSS feed and picks up new products automatically (deal FAQ; founder Jul 2026 and launch post), '
          'so it can pin the live /turnover-kit funnel page today and the Etsy shop / KDP pages as they go live. TFD 7 assumes a destination that takes money '
          'within 30 days (Etsy shop opening or FlexiFunnels payment connection, both one-time James steps already in HANDS-ONLY-BATCH; not traffic).'),
    api_need=('Touch-nothing path is the native automation (connect site/store once; AI pins at a set daily count on a schedule; founder Jul 2026 + launch post); '
              'MCP exists per founder (Sep 2026). Entry-tier API listing unverified (v1 api 2/5). API not needed for passive running; T1 inclusion of the automations page = verify day 1 (refund-protected).'),
    open_fact='', check=('Verify on day 1 that T1 includes automations; measure Pinterest outbound clicks vs the low case; incremental value over owned Followr '
                         '(already publishes to Pinterest) = automated volume (~20 pins/day); Pinterest/Etsy rates unverified (est); T1 credits run 1 year (600/mo), not lifetime')),
 'mini-course-generator': dict(pts={}, wait_removed=False,
    note=('No CBDO point was docked for today\'s zero funnel traffic: CBDO\'s low case already assumes the funnel gets its planned 250-500 visitors/mo '
          '(owned-stack-money-plan.md) and TFD 4 is "within 60 days". Opportunity stays 58. The traffic it monetizes is built by other enablers (Followr pins, Pin Generator). '
          'Unscored upside for CBDO: a free mini course as a lead magnet (audience builder).'),
    api_need='MCP server in all AppSumo tiers (founder, Jun 11 2026); Zapier/Make/Pabbly per founder; no REST API; webhooks retail Pro only.',
    open_fact='MCG terms allow selling an unlisted course link via FlexiFunnels on 1 code (T1 has no paywall); unlimited learners (founder Q&A only)',
    check='Terms/TOS question (gate 2), so it must be answered before purchase; the refund window does not cure a TOS breach'),
}
NOT_TRAFFIC = {   # why each other assessed deal's $0 low/base is NOT a traffic penalty (so v4 changes nothing)
 'apix-drive': 'free self-hosted n8n already does the job (owned free route), not traffic',
 'follow-it': 'owned SendFox RSS-to-email does the job; T1 emails carry follow.it ads; not traffic',
 'robomotion-rpa': '0 cloud hours on T1, Linux self-hosted runner unverified, entry $119 > $100; not traffic',
 'marketplace-rtila-growth-hacking-marketing-automation-software': 'data resale NO-GO, 1 machine, BrowserAct owned, $109 > $100; not traffic',
 'webclaw': 'AGPL self-host is free; BrowserAct/Notte owned; not traffic',
 'kwhero': 'no public API (cannot run touch-nothing); overlaps owned WriterZen/GetGenie; not traffic',
 'captionbolt': 'owned QuickReel/Followr Studio do captions; API only on T3 $229; not traffic',
 'subscribr': 'T1 includes 0 scripts; API only on T4 $459; not traffic',
 'courseglade-lms': 'WordPress-only and FlexiFunnels already hosts courses (owned); not traffic',
 'framekit': 'no business line; duplicates FlexiFunnels/Pagemaker',
 'savemyleads': 'OPERATOR: needs paid lead-ad input (no paid ads rule); traffic dependency kept',
 'cx-genie': 'OPERATOR + gate 1 (client setup/support)', 'utobo-email': 'gate 2 (cold outreach NO-GO)', 'notiq': 'gate 2 (lead scraping NO-GO)',
 'testimonialsltd': 'gate 2 (testimonial service NO-GO)', 'zavi-ai': 'gate 1 (needs a person speaking); no API'}
GATE_TXT = dict(V3.GATE_TXT); GATE_TXT['G3'] = 'Gate 3 (v4): payback > 6 months at the base case (CBDO $0 attributable for a non-traffic reason)'
GATE_TXT['G2+G3'] = 'Gates 2 and 3: data resale NO-GO; $0 attributable (non-traffic reason)'

# ---- Radar (labs) add-ons, Oct 28 2026: not in v1-v3, so scored here from the saved deal pages and appended after the main ranking ----
# Sub-scores: api/limits/vendor/price are score.py auto-scores on the deal page; gap/passive/sh/bots from the judgments.py theme,
# with the overrides below. Opportunity unassessed (CBDO has not scored these). Plain Python, no model calls.
RADAR_PAGES = os.path.join(HERE, '..', 'raw', 'radar', 'pages')
RADAR_LIST = os.path.join(HERE, '..', 'raw', 'radar', 'radar_all.json')
CFO_DENIED = 'CFO denied (Oct 28 2026): vendor under a year old, 0-4 reviews, a free script covers the job'
RADAR_ADD = {
 'rowso': dict(theme_key='landing_store', note='Radar: AI directory site builder with paid listings (Google Sheet -> SEO directory, Stripe/PayPal 0% fee)',
    role=('ENABLER', 'product: niche directory site with paid listings'),
    ovr={'gap': (2, 'No owned directory builder (capabilities.csv); a free Sheet-to-static-site script covers the job'),
         'overlap': (4, 'No owned directory builder; FlexiFunnels/Pagemaker overlap only on pages + checkout')},
    gate='CFO', free_route='free script (Google Sheet -> static directory pages) covers the job'),
 'pageforge': dict(theme_key='autoblog', note='Radar: WordPress plugin for programmatic SEO pages from CSV/Google Sheets',
    role=None, ovr={}, gate='CFO', free_route='free script (CSV -> WordPress REST API pages) covers the job; T1 has no Sheets sync'),
}

def radar_rows(cols, start_rank):
    import score as S
    lst = {x['slug']: x for x in json.load(open(RADAR_LIST))}
    rows = []
    for slug, cfg in RADAR_ADD.items():
        raw = json.load(open(os.path.join(RADAR_PAGES, slug + '.json'))); lx = lst.get(slug, {})
        J.ASSIGN[slug] = (cfg['theme_key'], cfg['note']); J.OVR[slug] = dict(cfg['ovr'])
        try: d = S.score_deal(raw)
        finally: J.ASSIGN.pop(slug, None); J.OVR.pop(slug, None)
        sc = d['scores']; tk = cfg['theme_key']
        role, role_why = cfg['role'] or role_of(slug, tk)
        pr = d['entry_price'] or 0; rf = d['refund_days'] or 0
        plus = lx.get('plus_discount_price') if lx.get('plus_discount_price') is not None else (round(pr * 0.9, 2) if pr else None)
        fit = sum(sc[k] * FIT_W[k] for k in FIT_W) / 5; total = round(fit * 100 / FIT_MAX, 1)
        mech = 'Watch' if (total >= WATCH_FIT_TOTAL and sc['gap'] >= WATCH_FIT_GAP and sc['passive'] >= 3) else 'Skip'
        flags = ['RADAR (labs) add-on: appended after main ranking', 'opportunity UNASSESSED: excluded, fit rescaled to 100',
                 f'v4 mechanical verdict without CFO gate: {mech}', 'free route: ' + cfg['free_route']]
        if role == 'ENABLER': flags.append('ENABLER: no traffic/audience/listings penalty applies')
        v, why = 'Skip', f"Skip. {CFO_DENIED}. Vendor {d['reasons']['vendor']}; {cfg['free_route']}."
        lifetime = 'Limited License' not in [t.get('plan_type') for t in d['tiers']]
        row = {k: '' for k in cols}
        row.update(slug=slug, name=d['name'], status=lx.get('browse_deal_status', raw.get('browse_deal_status', '')), first_seen='2026-10-28',
                   theme=J.THEMES[tk]['label'], theme_key=tk, role=role, role_basis=role_why, entry_price=pr, plus_price=plus,
                   plus_price_source='radar esbrowse' if lx.get('plus_discount_price') is not None else 'calc 10% off (unverified)', refund_days=rf,
                   refund_deadline_if_bought_nov1=(date(2026, 11, 1) + timedelta(days=rf)).isoformat() if rf else '',
                   deal_end_et=V3.to_et((raw.get('dates') or {}).get('end_date')) if isinstance(raw.get('dates'), dict) else '',
                   v1_total=d['total'], v1_verdict=d['verdict'], v4_total=total, v4_verdict=v, opp_basis='unassessed', gate_failed='CFO',
                   revenue_assumptions='not assessed', api_need_met=sc['api'] >= 3,
                   enabler_queue_index=enabler_queue_index(sc, pr, rf, lifetime) if role == 'ENABLER' else '',
                   change_v1_to_v4='' if v == d['verdict'] else f"{d['verdict']} -> {v}",
                   flags='; '.join(flags), v4_reason=why, **{f'{k}_score': sc[k] for k in FIT_W}, url=d['url'])
        row['rank_v4'] = start_rank + len(rows)
        rows.append(row)
    return rows

def role_of(slug, theme_key):
    if slug in ROLE_OVERRIDE and ROLE_OVERRIDE[slug]: return ROLE_OVERRIDE[slug]
    if theme_key in ENABLER_THEMES: return 'ENABLER', ENABLER_THEMES[theme_key]
    if theme_key in OPERATOR_THEMES: return 'OPERATOR', OPERATOR_THEMES[theme_key]
    return 'OTHER', 'neither creates traffic/product nor needs it (utility, course, dev, admin)'

def ramp_value(mo, months):
    return round(sum(RAMP[:months]) * mo, 2) if mo not in (None, '') else ''

def payback_ramped(cost, mo):
    if not mo: return ''
    cum = 0
    for m in range(1, 25):
        cum += mo * (RAMP[m - 1] if m <= len(RAMP) else 1.0)
        if cum >= cost: return m
    return '>24'

def enabler_queue_index(sc, pr, rf, lifetime):
    """INFORMATIONAL ONLY (orders CBDO's assessment queue for unassessed ENABLERS; never a verdict). 0-100 from recorded v1 sub-scores:
    passive 25, API 15, vendor 15, overlap 10, side-hustle angle 15, price 10, + refund>=60 5, + lifetime 5."""
    s = (sc['passive'] * 25 + sc['api'] * 15 + sc['vendor'] * 15 + sc['overlap'] * 10 + sc.get('sh', 0) * 15 + sc['price'] * 10) / 5
    s += 5 if rf >= 60 else 0
    s += 5 if lifetime else 0
    return round(s, 1)

def main():
    v1 = json.load(open(os.path.join(HERE, 'scores.json')))['deals']
    v2 = {x['slug']: x for x in json.load(open(os.path.join(HERE, 'scores_v2.json')))['deals']}
    v3 = {x['slug']: x for x in json.load(open(os.path.join(HERE, 'scores_v3.json')))['deals']}
    seen = json.load(open(os.path.join(HERE, 'seen.json')))['deals']
    out = []
    for d in v1:
        if d.get('verdict') == 'Unreadable': continue
        slug = d['slug']; tk = J.ASSIGN[slug][0]; sc0 = dict(d['scores']); sc = dict(sc0); s = seen.get(slug, {}); x3 = v3[slug]; x2 = v2.get(slug, {})
        try: raw = json.load(open(os.path.join(HERE, 'raw', slug + '.json')))
        except Exception: raw = {}
        pr = d.get('entry_price') or 0; rf = d.get('refund_days') or 0
        plus = s.get('plus_price') if s.get('plus_price') is not None else (round(pr * 0.9, 2) if pr else None)
        entry_tier = next((t for t in d.get('tiers') or [] if t.get('price') == pr), {})
        lifetime = 'year' not in ' '.join(entry_tier.get('key') or []).lower() and entry_tier.get('plan_type') != 'Limited License'
        role, role_why = role_of(slug, tk)
        flags = []; c = V3.CBDO.get(slug); a = ADJ.get(slug, {})
        pts = dict(c['pts']) if c else None; adj_txt = ''
        if slug in J.OWNED: basis, opp = 'owned', None
        elif c:
            basis = 'assessed (CBDO)'
            if role == 'ENABLER' and a.get('pts'):
                for k, dv in a['pts'].items(): pts[k] += dv
                adj_txt = ', '.join(f'{k} {c["pts"][k]}->{pts[k]}' for k in a['pts'])
            opp = sum(pts.values())
            sc['passive'] = round(pts['TN'] / 3)
            flags.append('passive from CBDO touch-nothing %d/15' % pts['TN'])
        elif slug in J.NOGO or tk in NOGO_THEMES: basis, opp = 'NO-GO', 0
        else:
            basis, opp = 'unassessed', None
            flags += ['opportunity UNASSESSED: excluded, fit rescaled to 100', 'queued for CBDO assessment']
            if role == 'ENABLER': flags.append('ENABLER: no traffic/audience/listings penalty applies; CBDO to value as enabler')
            if role == 'OPERATOR': flags.append('OPERATOR: payoff needs existing traffic/customers (new lines have 0 today)')
        fit = sum(sc[k] * FIT_W[k] for k in FIT_W) / 5
        total = round(fit + opp * OPP_WEIGHT / 100, 1) if opp is not None else round(fit * 100 / FIT_MAX, 1)
        gate = c['gate'] if c else ('G2' if basis == 'NO-GO' else None)
        low, base, high = (c['low'], c['base'], c['high']) if c else (None, None, None)
        pb_base = round(plus / base, 1) if (base and plus) else ''
        pb_ramp = payback_ramped(plus, base) if (base and plus) else ''
        if c and gate is None and base and isinstance(pb_ramp, int) and pb_ramp > 6: gate = 'G3'
        open_fact = a.get('open_fact', c['wait'] if c else '') if c else ''
        if c and a.get('wait_removed'): flags.append('v3 wait removed (traffic/listings dependency): ' + c['wait'])
        api_need_met = (sc['api'] >= 3) or (role == 'ENABLER' and pts is not None and pts['TN'] >= 13 and bool(a.get('api_need')))
        # ---- verdict v4 (default Skip) ----
        if basis == 'owned': v, why = 'Skip', 'Already owned.'
        elif gate: v, why = 'Skip', GATE_TXT[gate] + '.' + (f' {NOT_TRAFFIC[slug]}.' if slug in NOT_TRAFFIC else '')
        else:
            pw, pwatch = sc['passive'] >= 4, sc['passive'] >= 3
            tot_ok = True if role == 'ENABLER' else total >= BUY_TOTAL_OPERATOR
            buy = (basis.startswith('assessed') and opp >= BUY_OPP and tot_ok and pw and sc['vendor'] >= 3 and api_need_met
                   and pr <= NOV_DISCRETIONARY and (rf >= BUY_REFUND_DAYS or pr == 0) and not open_fact)
            if buy:
                v = 'Buy'
                why = (f'BUY CANDIDATE ({role}): opportunity {opp} >= {BUY_OPP}, all gates pass, passive {sc["passive"]}, vendor {sc["vendor"]}, API need met, '
                       f'refund {rf} days, base-case payback {pb_base} mo at run rate / month {pb_ramp} with ramp. Needs leap-of-faith line + Budget Manager sign-off'
                       + (f' and an exception to the S18 ${S18_TEST_CAP} test cap' if pr > S18_TEST_CAP else '') + '.')
            elif basis.startswith('assessed') and opp >= WATCH_OPP and pwatch:
                miss = []
                if opp < BUY_OPP: miss.append(f'opportunity {opp} < {BUY_OPP}')
                if not tot_ok: miss.append(f'v4 total {total} < {BUY_TOTAL_OPERATOR} (OPERATOR)')
                if not pw: miss.append('passive < 4')
                if not api_need_met: miss.append('API need not met')
                if pr > NOV_DISCRETIONARY: miss.append('entry over $100')
                if open_fact: miss.append('pre-purchase fact: ' + open_fact)
                v, why = 'Watch', f'{role}; opportunity >= {WATCH_OPP}, gates pass; not Buy because ' + '; '.join(miss) + '.'
            elif total >= WATCH_FIT_TOTAL and sc['gap'] >= WATCH_FIT_GAP and pwatch:
                v, why = 'Watch', 'Stack-fit route (total >= 60, gap >= 3, passive >= 3); unassessed, cannot be Buy until CBDO assesses it.'
            else:
                v, why = 'Skip', 'Default Skip.' + (' Unassessed: v4 cannot value it until CBDO assesses it.' if basis == 'unassessed' else '')
        if pr > S18_TEST_CAP and v in ('Buy', 'Watch'): flags.append(f'entry ${pr:g} (Plus ${plus}) > S18 $50 test cap: needs Budget Manager exception; uses {plus/NOV_DISCRETIONARY:.0%} of ~$100 Nov discretionary')
        if c and role == 'ENABLER' and slug not in ADJ and slug in NOT_TRAFFIC: flags.append('v4 enabler review: $0 is not a traffic penalty (' + NOT_TRAFFIC[slug] + ')')
        if c: flags.append('CBDO $ ranges are estimates')
        row = dict(slug=slug, name=d['name'], status=s.get('status', 'not in seen.json'), first_seen=s.get('first_seen', ''), theme=d['theme'], theme_key=tk,
                   role=role, role_basis=role_why, entry_price=pr, plus_price=plus,
                   plus_price_source='seen.json' if s.get('plus_price') is not None else 'calc 10% off (unverified)', refund_days=rf,
                   refund_deadline_if_bought_nov1=(date(2026, 11, 1) + timedelta(days=rf)).isoformat() if rf else '',
                   deal_end_et=V3.to_et(s.get('end_date')),
                   v1_total=d['total'], v1_verdict=d['verdict'], v2_total=x2.get('v2_total'), v2_verdict=x2.get('v2_verdict'),
                   v3_total=x3['v3_total'], v3_verdict=x3['v3_verdict'], v3_opp=x3['opportunity_0_100'],
                   v4_total=total, v4_verdict=v, v4_opp='' if opp is None else opp, opp_basis=basis,
                   **{f'v4_opp_{k}': (pts[k] if pts else '') for k, _, _ in CRIT},
                   v4_opp_adjustment=adj_txt, v4_enabler_note=a.get('note', NOT_TRAFFIC.get(slug, '')) if c else '',
                   gate_failed=gate or '', low_mo='' if low is None else low, base_mo='' if base is None else base, high_mo='' if high is None else high,
                   value_60d_low=ramp_value(low, 2), value_60d_base=ramp_value(base, 2), value_60d_high=ramp_value(high, 2),
                   value_6mo_low=ramp_value(low, 6), value_6mo_base=ramp_value(base, 6), value_6mo_high=ramp_value(high, 6),
                   payback_base_runrate_mo=pb_base, payback_base_ramped_month=pb_ramp, payback_low_ramped_month=payback_ramped(plus, low) if (low and plus) else '',
                   revenue_assumptions=c['assump'] if c else 'not assessed', business_line=c['line'] if c else '',
                   api_need=a.get('api_need', '') if c else '', api_need_met=api_need_met, pre_purchase_fact=open_fact, post_purchase_checks=a.get('check', '') if c else '',
                   budget_manager_ask=c['bm'] if c else '',
                   enabler_queue_index=enabler_queue_index(sc0, pr, rf, lifetime) if (basis == 'unassessed' and role == 'ENABLER') else '',
                   partial_est_35=x3.get('partial_est_35', ''),
                   change_v3_to_v4='' if v == x3['v3_verdict'] else f"{x3['v3_verdict']} -> {v}",
                   change_v1_to_v4='' if v == d['verdict'] else f"{d['verdict']} -> {v}",
                   flags='; '.join(f for f in flags if f), v4_reason=why, **{f'{k}_score': sc[k] for k in FIT_W}, url=d['url'])
        out.append(row)
    out.sort(key=lambda r: -r['v4_total'])
    for i, r in enumerate(out, 1): r['rank_v4'] = i
    cols = ['rank_v4'] + [k for k in out[0] if k != 'rank_v4']
    radar = radar_rows(cols, len(out) + 1); out += radar
    for r in radar: print('RADAR', r['slug'], 'v4_total', r['v4_total'], r['v4_verdict'], '|', r['flags'])
    with open(os.path.join(HERE, 'scores_v4.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); [w.writerow(r) for r in out]
    json.dump({'status': STATUS, 'fit_weights': FIT_W, 'opp_weight': OPP_WEIGHT, 'criteria': CRIT, 'ramp': RAMP,
               'thresholds': dict(BUY_OPP=BUY_OPP, BUY_TOTAL_OPERATOR=BUY_TOTAL_OPERATOR, BUY_REFUND_DAYS=BUY_REFUND_DAYS, WATCH_OPP=WATCH_OPP,
                                  WATCH_FIT_TOTAL=WATCH_FIT_TOTAL, WATCH_FIT_GAP=WATCH_FIT_GAP), 'deals': out},
              open(os.path.join(HERE, 'scores_v4.json'), 'w'), indent=1)
    print('n', len(out))
    for k in ('v1_verdict', 'v3_verdict', 'v4_verdict', 'role', 'opp_basis'): print(k, dict(Counter(r[k] for r in out)))
    print('changes v3->v4', [(r['slug'], r['change_v3_to_v4']) for r in out if r['change_v3_to_v4']])
    for r in out:
        if r['v4_verdict'] != 'Skip': print(r['v4_total'], r['v4_verdict'], r['slug'], r['v4_opp'], r['v4_reason'])
    q = sorted([r for r in out if r['opp_basis'] == 'unassessed' and r['role'] == 'ENABLER' and r['status'] == 'current'], key=lambda r: -r['enabler_queue_index'])
    print('unassessed enablers live', len(q))
    for r in q[:12]: print(r['enabler_queue_index'], r['slug'], r['theme'], r['entry_price'], r['v4_total'])

if __name__ == '__main__': main()
