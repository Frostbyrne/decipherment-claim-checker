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
        r['power'] = lm_power(r['n_runs'], r['lm_words']); r['power_basis'] = 'calibrated on real Linear B text (Greek), full decision rule, 20% of values wrong'
        sig = r['p'] < r['alpha_bonferroni']; zc = r.get('max_control_z')
        beats = r['z'] is not None and (zc is None or r['z'] > zc)
        r['verdict'] = 'PASS' if sig and beats else ('NONSPECIFIC' if sig else ('FAIL' if r['power'] >= 0.8 else 'INCONCLUSIVE'))
    if c.get('results'): c['verdict'] = claim_verdict(c['results'])
json.dump(d, open(os.path.join(ROOT, 'docs', 'leaderboard.json'), 'w'), indent=1)
for c in d['claims']: print(c['id'], c['verdict'])
