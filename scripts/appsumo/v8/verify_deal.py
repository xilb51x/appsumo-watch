"""verify_deal.py - deterministic automated deal verification for AppSumo Watch v8.2 (James t92u/t93u, Dec 3 2026:
"there should never be a verify tag at all ... thats our automations job too").
ZERO LLM tokens, stdlib only, pure functions (no network): it reads the structured AppSumo deal JSON (deal-db / build_dossier.py output),
the v8.2 API lens result, the credit-model parser result, the review record and the owned-stack gap, and turns a regex-tagged Buy/Test
into a FINAL verdict. It never emits 'Verify'. Outcomes:
  pass (no fails)          -> verdict kept (Buy stays Buy: function stated on the AppSumo card, API verified on the AppSumo page/docs, Proven reviews,
                              recurring credits, no owned overlap, cloud runtime), tag_source = 'auto_verified'
  soft fails only          -> capped at Test (buy the recommended tier inside the refund window), tag_source = 'auto_verified'
  hard fail                -> capped at Watch (or Skip when the deal has ended); tag_source stays 'regex' if the function tag itself failed
  gates (Dec 4 2026)       -> BYOK-only AI cost / core feature locked to another plan / heavy overlap / unverified gate = hard fail (Watch; Skip when BYOK adds no other value)
Hand-audited deals (overrides_v8.OVR with `functions`) never reach this step: they are tag_source = 'verified'.
"""
import re, datetime as dt

I = re.I
DIGITAL_ASSET = re.compile(r'\b(templates?|template bundle|e-?book|playbook|swipe file|checklists?|masterclass|mini-?course|guide|cheat ?sheets?|presets?|stock (photos?|videos?)|icons? pack|bundle of)\b', I)
SOFTWARE_HINT = re.compile(r'\b(dashboard|workspace|seats?|users?|projects?|credits?|api|integrations?|sites?|accounts?|monitors?|workflows?)\b', I)
STOP = re.compile(r'\s(TL;DR|Hey Sumo-?lings|Hi,? Sumo-?lings|Hello)\b', I)

def identity_text(d, strip, head_chars=140):
    """What the vendor says the product IS: name + card description + the overview headline (text before 'TL;DR' / greeting, max 140 chars)."""
    ov = strip(d.get('overview_text') or d.get('story_text') or '')
    m = STOP.search(ov); head = ov[:m.start()] if m else ov
    return strip(' '.join([d.get('name') or '', d.get('card_description') or '', head[:head_chars]]))

def function_confirmed(prim, d, func_rx, strip, body):
    """-> (level, why). level 2 = stated in the AppSumo card (name + card_description) and recurs in the body (>=2 hits): Buy-grade.
    level 1 = stated only in the overview headline (Test-grade). level 0 = not what the vendor says the product is (hard fail)."""
    if not prim or prim == 'other' or prim not in func_rx: return 0, 'no primary function tag'
    rx = func_rx[prim]; hits = len(rx.findall(body))
    card = strip(' '.join([d.get('name') or '', d.get('card_description') or '']))
    idt = identity_text(d, strip)
    if hits < 2: return 0, f'"{prim}" appears only {hits}x in the deal body'
    if rx.search(card): return 2, f'"{prim}" confirmed by the AppSumo card and {hits} body mentions'
    if rx.search(idt): return 1, f'"{prim}" only in the overview headline ({hits} body mentions); card does not state it'
    return 0, f'"{prim}" is not what the vendor headline says the product is ({idt[:90]!r})'

def is_digital_asset(d, plans):
    nm = ' '.join([d.get('name') or '', d.get('card_description') or ''])
    lim = ' '.join(' '.join(map(str, (p.get('limits') or []))) for p in plans)
    return bool(DIGITAL_ASSET.search(nm)) and not SOFTWARE_HINT.search(lim)

def order_idx(x): return ['Skip', 'Watch', 'Test', 'Buy'].index(x)

def auto_verify(d, *, prim, funcs, func_rx, strip, body, plans, api, credit_model, confidence, n_reviews, rating, low_reviews,
                runtime, gap, owned_cov, deadline_dt, run_dt, verdict, gates=None):
    """Returns dict(verdict, tag_src, passed, checks[list[str]], hard[list[str]], soft[list[str]]). `verdict` is the scorer's Buy/Test candidate."""
    hard, soft, ok = [], [], []
    to = None                                       # hard cap target
    # 1. deal is live on the run date (not just at fetch time)
    ended = d.get('has_ended') is True or str(d.get('deal_status') or '').lower() == 'ended' or (deadline_dt is not None and run_dt is not None and deadline_dt < run_dt)
    if ended: hard.append('deal has ended on the run date'); to = 'Skip'
    else: ok.append('deal live')
    # 2. the function tag is real (vendor headline + recurrence)
    lvl, fwhy = function_confirmed(prim, d, func_rx, strip, body); fc = lvl > 0
    if lvl == 2: ok.append('function ' + fwhy)
    elif lvl == 1: soft.append('function ' + fwhy)
    else: hard.append('function NOT confirmed: ' + fwhy); to = to or 'Watch'
    # 3. a software tool, not a template/ebook/course download
    if is_digital_asset(d, plans): hard.append('digital asset (templates/ebook/guide), not a software tool'); to = to or 'Watch'
    # 4. API lens is verified, and the LTD includes it
    if api.get('pending'): hard.append('API not verified yet'); to = to or 'Watch'
    elif api.get('ltd') == 'not_stated': soft.append('vendor has an API/MCP but the AppSumo page does not say the LTD includes it')
    elif api.get('conflict'): soft.append('API evidence conflicts (AppSumo says no on some text)')
    elif str(api.get('basis') or '').startswith('vendor_site'): soft.append('API seen only in vendor-site page text (no docs/OpenAPI/AppSumo tier row)')
    else: ok.append(f"API {api.get('status')} ({api.get('basis')})")
    # 5. buyer proof
    if rating is not None and n_reviews >= 10 and float(rating) < 4.0: hard.append(f'rating {rating} < 4.0 on {n_reviews} reviews'); to = to or 'Watch'
    elif n_reviews >= 20 and low_reviews / max(1, n_reviews) >= 0.10: soft.append(f'{low_reviews}/{n_reviews} reviews are 1-2 stars')
    if confidence == 'Unproven': soft.append('unproven vendor/review record')
    elif confidence == 'Thin': soft.append('thin review record (<10)')
    # 6. credits are recurring or not needed
    cm = (credit_model or '').replace('+delayed_unlock', '')
    if cm in ('one_time_pool', 'expiring_pool'): hard.append(f'credits are {cm} (not a true lifetime deal)'); to = to or 'Watch'
    elif cm in ('unclear_capacity', 'byok') or 'one_time' in cm: soft.append(f'credit model {credit_model}: capacity/usage cost needs a real-use test')
    else: ok.append(f'credits {credit_model}')
    # 7. owned stack
    if gap is not None and gap <= 2.0: hard.append('owned tools already cover it: ' + ', '.join(owned_cov[:3])); to = to or 'Watch'
    # 8. runtime is a label (never a Skip) but a desktop/extension tool cannot be an unattended Buy
    if runtime in ('local_only', 'browser_extension'): soft.append(f'runtime {runtime}: needs James\'s computer')
    # 9. Dec 4 2026 cost/lock gates (cost_lock_gates.apply_gates result): BYOK / pay-per-use AI cost, core feature locked to another plan, heavy overlap, or an unverified gate.
    #    Hard by design: Structura (Test 75.3) was bought although its LTD is BYOK-only and its Assistant access is Cloud-only.
    if gates is not None:
        if gates.get('cap'):
            for why in gates.get('reasons') or ['gate cap']: hard.append('gate: ' + why)
            if to is None or order_idx(gates['cap']) < order_idx(to): to = gates['cap']
        else: ok.append('gates passed (AI key cost, plan lock, overlap)' + (': ' + '; '.join(gates['flags'][:2]) if gates.get('flags') else ''))
    order = ['Skip', 'Watch', 'Test', 'Buy']
    v = verdict
    if to: v = to if order.index(to) < order.index(v) else v
    elif soft and v == 'Buy': v = 'Test'
    tag = 'auto_verified' if fc else 'regex'
    return dict(verdict=v, tag_src=tag, passed=not hard and not soft, checks=ok, hard=hard, soft=soft)

def summary(r):
    s = 'AUTO-VERIFY ' + ('pass' if r['passed'] else 'hard-fail' if r['hard'] else 'soft-fail') + f" -> {r['verdict']}"
    if r['hard']: s += ': ' + '; '.join(r['hard'][:3])
    elif r['soft']: s += ': ' + '; '.join(r['soft'][:3])
    return s
