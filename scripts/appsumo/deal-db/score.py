#!/usr/bin/env python3
"""Score every fetched AppSumo deal against James's owned stack. Outputs scores.csv / scores.json."""
import csv, json, glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import judgments as J

WEIGHTS = {'gap': 20, 'overlap': 15, 'api': 10, 'limits': 10, 'vendor': 10, 'passive': 15, 'bots': 5, 'sh': 5, 'price': 10}
NAMES = {'gap': 'Gap filled', 'overlap': 'Overlap (5 = none)', 'api': 'API/webhook/MCP in tier', 'limits': 'Real limits', 'vendor': 'Vendor health',
         'passive': 'Passive fit', 'bots': 'Bots that would use it', 'sh': 'Side-hustle angle', 'price': 'Price/budget fit'}
NOV_BUDGET = 100
CAP = list(csv.DictReader(open('/workspace/appsumo/capabilities.csv')))

def usefulness(owned_label):
    key = re.split(r'[ (]', owned_label.strip())[0].lower()
    if len(key) < 3: return None
    for r in CAP:
        if r['name'].lower().startswith(key):
            return r['usefulness_rerated']
    return None

def entry_plan(d):
    ps = [p for p in d['plans'] if p.get('is_active', True) and not p.get('is_plus_tier')] or d['plans']
    return min(ps, key=lambda p: (p['price'] if p['price'] is not None else 9e9)) if ps else None

def plan_lines(p):
    return (p.get('limits') or []) or (p.get('features') or [])

API_K = re.compile(r'\b(api|mcp|webhooks?|zapier|make\.com|n8n|pabbly)\b', re.I)
def api_score(d, p):
    if not p: return 0, 'No plan data'
    pos, neg = [], []
    for l in plan_lines(p):
        if not API_K.search(l): continue
        v = l.split(':', 1)[1].strip().lower() if ':' in l else ''
        (neg if re.match(r'^(no|0\b|none|n/a)', v) or re.search(r'\b0 api', l.lower()) else pos).append(l.strip())
    fl = p.get('flags') or {}
    if pos:
        top = 5 if any(re.search(r'mcp|api', x, re.I) for x in pos) else 3
        return top, 'Entry tier lists: ' + '; '.join(pos[:3])
    if neg:
        return 1, 'Entry tier says: ' + '; '.join(neg[:2])
    anyf = d.get('flags_any_text') or {}
    hits = [k for k in ('api', 'mcp', 'webhook', 'zapier', 'make', 'n8n', 'pabbly') if anyf.get(k)]
    if hits:
        return 2, 'Page text mentions ' + '/'.join(hits) + ' but the entry-tier list does not confirm it (unverified)'
    return 0, 'No API, webhook or MCP mentioned for this deal'

def limits_score(d, p):
    if not p: return 0, 'No plan data'
    lines = plan_lines(p)
    txt = ' '.join(lines).lower()
    if p.get('plan_type') == 'Limited License' or p.get('interval'):
        return 1, f"Time-limited plan ({p.get('interval_count') or 1} {p.get('interval') or 'term'}), not lifetime" + ('; ' + '; '.join(lines[:3]) if lines else '')
    if not lines:
        return 3, 'No metered limits listed (content/download or single-tier deal)'
    nos = sum(1 for l in lines if re.search(r':\s*(no|0)\b', l.lower()))
    frac = nos / max(1, len(lines))
    sc = 5 - round(4 * frac)
    if re.search(r'lifetime (use|total)|one[- ]time|for lifetime', txt): sc = min(sc, 2)
    if re.search(r'unlimited', txt): sc = min(5, sc + 1)
    shown = [l for l in lines if not re.search(r':\s*yes$', l.lower())][:4] or lines[:4]
    return max(0, min(5, sc)), f"{nos}/{len(lines)} entry-tier items are No/0. Key: " + '; '.join(shown)

def vendor_score(d):
    n, r = int(d.get("review_count") or 0), float(d.get("average_rating") or 0)
    f = ((d.get('vendor') or {}).get('founded_at') or '')[:7]
    sc = 2; bits = [f"{n} reviews, {r:.2f} avg" if n else '0 reviews']
    if n >= 50 and r >= 4.5: sc += 2
    elif n >= 20 and r >= 4.3: sc += 1
    if n and r < 4.0: sc -= 1
    if n < 5: sc -= 1
    if f:
        bits.append('founded ' + f)
        y = int(f[:4]); sc += 1 if y <= 2021 else (-1 if y >= 2025 else 0)
    else: bits.append('founded date not disclosed')
    rf_terms = [t for t in (d.get('qa_red_flags') or []) if t]
    if rf_terms: sc -= 1; bits.append('Q&A red-flag terms present')
    if (d.get('refundable_days') or 0) == 0 and (d.get('price') or 0) > 0: sc -= 1; bits.append('non-refundable')
    return max(0, min(5, sc)), '; '.join(bits)

def price_score(d, p):
    pr = p['price'] if p else d.get('price') or 0
    rf = d.get('refundable_days') or 0
    if pr == 0: sc = 5
    elif pr <= 30: sc = 4
    elif pr <= 60: sc = 3
    elif pr <= NOV_BUDGET: sc = 2
    else: sc = 0
    if pr and rf == 0: sc = max(0, sc - 1)
    why = f"Entry ${pr:g} vs ~${NOV_BUDGET} November discretionary (no business tool budget); refund {rf} days"
    if pr > NOV_BUDGET: why += ' — over budget'
    return sc, why

def overlap_score(slug, th):
    if slug in J.OWNED: return 0, 'Already owned: ' + J.ASSIGN[slug][1].split('(', 1)[-1].rstrip(')')
    owned = th['owned']
    if not owned or owned[0].startswith('none'): return 5, 'No owned tool in this capability' + (f" ({owned[0]})" if owned else '')
    tags = []; worst = 5
    for o in owned:
        u = usefulness(o)
        tags.append(f"{o}" + (f" [{u}]" if u else ''))
        worst = min(worst, {'High': 1, 'Med': 2, 'Low': 3}.get(u, 2))
    return worst, 'Overlaps owned: ' + ', '.join(tags[:6])

def bots_score(th, api):
    b = th['bots']; base = {0: 0, 1: 2, 2: 3}.get(len(b), 4)
    if b and api >= 4: base = min(5, base + 1)
    return base, (', '.join(b) if b else 'No bot would use it')

def verdict(slug, sc, total, p):
    o = J.OVR.get(slug, {})
    if 'verdict' in o: return o['verdict']
    if slug in J.OWNED: return 'Skip', 'Already owned.'
    if slug in J.NOGO: return 'Skip', 'NO-GO category per Side Hustle rulings (lead lists / reputation / client service).'
    pr = p['price'] if p else 0
    if total >= 75 and sc['gap'] >= 4 and sc['passive'] >= 4 and sc['vendor'] >= 3 and sc['overlap'] >= 3 and pr <= NOV_BUDGET:
        return 'Buy', 'Clears every Buy gate (total>=75, gap>=4, passive>=4, vendor>=3, low overlap, entry <= $100).'
    if total >= 60 and sc['gap'] >= 3:
        return 'Watch', 'Real gap fill but fails at least one Buy gate.'
    return 'Skip', 'Default Skip: no clear gap fill for passive use.'

def score_deal(d):
    slug = d['slug']; th_key, note = J.ASSIGN[slug]; th = J.THEMES[th_key]; p = entry_plan(d)
    sc, rs = {}, {}
    sc['gap'], rs['gap'] = th['gap']
    sc['overlap'], rs['overlap'] = overlap_score(slug, th)
    sc['api'], rs['api'] = api_score(d, p)
    sc['limits'], rs['limits'] = limits_score(d, p)
    sc['vendor'], rs['vendor'] = vendor_score(d)
    sc['passive'], rs['passive'] = th['passive']
    sc['bots'], rs['bots'] = bots_score(th, sc['api'])
    sc['sh'], rs['sh'] = th['sh']
    sc['price'], rs['price'] = price_score(d, p)
    if slug in J.OWNED: sc['gap'], rs['gap'] = 0, 'Already owned'
    for k, v in J.OVR.get(slug, {}).items():
        if k in sc: sc[k], rs[k] = v
    total = round(sum(sc[k] * WEIGHTS[k] for k in WEIGHTS) / 5, 1)
    if p and (p.get('plan_type') == 'Limited License'): total = round(total - 5, 1)  # annual-plan penalty
    v, vr = verdict(slug, sc, total, p)
    tiers = [{'name': x.get('name'), 'price': x.get('price'), 'codes': x.get('codes'), 'plan_type': x.get('plan_type'), 'plus': x.get('is_plus_tier'),
              'key': plan_lines(x)[:6]} for x in sorted(d['plans'], key=lambda x: (x.get('price') or 0))]
    return {'slug': slug, 'name': d['name'], 'url': d['url'], 'theme': th['label'], 'note': note, 'verdict': v, 'verdict_reason': vr, 'total': total,
            'scores': sc, 'reasons': rs, 'entry_price': p['price'] if p else d.get('price'), 'entry_tier': p.get('name') if p else None,
            'refund_days': d.get('refundable_days'), 'rating': d.get('average_rating'), 'reviews': d.get('review_count'), 'questions': d.get('question_count'),
            'buyers': d.get('current_purchases'), 'stack_max': d.get('plan_stack_count'), 'ending_soon': d.get('is_ending_soon'),
            'end_date': (d.get('dates') or {}).get('end_date') if isinstance(d.get('dates'), dict) else None, 'founded': (d.get('vendor') or {}).get('founded_at'),
            'redeem_within_days': d.get('redeem_within_days'), 'tiers': tiers, 'bots': th['bots']}

def main():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, 'raw', '*.json'))):
        d = json.load(open(f))
        if d.get('http') != '200' or not d.get('plans') and not d.get('name'):
            out.append({'slug': d.get('slug'), 'verdict': 'Unreadable', 'total': 0}); continue
        out.append(score_deal(d))
    out.sort(key=lambda r: -r['total'])
    json.dump({'weights': WEIGHTS, 'criteria': NAMES, 'deals': out}, open(os.path.join(HERE, 'scores.json'), 'w'), indent=1)
    with open(os.path.join(HERE, 'scores.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['rank', 'slug', 'name', 'verdict', 'total_0_100', 'entry_price', 'entry_tier', 'refund_days', 'rating', 'reviews', 'theme'] +
                   [f'{k}_score' for k in WEIGHTS] + [f'{k}_reason' for k in WEIGHTS] + ['verdict_reason', 'url'])
        for i, r in enumerate(out, 1):
            if r['verdict'] == 'Unreadable': w.writerow([i, r['slug'], '', 'Unreadable']); continue
            w.writerow([i, r['slug'], r['name'], r['verdict'], r['total'], r['entry_price'], r['entry_tier'], r['refund_days'], r['rating'], r['reviews'], r['theme']] +
                       [r['scores'][k] for k in WEIGHTS] + [r['reasons'][k] for k in WEIGHTS] + [r['verdict_reason'], r['url']])
    from collections import Counter
    print(Counter(r['verdict'] for r in out))
    for r in out[:25]: print(r['total'], r['verdict'], r['slug'], r['entry_price'], r['scores'])

if __name__ == '__main__': main()
