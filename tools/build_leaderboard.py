"""Run every bundled claim through the checker and write docs/leaderboard.json (+ the site is static HTML that reads it)."""
import sys, os, json, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from dcc.check import check_lexical, check_lm, load_corpus, lexicons, CALIBRATION

NPERM = int(os.environ.get('NPERM', 200))
ORDER = ['PASS', 'NONSPECIFIC', 'FAIL', 'INCONCLUSIVE', 'UNREADABLE']


def claim_verdict(results):
    """PASS/NONSPECIFIC if any test is significant; else FAIL if any adequately powered test failed (an
    informative negative outweighs underpowered ones); else INCONCLUSIVE; UNREADABLE only if nothing was readable."""
    vs = [r['verdict'] for r in results]
    if 'PASS' in vs: return 'PASS'
    if 'NONSPECIFIC' in vs: return 'NONSPECIFIC'
    if 'FAIL' in vs: return 'FAIL'
    if 'INCONCLUSIVE' in vs: return 'INCONCLUSIVE'
    return 'UNREADABLE'


def main():
    only = set(sys.argv[1:])
    cdir = os.path.join(ROOT, 'src', 'dcc', 'data', 'claims')
    out = {'generated': time.strftime('%Y-%m-%d'), 'calibration': CALIBRATION, 'claims': []}
    lex = set(lexicons())
    for f in sorted(os.listdir(cdir)):
        c = json.load(open(os.path.join(cdir, f), encoding='utf-8'))
        if only and c['id'] not in only: continue
        corpus = load_corpus(c['corpus'])
        res = []
        for lang in c.get('languages', []):
            if lang not in lex:
                res.append({'mode': 'lexical', 'language': lang, 'verdict': 'UNREADABLE', 'reason': 'no bundled lexicon'}); continue
            for mode in c.get('modes', ['lexical']):
                t = time.time()
                r = (check_lexical if mode == 'lexical' else check_lm)(corpus, c['sign_values'], lang, nperm=NPERM)
                r.pop('pmf', None); r['seconds'] = round(time.time() - t, 1)
                res.append(r)
                print(c['id'], lang, mode, r['verdict'], {k: r.get(k) for k in ['K', 'null_mean', 'p', 'power', 'z']}, flush=True)
        out['claims'].append({k: c.get(k) for k in ['id', 'script', 'corpus', 'kind', 'quality', 'citation', 'url', 'languages']}
                             | {'n_values': len(c['sign_values']), 'results': res, 'verdict': claim_verdict(res)})
    os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
    path = os.path.join(ROOT, 'docs', 'leaderboard.json')
    if only and os.path.exists(path):
        old = json.load(open(path)); keep = [c for c in old['claims'] if c['id'] not in only]
        out['claims'] = keep + out['claims']
    json.dump(out, open(path, 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
