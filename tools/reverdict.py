"""Recompute LM powers/verdicts in docs/leaderboard.json from the calibration table (no rerun needed)."""
import sys, os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'src')); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dcc.check import lm_power
from build_leaderboard import claim_verdict
d = json.load(open(os.path.join(ROOT, 'docs', 'leaderboard.json')))
for c in d['claims']:
    for r in c.get('results', []):
        if r.get('mode') != 'lm' or r.get('verdict') == 'UNREADABLE': continue
        r['power_planted_ideal'] = r.get('power_planted_ideal', r.get('power'))
        r['power'] = lm_power(r['n_runs'], r['lm_words']); r['power_basis'] = 'language-likeness power on real Linear B text with 20% of values wrong'
        if r['p'] < 0.05: r['verdict'] = 'NONSPECIFIC'; r['reason'] = 'readings are more language-like than shuffled values, but this test cannot tell which language (calibration)'
        elif r['power'] >= 0.8: r['verdict'] = 'FAIL'; r['reason'] = 'readings are no more language-like than shuffled values, although real text of this size would show it'
        else: r['verdict'] = 'INCONCLUSIVE'; r.pop('reason', None)
    if c.get('results'): c['verdict'] = claim_verdict(c['results'])
json.dump(d, open(os.path.join(ROOT, 'docs', 'leaderboard.json'), 'w'), indent=1)
for c in d['claims']: print(c['id'], c['verdict'])
