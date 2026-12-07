"""Run every bundled claim through the checker and write docs/leaderboard.json (+ the site is static HTML that reads it)."""
import sys, os, json, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from dcc.check import check_lexical, check_lm, check_panel, load_corpus, lexicons, CALIBRATION

NPERM = int(os.environ.get('NPERM', 200))
ORDER = ['PASS', 'NONSPECIFIC', 'FAIL', 'INCONCLUSIVE', 'UNREADABLE']


def claim_verdict(results):
    """PASS if any test passes; NONSPECIFIC if a lexical/panel test is significant but not specific; FAIL if any
    adequately powered test failed; 'LANGUAGE-LIKE' if only the (non-specific) LM test is significant;
    INCONCLUSIVE otherwise; UNREADABLE only if nothing was readable."""
    vs = [(r.get('mode'), r['verdict']) for r in results]
    if any(v == 'PASS' for _, v in vs): return 'PASS'
    if any(v == 'NONSPECIFIC' and m != 'lm' for m, v in vs): return 'NONSPECIFIC'
    if any(v == 'FAIL' for _, v in vs): return 'FAIL'
    if any(v == 'NONSPECIFIC' for _, v in vs): return 'LANGUAGE-LIKE'
    if any(v == 'INCONCLUSIVE' for _, v in vs): return 'INCONCLUSIVE'
    return 'UNREADABLE'


def main():
    only = set(sys.argv[1:])
    cdir = os.path.join(ROOT, 'src', 'dcc', 'data', 'claims')
    out = {'generated': time.strftime('%Y-%m-%d'), 'calibration': CALIBRATION, 'claims': []}
    lex = set(lexicons())
    for f in sorted(os.listdir(cdir)):
        c = json.load(open(os.path.join(cdir, f), encoding='utf-8'))
        if only and c['id'] not in only: continue
        base = {k: c.get(k) for k in ['id', 'script', 'corpus', 'kind', 'quality', 'citation', 'url', 'languages', 'claimed_language']}
        base['n_values'] = len(c['sign_values'])
        if c.get('not_testable'):
            out['claims'].append(base | {'results': [], 'verdict': 'NOT TESTABLE', 'reason': c['not_testable'] + '; the syllabic protocol tests sound values only'}); continue
        try:
            corpus = load_corpus(c['corpus'])
        except Exception:
            out['claims'].append(base | {'results': [], 'verdict': 'NOT RUN', 'reason': f"corpus '{c['corpus']}' not available in this environment (fetched in CI)"}); continue
        res = []
        if '*' in c.get('languages', []):
            t = time.time(); r = check_panel(corpus, c['sign_values'], nperm=NPERM); r['seconds'] = round(time.time() - t, 1)
            res.append(r); print(c['id'], 'panel', r['verdict'], {k: r.get(k) for k in ['best_language', 'K', 'p', 'power']}, flush=True)
        for lang in [l for l in c.get('languages', []) if l != '*']:
            if lang not in lex:
                res.append({'mode': 'lexical', 'language': lang, 'verdict': 'UNREADABLE', 'reason': 'no bundled lexicon'}); continue
            for mode in c.get('modes', ['lexical']):
                if mode == 'lm' and lang not in c.get('languages', []): continue   # LM only for explicitly claimed languages
                t = time.time()
                r = (check_lexical if mode == 'lexical' else check_lm)(corpus, c['sign_values'], lang, nperm=NPERM)
                r.pop('pmf', None); r['seconds'] = round(time.time() - t, 1)
                res.append(r)
                print(c['id'], lang, mode, r['verdict'], {k: r.get(k) for k in ['K', 'null_mean', 'p', 'power', 'z']}, flush=True)
        out['claims'].append(base | {'results': res, 'verdict': claim_verdict(res)})
    os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
    path = os.path.join(ROOT, 'docs', 'leaderboard.json')
    if only and os.path.exists(path):
        old = json.load(open(path)); keep = [c for c in old['claims'] if c['id'] not in only]
        out['claims'] = keep + out['claims']
    json.dump(out, open(path, 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
