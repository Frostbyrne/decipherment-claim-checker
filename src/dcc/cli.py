"""Command line: dcc check --corpus linear_a --map claim.json --lang Akkadian [--mode lexical|lm]"""
import argparse, json, sys
from .check import check_lexical, check_lm, load_corpus, corpora, lexicons


def load_map(path):
    d = json.load(open(path, encoding='utf-8'))
    sv = d.get('sign_values', d)
    return {k: (v if isinstance(v, str) else (v.get('value') or v.get('primary'))) for k, v in sv.items() if v}


def main(argv=None):
    ap = argparse.ArgumentParser(prog='dcc', description='Decipherment Claim Checker')
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check'); c.add_argument('--corpus', required=True, choices=corpora())
    c.add_argument('--map', required=True, help='JSON {sign_id: value} or claim file with "sign_values"')
    c.add_argument('--lang', required=True, choices=lexicons()); c.add_argument('--mode', default='lexical', choices=['lexical', 'lm'])
    c.add_argument('--nperm', type=int, default=200); c.add_argument('--json', action='store_true')
    sub.add_parser('list')
    a = ap.parse_args(argv)
    if a.cmd == 'list':
        print('corpora:', ', '.join(corpora())); print('lexicons:', ', '.join(lexicons())); return
    corpus = load_corpus(a.corpus); vmap = load_map(a.map)
    rep = (check_lexical if a.mode == 'lexical' else check_lm)(corpus, vmap, a.lang, nperm=a.nperm)
    rep.pop('pmf', None)
    if a.json: print(json.dumps(rep, indent=1, default=str)); return
    print(f"verdict: {rep['verdict']}")
    for k in ['n_readable_types', 'n_runs', 'K', 'null_mean', 'z', 'p', 'max_control_z', 'controls_significant', 'p_perm', 'power']:
        if k in rep: print(f'  {k}: {rep[k]}')


if __name__ == '__main__':
    main()
