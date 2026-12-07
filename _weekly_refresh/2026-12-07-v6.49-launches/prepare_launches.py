"""Launch-only gap fix (v6.49, 2026-12-07): add India launches missed by earlier launch checks, change nothing else.

Derived from the stage-2 prepare_resale.py, with no resale step. The same-day v6.48 run's observation rows (run.json
new_price_run) are carried VERBATIM for every existing model: no new price or resale is re-researched. Each carried
row's current_new_price and current_resale_price must equal the live release, so no quote input moves. The only
additions come from launch-proposals.json (probe_launches.py: exact in-stock new Flipkart/Reliance listing fetched today).
The gate is the unchanged resale/release_check.py (catalogue keys = previous + verified launches, no competitor quote
change, quote-change limits, suites).
"""
import sys, json, re
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path('/Users/shane/Documents/Claude/Projects/rt buyback tool'); W = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(W))
import _market_refresh_runner as m
from _apply_market_observations import build
m.WORK = W
read = lambda f: json.loads((W / f).read_text())
RUN = read('run.json'); VERSION = RUN['version']
db = read('baseline/phone_db.json')
assert db == json.loads((ROOT / 'phone_db.json').read_text()), 'production DB moved since baseline: reconcile first'
assert (W / 'baseline/index.html').read_bytes() == (ROOT / 'index.html').read_bytes(), 'production HTML moved since baseline'
assert db['_meta']['version'] == RUN['previous_version'], 'baseline is not the release this run was made from'
prev_payload = json.loads((ROOT / RUN['new_price_run'] / 'observations.json').read_text())
assert prev_payload['release_version'] == RUN['previous_version'], 'carried observations are not from the live release'
prev = prev_payload['models']
scope = read('base-scope.json') if (W / 'base-scope.json').exists() else read('scope.json')
assert sorted(r['key'] for r in scope['models']) == sorted(r['key'] for r in prev), 'carried rows do not match the live scope manifest'
assert set(r['key'] for r in prev) <= set(db), 'carried row for a model not in the live catalogue'
rows = []
for r in prev:
    e = db[r['key']]
    assert (r.get('current_new_price') or None) == (e.get('current_new_price') or None), 'carried new price differs from live: ' + r['key']
    if r.get('current_resale_price') is not None:
        assert r['current_resale_price'] == e.get('current_resale_price'), 'carried resale differs from live: ' + r['key']
    if r.get('invalidate_resale_reference'):
        assert not e.get('current_resale_price'), 'withdrawal not yet applied in live: ' + r['key']
    rows.append(r)
launches = read('launch-proposals.json')
catalogue = json.loads(json.dumps(db))
for r in launches:
    assert r['key'] not in catalogue and r['observation']['new_price_status'] == 'verified', r['key']
    catalogue[r['key']] = r['entry']; rows.append(r['observation'])
full_scope = m.catalogue_scope(catalogue)
m.write(W / 'base-scope.json', scope); m.write(W / 'scope.json', dict(created_at=m.stamp(), **full_scope)); m.write(W / 'catalogue-input.json', catalogue)
changelog = (RUN['date_label'] + ' launch gap fix: ' + f'{len(launches)} India phones that earlier launch checks missed (first sale before 31 Oct) added from exact in-stock new listings fetched today: '
             + ', '.join(f"{r['entry']['display_name']} (first sale {r['entry']['launch_date']})" for r in launches) + '. '
             'Series tier, official launch list price kept as history only, no resale reference. Every other model carried unchanged from ' + RUN['previous_version'] + ' (no new-price or resale re-check). Margins, age, warranty and quote-safety rules unchanged.')
payload = dict(checked_at=m.stamp(), release_version=VERSION, scope_policy='all-catalogue-v1', scope_definition=full_scope['definition'], research_manifest=str(W / 'scope.json'), models=rows, changelog=changelog)
m.write(W / 'observations.json', payload); m.write(W / 'coverage-validation.json', m.validate_scope_coverage(payload, catalogue))
m.write(W / 'new-price-moves.json', [dict(key=r['key'], model=r['entry']['display_name'], before=None, after=r['observation']['current_new_price']['amount_inr']) for r in launches])
candidate = build(payload, catalogue, datetime.now(timezone.utc)); (W / 'candidate').mkdir(exist_ok=True)
# Old models: only the market_refresh.checked_at stamp may differ from live.
for k, e in db.items():
    if k == '_meta': continue
    a = json.loads(json.dumps(e)); b = json.loads(json.dumps(candidate[k]))
    a.get('market_refresh', {}).pop('checked_at', None); b.get('market_refresh', {}).pop('checked_at', None)
    assert a == b, 'existing model changed: ' + k
compact = json.dumps(candidate, ensure_ascii=False, separators=(',', ':'))
(W / 'candidate/phone_db.json').write_text(compact)
html = (W / 'baseline/index.html').read_text()
html, n = re.subn(r'^const DB = (\{[^\r\n]*\});[ \t]*$', lambda _: 'const DB = ' + compact + ';', html, flags=re.M); assert n == 1
(W / 'candidate/index.html').write_text(html)
s = candidate['_meta']['last_scoped_market_refresh']
print(json.dumps(dict(scope=s['scope_count'], new_verified=s['new_prices_verified'], resale_estimated=s['resale_estimated'], launches=[r['key'] for r in launches]), indent=1))
