"""Empirical false-positive rate of the checker: run random 'decipherments' through the same verdict rules.

Each random claim mimics a real one for its script:
  * number of valued signs = drawn from the sizes of the real claims for that script (data/claims);
  * which signs = sampled from the script's 2k most frequent word-internal signs (claimants value frequent signs);
  * values = CV syllables drawn without replacement (with, if k exceeds the pool) from the Linear B value pool,
    weighted by how often each value occurs in Linear B words;
  * claimed language = one bundled lexicon chosen uniformly (excluding readings lists);
  * tests = lexical + language-model, as most real claims request.
A random claim is false by construction, so any PASS is a false positive, and the shares of NONSPECIFIC and
LANGUAGE-LIKE show how often noise looks interesting.
Usage: python -I tools/random_claims.py SCRIPT START COUNT OUT.jsonl   (claims START..START+COUNT-1; deterministic)"""
import sys, os, json, random, collections, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src')); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from dcc.check import check_lexical, check_lm, load_corpus, lexicons
from build_leaderboard import claim_verdict

NPERM = int(os.environ.get('NPERM', 200))
EXCLUDE_LEX = {'LinearA_readings'}


def real_sizes(script):
    out = []
    cdir = os.path.join(ROOT, 'src', 'dcc', 'data', 'claims')
    for f in os.listdir(cdir):
        c = json.load(open(os.path.join(cdir, f), encoding='utf-8'))
        if c.get('corpus') == script and c.get('kind') != 'reference' and not c.get('not_testable'):
            out.append(len(c['sign_values']))
    return out or [40, 60, 80]


def value_pool():
    c = json.load(open(os.path.join(ROOT, 'src', 'dcc', 'data', 'claims', 'reference_linear_b_true_decipherment.json'), encoding='utf-8'))
    vals = [v for v in c['sign_values'].values() if isinstance(v, str) and v.isalpha() and v.islower()]
    lb = load_corpus('linear_b'); vm = c['sign_values']
    freq = collections.Counter(vm[s] for ins in lb['inscriptions'] for w in ins['words'] for s in w if s in vm)
    return sorted(set(vals)), freq


def make_claim(script, i, corpus, sizes, pool, freq, langs):
    rng = random.Random(f'{script}:{i}')
    sf = collections.Counter(s for ins in corpus['inscriptions'] for w in ins['words'] for s in w)
    k = min(rng.choice(sizes), len(sf))
    top = [s for s, _ in sf.most_common(min(len(sf), 2 * k))]
    signs = rng.sample(top, k)
    weights = [freq.get(v, 1) for v in pool]
    vals = []
    avail = list(zip(pool, weights))
    for _ in signs:
        if not avail: avail = list(zip(pool, weights))
        tot = sum(w for _, w in avail); r = rng.random() * tot; acc = 0
        for j, (v, w) in enumerate(avail):
            acc += w
            if acc >= r: vals.append(v); avail.pop(j); break
    return {'id': f'random_{script}_{i:03d}', 'signs_valued': k, 'language': rng.choice(langs), 'sign_values': dict(zip(signs, vals))}


def main():
    script, start, count, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    corpus = load_corpus(script)
    sizes = real_sizes(script); pool, freq = value_pool()
    langs = sorted(l for l in lexicons() if l not in EXCLUDE_LEX)
    with open(out, 'a', buffering=1) as o:
        for i in range(start, start + count):
            c = make_claim(script, i, corpus, sizes, pool, freq, langs)
            t = time.time(); res = []
            for mode in ('lexical', 'lm'):
                r = (check_lexical if mode == 'lexical' else check_lm)(corpus, c['sign_values'], c['language'], nperm=NPERM)
                r.pop('pmf', None); r.pop('hits', None); r.pop('controls', None); res.append(r)
            v = claim_verdict(res)
            o.write(json.dumps({'id': c['id'], 'script': script, 'language': c['language'], 'signs_valued': c['signs_valued'],
                                'verdict': v, 'tests': [{k: x.get(k) for k in ('mode', 'verdict', 'K', 'p', 'z', 'power', 'n_readable_types', 'n_runs')} for x in res],
                                'seconds': round(time.time() - t, 1)}) + '\n')
            print(c['id'], c['language'], v, flush=True)


if __name__ == '__main__':
    main()
