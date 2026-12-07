"""Calibrate the LM test's power on REAL text with known values (Linear B, Greek), under the FULL decision rule
(Bonferroni over 22 languages AND beat every control language's model), with 20% of sign values scrambled, as a
function of number of runs and of the claimed language's lexicon size (Greek lexicon subsampled).
Writes src/dcc/data/lm_power.json used by check_lm."""
import sys, os, json, gzip, random, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'src'))
from dcc.check import _lm, _lm_z, load_lexicon, lexicons
REPS = int(os.environ.get('REPS', 10)); SCR = 0.2
rng = random.Random(11)
rows = [l.rstrip('\n').split('\t') for l in gzip.open(os.path.join(ROOT, 'src/dcc/data/corpora/linear_b_words.tsv.gz'), 'rt')]
pool = [f.split('-') for f, c in rows for _ in range(int(c)) if f.count('-') >= 1]
greek = [w.split('-') for w in load_lexicon('AncientGreek')]
ctl = {c: _lm([w.split('-') for w in load_lexicon(c)]) for c in lexicons() if '_' not in c and c != 'AncientGreek' and len(load_lexicon(c)) >= 100}
alpha = 0.05 / (len(ctl) + 1)
grid = {}
for lexsize in [50, 200, 1000, 5000, 32000]:
    for n in [30, 60, 120, 250, 500]:
        det = 0
        for _ in range(REPS):
            lm = _lm(rng.sample(greek, min(lexsize, len(greek))))
            samp = rng.sample(pool, n); signs = sorted({s for w in samp for s in w})
            vm = {s: s for s in signs}; k = int(round(SCR * len(signs))); pick = rng.sample(signs, k); perm = pick[:]; rng.shuffle(perm)
            vm.update(zip(pick, perm))
            o, mu, z, p = _lm_z(samp, vm, lm, 200, rng)
            zc = [_lm_z(samp, vm, m, 40, rng)[2] for m in ctl.values()]
            det += (p < alpha) and (z is not None) and all(z > (x if x is not None else -9) for x in zc)
        grid[f'{lexsize}|{n}'] = det / REPS
        print(lexsize, n, det / REPS, flush=True)
json.dump({'scrambled_fraction': SCR, 'reps': REPS, 'alpha': alpha, 'grid': grid}, open(os.path.join(ROOT, 'src/dcc/data/lm_power.json'), 'w'), indent=1)
