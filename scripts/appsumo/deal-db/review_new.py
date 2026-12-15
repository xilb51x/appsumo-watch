#!/usr/bin/env python3
"""review_new.py - find new or changed AppSumo deals and write review briefs for James.

  python3 review_new.py                 # pull esbrowse, diff against seen.json, write new/<date>/*.md, update seen.json
  python3 review_new.py --no-update     # same, but do not touch seen.json (dry run)
  python3 review_new.py --init          # (re)build seen.json from the current listing, no briefs
  python3 review_new.py --seen X.json --out DIR --date YYYY-MM-DD
  python3 review_new.py --no-radar      # skip the AppSumo Radar (labs) pull
  python3 review_new.py --radar-listing F.json   # use a saved Radar esbrowse list instead of pulling (testing)

Radar (Oct 28 2026): AppSumo Radar early-stage 'labs' lifetime deals are not in the normal esbrowse listing, so they are pulled from
https://appsumo.com/api/v2/deals/esbrowse/?is_labs=true&type=lifetime-deal (all pages) and merged into the same seen.json,
tagged is_labs=true, and diffed exactly like normal deals. If the Radar pull fails, existing Radar entries are carried over
(not marked gone). Plain Python + curl only; no LLM/AI model calls anywhere in this script.

What counts as a change (vs seen.json): new slug; entry price or Plus price; tier list (names+prices, needs page fetch);
rating moved >=0.1 or review count +5; ending-soon / end-date change; deal gone from listing (logged only).
Numbers in briefs come straight from the AppSumo esbrowse API and the deal page __NEXT_DATA__; nothing is invented.
"""
import argparse, csv, datetime, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import asdeal
import score as S          # reuse auto-scorers (api/limits/vendor/price) + weights
import judgments as J

CAP = list(csv.DictReader(open('/workspace/appsumo/capabilities.csv')))
# AppSumo taxonomy subcategory -> capability_pool name in capabilities.csv / capability-pools.md section
SUB2POOL = {
 'ai-writing-copywriting': ('ai_writing', 1), 'content-strategy': ('ai_writing', 1), 'blogging': ('ai_writing', 1),
 'ai-photos': ('image_gen', 2), 'design-tools': ('image_gen', 2), 'photo-editing': ('image_gen', 2), 'stock-photos': ('stock_media', 2), 'branding': ('image_gen', 2),
 'ai-video': ('video_gen', 3), 'video-editing': ('video_gen', 3), 'video': ('video_gen', 3), 'screen-recording': ('video_gen', 3),
 'music-audio': ('music_audio', 4), 'ai-voice': ('music_audio', 4), 'voice-dictation': ('transcription_summaries', 11),
 'social-media-management': ('social_posting', 5), 'influencer-ugc': ('social_engagement', 5),
 'email-marketing': ('email_sending', 6), 'cold-email': ('email_sending', 6), 'email-inbox-management': ('email_aliases', 7),
 'web-scraping': ('scraping_data', 8), 'sales-outreach': ('lead_data', 8), 'crm': ('lead_data', 8),
 'investing-crypto': ('stock_data', 9),
 'seo': ('seo_keywords', 10), 'geo-ai-search-optimization': ('seo_keywords', 10), 'website-analytics': ('seo_keywords', 10),
 'ai-notetakers': ('transcription_summaries', 11),
 'form-builders': ('forms_surveys', 13), 'lead-capture-forms': ('forms_surveys', 13), 'feedback-reviews': ('forms_surveys', 13),
 'website-builders': ('landing_pages', 14), 'online-stores': ('landing_pages', 14), 'lms-course-builders': ('landing_pages', 14),
 'invoicing': ('bookkeeping', 15), 'books': ('books_ebooks', 16), 'project-management': ('project_mgmt', 19), 'task-management': ('project_mgmt', 19),
 'paid-ads-retargeting': ('ads_mgmt', 18), 'workflow-automation': ('automation_glue', 20), 'no-code-automation': ('automation_glue', 20),
 'apis-integrations': ('automation_glue', 20), 'ai-agents': ('ai_chat_agents', 21), 'chatbots': ('ai_chat_agents', 21),
 'data-reporting': ('reporting_data', 21), 'scheduling-bookings': ('scheduling', 21), 'calendar-scheduling': ('scheduling', 21), 'scheduling': ('scheduling', 21),
 'sms-marketing': ('phone_sms', 21), 'whatsapp-messaging': ('phone_sms', 21), 'e-signatures-legal': ('legal_templates', 21),
}
NOGO_WORDS = re.compile(r'review (request|generation)|reputation management|done.for.you|lead (list|database|scrap)|google maps scrap|yellow ?pages|white.?label (seo|report)', re.I)
TRADING = re.compile(r'\b(options? (flow|chain|screener)|short interest|macro|schwab|unusual options|implied volatility|\bIV\b|dark pool|13f|insider trad)', re.I)

RADAR_URL = asdeal.BASE + '/api/v2/deals/esbrowse/?is_labs=true&type=lifetime-deal&sort={sort}&per_page={per_page}&page={page}'

def _radar_pass(sort, per_page):
    deals, page, total = [], 1, None
    while True:
        code, t = asdeal.curl(RADAR_URL.format(sort=sort, per_page=per_page, page=page))
        if code != '200': raise RuntimeError(f'radar esbrowse {sort} page {page}: http {code}')
        d = json.loads(t); m = d.get('meta') or {}
        deals += d.get('deals', []); total = m.get('total_results', total)
        if page >= m.get('total_pages', 1): break
        page += 1
        import time; time.sleep(0.5)
    return deals, total

def esbrowse_radar(per_page=50):
    """All AppSumo Radar (labs) lifetime deals, every page, de-duplicated by slug. Read-only HTTP (curl); no login, no payment.
    Unsorted paging shifts between requests (dupes + misses: 140-154 of 164 on Oct 28 2026), so page with sort=latest and,
    if the unique count is still short of meta.total_results, union a sort=oldest pass."""
    deals, total = _radar_pass('latest', per_page)
    if total and len({x.get('slug') for x in deals}) < total:
        more, _ = _radar_pass('oldest', per_page); deals += more
    seen, out = set(), []
    for x in deals:
        if x.get('slug') and x['slug'] not in seen:
            seen.add(x['slug']); x['is_labs'] = True; out.append(x)
    if total and len(out) < total: print(f'WARNING radar: {len(out)} unique of {total} reported')
    return out

def _one(x): return re.sub(r'\s+', ' ', str(x or '')).strip()

def today(): return datetime.date.today().isoformat()

def listing_record(x):
    dr = x.get('deal_review') or {}; dt = x.get('dates') or {}
    return {'name': x.get('public_name'), 'price': x.get('price'), 'plus_price': x.get('plus_discount_price'),
            'rating': dr.get('average_rating'), 'reviews': dr.get('review_count'), 'end_date': dt.get('end_date'),
            'ending_soon': bool((dt.get('timer_reason') or {}).get('reason')), 'status': x.get('browse_deal_status'),
            'subcategory': _sub(x), 'is_labs': bool(x.get('is_labs')),
            'card_description': _one(x.get('card_description'))[:300] or None}

def _sub(x):
    t = x.get('taxonomy'); v = t.get('subcategory') if isinstance(t, dict) else None
    return v.get('value_enumeration') if isinstance(v, dict) else v

def tier_sig(d):
    return [[p.get('name'), p.get('price')] for p in sorted(d.get('plans') or [], key=lambda p: (p.get('price') or 0))]

def diff(old, new):
    ch = []
    if old.get('price') != new['price']: ch.append(f"price ${old.get('price')} -> ${new['price']}")
    if old.get('plus_price') != new['plus_price']: ch.append(f"Plus price ${old.get('plus_price')} -> ${new['plus_price']}")
    try:
        if abs(float(old.get('rating') or 0) - float(new['rating'] or 0)) >= 0.1: ch.append(f"rating {old.get('rating')} -> {new['rating']}")
    except Exception: pass
    if (new['reviews'] or 0) - (old.get('reviews') or 0) >= 5: ch.append(f"reviews {old.get('reviews')} -> {new['reviews']}")
    if old.get('end_date') != new['end_date']: ch.append(f"end date {old.get('end_date')} -> {new['end_date']}")
    if bool(old.get('ending_soon')) != new['ending_soon'] and new['ending_soon']: ch.append('now ENDING SOON')
    return ch

def prefill(d):
    sub = _sub(d)
    pool, sec = SUB2POOL.get(sub, (None, None))
    owned = [r for r in CAP if pool and pool in (r.get('capability_pool') or '')]
    text = ' '.join([d.get('name') or '', d.get('card_description') or '', (d.get('story_text') or '')[:4000]])
    name_hits = [r['name'] for r in CAP if len(r['name']) > 3 and re.search(r'\b' + re.escape(r['name'].split(' (')[0]) + r'\b', d.get('name') or '', re.I)]
    known = J.ASSIGN.get(d['slug'])
    return {'subcategory': sub, 'pool': pool, 'pool_section': sec, 'owned_in_pool': owned, 'name_hits': name_hits, 'known_theme': known,
            'nogo_hint': bool(NOGO_WORDS.search(text)), 'trading_hint': sorted(set(m.group(0).lower() for m in TRADING.finditer(text)))[:8]}

def auto_scores(d):
    p = S.entry_plan(d); out = {}
    for k, fn in (('api', S.api_score), ('limits', S.limits_score), ('price', S.price_score)):
        try: out[k] = fn(d, p)
        except Exception as ex: out[k] = (None, f'auto-score error {ex!r}')
    try: out['vendor'] = S.vendor_score(d)
    except Exception as ex: out['vendor'] = (None, f'auto-score error {ex!r}')
    return p, out

def brief(d, why, pf, p, au, lst):
    L = []; a = L.append
    a(f"# {d['name']}  \n{d['url']}\n")
    a(f"**Why in this batch:** {'; '.join(why)}  \n**Fetched:** {d.get('fetched_at')}\n")
    a('## Facts (from the deal page / esbrowse API)')
    a(f"- Entry tier: {p.get('name') if p else 'n/a'} at ${p.get('price') if p else d.get('price')} (Plus price on listing: ${lst.get('plus_price')})")
    a(f"- Refund window: {d.get('refundable_days')} days; redeem within: {d.get('redeem_within_days')} days; max stack: {d.get('plan_stack_count')}")
    a(f"- Rating: {d.get('average_rating')} from {d.get('review_count')} reviews; distribution {d.get('rating_dist')}; questions {d.get('question_count')}; buyers {d.get('current_purchases')}")
    a(f"- Vendor founded: {(d.get('vendor') or {}).get('founded_at') or 'not disclosed'}; dates {d.get('dates')}; ending soon: {d.get('is_ending_soon')}")
    a(f"- Plan types: {d.get('unique_plan_types')}; time-limited plans: {d.get('time_limited_plans')}")
    a('\n### Tiers')
    for t in sorted(d.get('plans') or [], key=lambda t: (t.get('price') or 0)):
        a(f"- **{t.get('name')}** ${t.get('price')} ({t.get('plan_type')}{', Plus' if t.get('is_plus_tier') else ''}{', inactive' if not t.get('is_active', True) else ''}): " + '; '.join(S.plan_lines(t)[:14]))
    a('\n### Pre-fill: overlap and gap')
    a(f"- AppSumo subcategory `{pf['subcategory']}` -> capability pool `{pf['pool']}`" + (f" (capability-pools.md section {pf['pool_section']})" if pf['pool_section'] else ' (no mapped pool: judge by hand)'))
    if pf['owned_in_pool']:
        a('- Owned tools in that pool (capabilities.csv): ' + '; '.join(f"{r['name']} [{r.get('usefulness_rerated') or '?'}] {r.get('tier_owned','')}" for r in pf['owned_in_pool'][:10]))
    else: a('- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)')
    if pf['name_hits']: a(f"- **Name matches an owned tool:** {', '.join(pf['name_hits'])} -> likely ALREADY OWNED or an upgrade")
    if pf['known_theme']: a(f"- Previously scored theme: {pf['known_theme'][0]} ({pf['known_theme'][1]})")
    if pf['nogo_hint']: a('- **NO-GO hint:** text matches a ruled-out category (reviews/reputation, done-for-you, lead lists, SEO reports). Default Skip.')
    if pf['trading_hint']: a(f"- **Trading-gap keywords:** {', '.join(pf['trading_hint'])} (check against options flow / macro / short interest gaps)")
    a('\n### Auto-scores (0-5)')
    for k in ('api', 'limits', 'vendor', 'price'): a(f"- {S.NAMES[k]}: **{au[k][0]}** - {au[k][1]}")
    if d.get('qa_red_flags') and any(d['qa_red_flags']): a(f"- Q&A red-flag terms: {', '.join(x for x in d['qa_red_flags'] if x)}")
    if d.get('unanswered_top_questions'): a(f"- Unanswered top questions: {d['unanswered_top_questions']}")
    if d.get('reviews_summary'): a(f"\n> AppSumo review summary: {d['reviews_summary'][:700]}")
    if d.get('faqs'):
        a('\n### FAQ (first 6)')
        for f in d['faqs'][:6]: a(f"- **{_one(f.get('q') or f.get('question'))[:160]}** {_one(f.get('a') or f.get('answer'))[:300]}")
    if d.get('top_questions'):
        a('\n### Top Q&A')
        for q in d['top_questions'][:5]:
            a(f"- {q.get('created')} **{_one(q.get('title'))[:120]}** {_one(q.get('text'))[:250]}")
            a(f"  - founder: {_one(q.get('founder_reply'))[:350]}" if q.get('founder_replied') else '  - (no founder reply)')
    a('\n## Rubric (fill in; weights from score.py)')
    a('| Criterion | Weight | Score 0-5 | Reason |\n|---|---|---|---|')
    for k, w in S.WEIGHTS.items():
        pre = au.get(k, (None, ''))[0]
        a(f"| {S.NAMES[k]} | {w} | {'' if pre is None else pre} | |")
    a('\nTotal = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  ')
    a('Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  ')
    a('Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.\n')
    a('**Verdict:** _Buy / Watch / Skip_  \n**Reason:** ')
    a('\n_Next: read full Q&A with `python3 qa_fetch.py ' + d['slug'] + '` then `python3 qa_scan.py ' + d['slug'] + '`._')
    return '\n'.join(L) + '\n'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seen', default=os.path.join(HERE, 'seen.json')); ap.add_argument('--out', default=os.path.join(HERE, 'new'))
    ap.add_argument('--date', default=today()); ap.add_argument('--no-update', action='store_true'); ap.add_argument('--init', action='store_true')
    ap.add_argument('--check-tiers', action='store_true', help='fetch every deal page (~30 s, 8 threads) to catch tier/price-ladder changes on unflagged deals')
    ap.add_argument('--listing', help='use a saved esbrowse JSON list instead of pulling (testing)')
    ap.add_argument('--no-radar', action='store_true', help='skip the AppSumo Radar (labs) pull')
    ap.add_argument('--radar-listing', help='use a saved Radar esbrowse JSON list instead of pulling (testing)')
    a = ap.parse_args()
    listing = json.load(open(a.listing)) if a.listing else asdeal.esbrowse_all()
    cur = {x['slug']: listing_record(x) for x in listing}
    n_main = len(cur)
    seen = json.load(open(a.seen)) if os.path.exists(a.seen) else {'deals': {}}
    old = seen.get('deals', {})
    radar, radar_err = [], None
    if not a.no_radar:
        try: radar = json.load(open(a.radar_listing)) if a.radar_listing else esbrowse_radar()
        except Exception as ex: radar_err = repr(ex); print('WARNING radar pull failed, carrying Radar entries over:', radar_err)
    for x in radar:
        r = listing_record(x); r['is_labs'] = True
        if x['slug'] in cur: cur[x['slug']]['is_labs'] = True   # listed in both: keep the main record, tag it
        else: cur[x['slug']] = r
    n_radar = len(radar)
    radar_ok = bool(radar) and not radar_err and not a.no_radar
    # Radar pull skipped/failed: old labs entries are not 'gone', carry them as-is
    carry = {s: v for s, v in old.items() if s not in cur and v.get('is_labs') and not radar_ok}
    if a.init:
        for s, r in cur.items(): r.update(first_seen=a.date, last_seen=a.date, tiers=(old.get(s) or {}).get('tiers'))
        # seed tier signatures from raw/ pages already fetched
        for s, r in cur.items():
            f = os.path.join(HERE, 'raw', s + '.json')
            if not r.get('tiers') and os.path.exists(f): r['tiers'] = tier_sig(json.load(open(f)))
        keep = {s: v for s, v in old.items() if s not in cur and s not in carry}
        for v in keep.values(): v['status'] = 'gone'
        keep.update(carry)
        # deals scanned earlier (raw/) but missing from today's listing: keep them so they are not re-flagged as new
        import glob
        for f in glob.glob(os.path.join(HERE, 'raw', '*.json')):
            s = os.path.basename(f)[:-5]
            if s in cur or s in keep: continue
            d = json.load(open(f)); dt = d.get('dates') or {}
            keep[s] = {'name': d.get('name'), 'price': d.get('price'), 'plus_price': None, 'rating': d.get('average_rating'), 'reviews': d.get('review_count'),
                       'end_date': dt.get('end_date') if isinstance(dt, dict) else None, 'ending_soon': d.get('is_ending_soon'), 'status': 'not in listing (page only)',
                       'subcategory': (d.get('taxonomy') or {}).get('subcategory'), 'first_seen': a.date, 'last_seen': a.date, 'tiers': tier_sig(d)}
        json.dump({'updated': a.date, 'count': len(cur), 'deals': {**keep, **cur}}, open(a.seen, 'w'), indent=1)
        print(f'seen.json initialised with {len(cur)} live deals (+{len(keep)} gone kept)'); return
    todo = {}
    for s, r in cur.items():
        if s not in old: todo[s] = ['NEW deal']
        else:
            ch = diff(old[s], r)
            if ch: todo[s] = ch
    pages = {}
    if a.check_tiers:
        from concurrent.futures import ThreadPoolExecutor
        cand = [s for s in cur if s in old and s not in todo]
        with ThreadPoolExecutor(8) as ex:
            for s, (d, err) in zip(cand, ex.map(asdeal.fetch_deal, cand)):
                if d and old[s].get('tiers') and old[s]['tiers'] != tier_sig(d): todo[s] = []; pages[s] = d
    gone = [s for s, v in old.items() if s not in cur and s not in carry and v.get('status') not in ('gone', 'not in listing (page only)')]
    outdir = os.path.join(a.out, a.date); os.makedirs(outdir, exist_ok=True)
    index, errors = [], {}
    # tier check needs page fetch: fetch flagged deals, plus (cheap) everything if <= 400 deals? keep it to flagged ones.
    for s, why in sorted(todo.items()):
        if cur[s].get('is_labs'): why = ['RADAR (labs)'] + why
        d, err = (pages[s], None) if s in pages else asdeal.fetch_deal(s)
        if not d: errors[s] = err; index.append((s, why, None, 'UNREADABLE: ' + str(err))); continue
        ts = tier_sig(d)
        if s in old and old[s].get('tiers') and old[s]['tiers'] != ts: why = why + [f"tiers {old[s]['tiers']} -> {ts}"]
        cur[s]['tiers'] = ts
        pf = prefill(d); p, au = auto_scores(d)
        open(os.path.join(outdir, s + '.md'), 'w').write(brief(d, why, pf, p, au, cur[s]))
        json.dump(d, open(os.path.join(outdir, s + '.json'), 'w'), indent=1)
        index.append((s, why, p, f"{pf['pool'] or 'unmapped'}; owned in pool: {len(pf['owned_in_pool'])}" + ('; NO-GO hint' if pf['nogo_hint'] else '') + ('; TRADING' if pf['trading_hint'] else '')))
    with open(os.path.join(outdir, 'INDEX.md'), 'w') as f:
        f.write(f"# AppSumo new/changed deals - {a.date}\n\nListing: {len(cur)} live deals ({n_main} main + {n_radar} Radar/labs{'; RADAR PULL FAILED: ' + radar_err if radar_err else ''}); flagged {len(todo)}; gone since last run {len(gone)}; unreadable {len(errors)}\n\n")
        f.write('| Deal | Entry | Why | Pre-fill |\n|---|---|---|---|\n')
        for s, why, p, note in index:
            f.write(f"| [{s}]({s}.md) ([page](https://appsumo.com/products/{s}/)) | {('$%s %s' % (p.get('price'), p.get('name'))) if p else '-'} | {'; '.join(why)} | {note} |\n")
        if gone: f.write('\nGone from listing: ' + ', '.join(gone) + '\n')
    if not a.no_update:
        for s, r in cur.items():
            r['first_seen'] = (old.get(s) or {}).get('first_seen', a.date); r['last_seen'] = a.date
            if not r.get('tiers'): r['tiers'] = (old.get(s) or {}).get('tiers')
        keep = {s: v for s, v in old.items() if s not in cur and s not in carry}
        for v in keep.values(): v['status'] = 'gone'
        json.dump({'updated': a.date, 'count': len(cur), 'deals': {**keep, **carry, **cur}}, open(a.seen, 'w'), indent=1)
    print(f"listing {len(cur)} ({n_main} main + {n_radar} radar{', RADAR FAILED' if radar_err else ''}) | flagged {len(todo)} | gone {len(gone)} | unreadable {len(errors)} | briefs in {outdir}" + ('' if not a.no_update else ' | seen.json NOT updated'))
    for s, why, p, note in index: print(' -', s, '|', '; '.join(why)[:140])

if __name__ == '__main__': main()
