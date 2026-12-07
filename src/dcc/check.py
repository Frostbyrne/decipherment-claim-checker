"""Decipherment Claim Checker - core tests.

A claim = (corpus, sign->value map, claimed language).  Every claim is read with ONE rule: the claimed
phonemic values of a word's signs are concatenated and spelled with fixed Aegean-type CV orthography
(dcc.spell), the same rule applied to every lexicon.  Tests:

LEXICAL  K = number of distinct corpus readings of >= MINSYL syllables found in the claimed language's lexicon.
  - phonotactic null: expected K if the lexicon were replaced by pseudo-words from its own syllable-trigram
    chain (same size, same length profile), computed exactly (Poisson-binomial)            -> p_lex
  - value-permutation null: the claimed values shuffled among the mapped signs (frequency strata) -> p_perm
    (a fitted claim is EXPECTED to beat this even if false; reported, not decisive)
  - specificity: the same test for every other bundled lexicon; the claimed language must beat them all
  - power: probability the rule would detect a TRUE claim of this size, from a model calibrated on Linear B
    read with its known values against a Greek lexicon, scaled by lexicon size (see CALIBRATION)
LM       mean log-probability of the readings under a syllable-bigram model of the claimed language vs
         value permutations; power by planting held-out genuine words of the language at the same size.

Verdicts: PASS (significant, specific, decision rule met) | NONSPECIFIC (significant but control languages also
significant / not beaten) | FAIL (not significant although power >= 0.8: evidence against the claim) |
INCONCLUSIVE (not significant and power < 0.8: the corpus cannot test this claim) | UNREADABLE (too few words).
"""
import os, re, json, gzip, math, random, collections, bisect
from .spell import spell, normalize, respell_signs

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
MINSYL = 4
ORDER = 3

# Calibration (Linear B positive control; linear-a-tested results/exp3_LB_control_n3_m4.json and exp3_lexsize_*):
# a 32,294-entry Greek lexicon yields an EXCESS of matches over the null of 0.0187-0.0225 per readable type of
# >= 4 syllables (full corpus 2,293 types: 0.0188; Linear-A-sized samples of ~203 types: mean 0.022, range 0.0055-0.0456
# over 20 replicates, i.e. coefficient of variation ~0.5).  Excess shrinks with lexicon size: 10,000 entries -> 22%,
# 3,000 -> 5.6%, 1,000 -> 1% of the full-lexicon excess.  Power = P(null draw + GammaPoisson(excess) >= K_crit).
CALIBRATION = {'excess_rate_full': 0.020, 'excess_cv': 0.5,
               'lexsize_points': [(1000, 0.01), (3000, 0.056), (10000, 0.22), (32294, 1.0)],
               'protocol_false_positive_rate': 2 / 1820,
               'validation': 'Linear B samples of Linear A size, perfect values, Greek lexicon: simulated detection 7/20'}


def load_corpus(name):
    with gzip.open(os.path.join(DATA, 'corpora', name + '.json.gz'), 'rt', encoding='utf-8') as f:
        return json.load(f)


def corpora():
    return sorted(f[:-8] for f in os.listdir(os.path.join(DATA, 'corpora')) if f.endswith('.json.gz'))


def lexicons():
    return sorted(f[:-7] for f in os.listdir(os.path.join(DATA, 'lexicons')) if f.endswith('.tsv.gz'))


def load_lexicon(lang):
    with gzip.open(os.path.join(DATA, 'lexicons', lang + '.tsv.gz'), 'rt', encoding='utf-8') as f:
        return [l.strip() for l in f if l.strip()]


def clean_value(v):
    """Claimed value -> phonemic string. Uncertainty marks dropped; for mixed 'LOGOGRAM; syllable' entries the
    (last) lowercase syllabic reading is used; pure logogram names (all caps) are not phonetic -> None."""
    if not isinstance(v, str): return None
    v = v.replace('?', '').replace('(', '').replace(')', '').strip()
    parts = [x.strip() for x in re.split(r'[;,/]| or ', v) if x.strip()]
    low = [x for x in parts if not x.isupper()]
    if not low: return None
    return low[-1].lower()


def clean_map(vmap):
    out = {}
    for k, v in vmap.items():
        c = clean_value(v)
        if c and normalize(c): out[k] = c
    return out


def read(corpus, vmap, minsyl=MINSYL):
    """Counter of readings (spelled syllable strings) of words whose signs are all valued."""
    types = collections.Counter()
    for ins in corpus['inscriptions']:
        for w in ins['words']:
            if not all(s in vmap for s in w): continue
            r = respell_signs([vmap[s] for s in w])
            if r and r.count('-') + 1 >= minsyl: types[r] += 1
    return types


def analytic_null(keys, cset, order=ORDER):
    seqs = [k.split('-') for k in keys]
    gram = lambda us: [(tuple((['^'] * (order - 1) + us + ['$'])[i - order + 1:i]), (['^'] * (order - 1) + us + ['$'])[i])
                       for i in range(order - 1, len(us) + order)]
    counts = collections.defaultdict(collections.Counter)
    for q in seqs:
        for a, b in gram(q): counts[a][b] += 1
    P = {a: {b: n / sum(c.values()) for b, n in c.items()} for a, c in counts.items()}
    NL = collections.Counter(len(q) for q in seqs); maxL = max(NL) + 1
    plen = {}; alpha = {tuple(['^'] * (order - 1)): 1.0}
    for n in range(1, maxL + 1):
        nxt = collections.defaultdict(float)
        for a, pa in alpha.items():
            for b, pb in P.get(a, {}).items():
                if b != '$': nxt[(a + (b,))[1:]] += pa * pb
        alpha = nxt
        plen[n] = sum(pa * P.get(a, {}).get('$', 0.0) for a, pa in alpha.items())
    pk = []
    for k in cset:
        us = k.split('-'); L = len(us); pr = 1.0
        for a, b in gram(us):
            pr *= P.get(a, {}).get(b, 0.0)
            if pr == 0: break
        q = pr / plen[L] if plen.get(L) else 0.0
        pk.append(1 - (1 - q) ** NL.get(L, 0))
    mu = sum(pk); sd = sum(p * (1 - p) for p in pk) ** .5
    pmf = [1.0]
    for p in pk:
        new = [0.0] * (len(pmf) + 1)
        for i, v in enumerate(pmf): new[i] += v * (1 - p); new[i + 1] += v * p
        pmf = new
    return mu, sd, pmf


def lex_test(types, lex):
    lexset = set(lex); cset = sorted(types)
    K = sum(1 for k in cset if k in lexset)
    if not cset: return {'K': 0, 'null_mean': 0.0, 'z': None, 'p': 1.0, 'hits': []}
    mu, sd, pmf = analytic_null(lex, cset)
    p = sum(pmf[K:]) if K < len(pmf) else 0.0
    return {'K': K, 'null_mean': mu, 'null_sd': sd, 'z': (K - mu) / sd if sd > 0 else None, 'p': max(p, 1e-300),
            'hits': [k for k in cset if k in lexset][:50], 'pmf': pmf}


def kcrit(pmf, alpha):
    tail = 0.0
    for K in range(len(pmf) - 1, -1, -1):
        tail += pmf[K]
        if tail >= alpha: return K + 1
    return 0


def excess_rate(lexsize):
    pts = CALIBRATION['lexsize_points']
    if lexsize >= pts[-1][0]: f = 1.0
    elif lexsize <= pts[0][0]: f = pts[0][1] * lexsize / pts[0][0]
    else:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= lexsize <= x1:
                t = (math.log(lexsize) - math.log(x0)) / (math.log(x1) - math.log(x0)); f = y0 + t * (y1 - y0); break
    return CALIBRATION['excess_rate_full'] * f


def power(n_types, lexsize, pmf, alpha, rng, reps=4000):
    """P(detect) if the claim were true: K = null draw + Poisson(excess), excess calibrated on Linear B/Greek."""
    if not n_types: return 0.0
    lam = excess_rate(lexsize) * n_types; kc = kcrit(pmf, alpha)
    cum = list(_cum(pmf)); hits = 0
    for _ in range(reps):
        k0 = bisect.bisect_left(cum, rng.random() * cum[-1])
        shape = 1 / CALIBRATION['excess_cv'] ** 2
        k1 = _poisson(rng.gammavariate(shape, lam / shape), rng) if lam > 0 else 0
        hits += (k0 + k1) >= kc
    return hits / reps


def _cum(v):
    s = 0
    for x in v: s += x; yield s


def _poisson(lam, rng):
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= L: return k
        k += 1


def perm_null(corpus, vmap, lex, nperm, rng, minsyl=MINSYL):
    lexset = set(lex)
    freq = collections.Counter(s for ins in corpus['inscriptions'] for w in ins['words'] for s in w if s in vmap)
    signs = sorted(vmap, key=lambda s: -freq[s]); k = 5
    strata = [signs[i * len(signs) // k:(i + 1) * len(signs) // k] for i in range(k)]
    out = []
    for _ in range(nperm):
        vm = {}
        for st in strata:
            v = [vmap[s] for s in st]; rng.shuffle(v); vm.update(zip(st, v))
        out.append(sum(1 for t in read(corpus, vm, minsyl) if t in lexset))
    return out


def check_lexical(corpus, vmap, lang, controls=None, nperm=200, seed=20261207, minsyl=MINSYL):
    rng = random.Random(seed)
    vmap = clean_map(vmap)
    types = read(corpus, vmap, minsyl)
    controls = [l for l in (controls or [x for x in lexicons() if '_' not in x]) if l != lang]   # derived lexicons (with '_') are targets, never controls
    alpha = 0.05 / (len(controls) + 1)
    lex = load_lexicon(lang)
    main = lex_test(types, lex)
    rep = {'mode': 'lexical', 'language': lang, 'minsyl': minsyl, 'n_readable_types': len(types),
           'n_mapped_signs': len(vmap), 'lexicon_size': len(lex), 'alpha_bonferroni': alpha,
           'K': main['K'], 'null_mean': main['null_mean'], 'z': main['z'], 'p': main['p'], 'hits': main['hits']}
    if len(types) < 5:
        rep['verdict'] = 'UNREADABLE'; rep['reason'] = f'only {len(types)} words of >= {minsyl} syllables are readable under the claimed values'
        return rep
    ctl = {}
    for c in controls:
        r = lex_test(types, load_lexicon(c)); ctl[c] = {'K': r['K'], 'null_mean': r['null_mean'], 'z': r['z'], 'p': r['p']}
    rep['controls'] = ctl
    zc = [v['z'] for v in ctl.values() if v['z'] is not None]
    rep['max_control_z'] = max(zc) if zc else None
    rep['controls_significant'] = sorted(c for c, v in ctl.items() if v['p'] < alpha)
    pn = perm_null(corpus, vmap, lex, nperm, rng, minsyl)
    rep['perm_null_mean'] = sum(pn) / len(pn); rep['p_perm'] = (sum(1 for x in pn if x >= main['K']) + 1) / (len(pn) + 1)
    rep['power'] = power(len(types), len(lex), main['pmf'], alpha, rng)
    sig = main['p'] < alpha
    beats = main['z'] is not None and (not zc or main['z'] > max(zc))
    if sig and beats: v = 'PASS'
    elif sig: v = 'NONSPECIFIC'
    elif rep['power'] >= 0.8: v = 'FAIL'
    else: v = 'INCONCLUSIVE'
    rep['verdict'] = v
    return rep


# ---------------------------------------------------------------- language-model test
class _BigramLM:
    def __init__(self, seqs, k=0.5):
        self.b = collections.Counter(); self.u = collections.Counter(); self.k = k
        for w in seqs:
            q = ['#'] + w + ['#']
            for a, c in zip(q, q[1:]): self.b[(a, c)] += 1; self.u[a] += 1
        self.V = len({x for w in seqs for x in w}) + 2

    def __call__(self, seq):
        q = ['#'] + seq + ['#']
        return sum(math.log((self.b[(a, c)] + self.k) / (self.u[a] + self.k * self.V)) for a, c in zip(q, q[1:]))


def _lm(seqs):
    return _BigramLM(seqs)


def _runs(corpus, vmap):
    out = []
    for ins in corpus['inscriptions']:
        for w in ins['words']:
            cur = []
            for s in w + [None]:
                if s in vmap: cur.append(s)
                else:
                    if len(cur) >= 2: out.append(cur)
                    cur = []
    return out


def _score(runs, vmap, lm):
    tot = n = 0
    for r in runs:
        sy = (respell_signs([vmap[s] for s in r]) or '').split('-')
        tot += lm(sy); n += len(sy) + 1
    return tot / max(1, n)


def _lm_z(runs, vmap, lm, nperm, rng):
    obs = _score(runs, vmap, lm)
    signs = sorted(vmap); vals = [vmap[s] for s in signs]; null = []
    for _ in range(nperm):
        v = vals[:]; rng.shuffle(v); null.append(_score(runs, dict(zip(signs, v)), lm))
    mu = sum(null) / nperm; sd = (sum((x - mu) ** 2 for x in null) / nperm) ** .5
    return obs, mu, (obs - mu) / sd if sd else None, (sum(1 for x in null if x >= obs) + 1) / (nperm + 1)


def lm_power(n_runs, lexsize):
    """Bilinear interpolation (log scales) in the calibration grid data/lm_power.json; None if absent."""
    path = os.path.join(DATA, 'lm_power.json')
    if not os.path.exists(path): return None
    g = json.load(open(path))['grid']
    L = sorted({int(k.split('|')[0]) for k in g}); N = sorted({int(k.split('|')[1]) for k in g})
    def bracket(v, xs):
        v = min(max(v, xs[0]), xs[-1])
        for a, b in zip(xs, xs[1:]):
            if a <= v <= b: return a, b, (math.log(v) - math.log(a)) / (math.log(b) - math.log(a)) if b > a else 0.0
        return xs[-1], xs[-1], 0.0
    l0, l1, tl = bracket(lexsize, L); n0, n1, tn = bracket(n_runs, N)
    f = lambda l, n: g[f'{l}|{n}']
    return (1 - tl) * ((1 - tn) * f(l0, n0) + tn * f(l0, n1)) + tl * ((1 - tn) * f(l1, n0) + tn * f(l1, n1))


def check_lm(corpus, vmap, lang, nperm=1000, seed=20261207, controls=None, nperm_controls=None):
    rng = random.Random(seed)
    vmap = clean_map(vmap)
    words = [w.split('-') for w in load_lexicon(lang)]
    rng.shuffle(words); cut = int(len(words) * 0.8)
    lm = _lm(words)
    runs = _runs(corpus, vmap)
    rep = {'mode': 'lm', 'language': lang, 'n_runs': len(runs), 'n_mapped_signs': len(vmap), 'lm_words': len(words)}
    if len(runs) < 20:
        rep['verdict'] = 'UNREADABLE'; return rep
    obs, mu, z, p = _lm_z(runs, vmap, lm, nperm, rng)
    rep.update({'obs': obs, 'null_mean': mu, 'z': z, 'p': p})
    # specificity: the same test under every other natural-language lexicon's model (>= 100 entries)
    ctl = {}
    for c in (controls or [x for x in lexicons() if '_' not in x and x != lang]):
        cw = [w.split('-') for w in load_lexicon(c)]
        if len(cw) < 100: continue
        o2, m2, z2, p2 = _lm_z(runs, vmap, _lm(cw), nperm_controls or max(100, nperm // 5), rng)
        ctl[c] = {'z': z2, 'p': p2}
    rep['controls'] = ctl
    zc = [v['z'] for v in ctl.values() if v['z'] is not None]
    rep['max_control_z'] = max(zc) if zc else None
    rep['alpha_bonferroni'] = 0.05 / (len(ctl) + 1)
    rep['controls_significant'] = sorted(c for c, v in ctl.items() if v['p'] < rep['alpha_bonferroni'])
    # planted power: held-out genuine words of the language, encoded with pseudo-signs, same number of runs
    lm_tr = _lm(words[:cut]); test = words[cut:]; det = 0
    for _ in range(20):
        samp = [rng.choice(test) for _ in range(len(runs))]
        syl = sorted({x for w in samp for x in w}); enc = {s: f'S{i}' for i, s in enumerate(syl)}; vm = {v: k for k, v in enc.items()}
        rr = [[enc[x] for x in w] for w in samp]
        o = _score(rr, vm, lm_tr); ks = sorted(vm); vv = [vm[k] for k in ks]; nl = []
        for _ in range(100):
            p_ = vv[:]; rng.shuffle(p_); nl.append(_score(rr, dict(zip(ks, p_)), lm_tr))
        det += (sum(1 for x in nl if x >= o) + 1) / 101 < 0.05
    rep['power_planted_ideal'] = det / 20     # best case: clean dictionary words, perfectly correct values
    pw = lm_power(len(runs), len(words))
    rep['power'] = pw if pw is not None else rep['power_planted_ideal']
    rep['power_basis'] = ('language-likeness power on real Linear B text with 20% of values wrong' if pw is not None else 'planted (no calibration table)')
    # The LM test is NOT language-specific (calibration: on real Greek text, Hebrew and Hungarian models beat the Greek
    # model), so it can never confirm a language.  It is a language-likeness check: readings of real text under a
    # largely correct key should beat shuffled values.
    if rep['p'] < 0.05:
        rep['verdict'] = 'NONSPECIFIC'; rep['reason'] = 'readings are more language-like than shuffled values, but this test cannot tell which language (calibration)'
    elif rep['power'] >= 0.8:
        rep['verdict'] = 'FAIL'; rep['reason'] = 'readings are no more language-like than shuffled values, although real text of this size would show it'
    else:
        rep['verdict'] = 'INCONCLUSIVE'
    return rep


def check_panel(corpus, vmap, langs=None, nperm=200, seed=20261207, minsyl=MINSYL):
    """For claims that name no (bundled) language: every natural lexicon is a candidate; each is scored once and
    judged against all the others (decision rule: Bonferroni over all candidates AND beats every other candidate)."""
    rng = random.Random(seed)
    vmap = clean_map(vmap)
    langs = langs or [x for x in lexicons() if '_' not in x]
    types = read(corpus, vmap, minsyl)
    rep = {'mode': 'panel', 'language': 'any (panel)', 'minsyl': minsyl, 'n_readable_types': len(types), 'n_mapped_signs': len(vmap)}
    if len(types) < 5:
        rep['verdict'] = 'UNREADABLE'; rep['reason'] = f'only {len(types)} words of >= {minsyl} syllables are readable under the claimed values'
        return rep
    alpha = 0.05 / len(langs); res = {}
    for l in langs:
        lex = load_lexicon(l); r = lex_test(types, lex)
        res[l] = {'K': r['K'], 'null_mean': r['null_mean'], 'z': r['z'], 'p': r['p'], 'lexicon_size': len(lex), 'pmf': r['pmf']}
    best = max(res, key=lambda l: (res[l]['z'] if res[l]['z'] is not None else -9))
    b = res[best]; others = [v['z'] for l, v in res.items() if l != best and v['z'] is not None]
    rep.update({'best_language': best, 'K': b['K'], 'null_mean': b['null_mean'], 'z': b['z'], 'p': b['p'], 'alpha_bonferroni': alpha,
                'max_control_z': max(others) if others else None,
                'controls_significant': sorted(l for l, v in res.items() if l != best and v['p'] < alpha)})
    # power: chance that a TRUE language with a large lexicon would be detected at this size (median-size lexicon used)
    sizes = sorted(v['lexicon_size'] for v in res.values()); med = sizes[len(sizes) // 2]
    rep['power_median_lexicon'] = power(len(types), med, b['pmf'], alpha, rng)
    rep['power'] = rep['power_median_lexicon']
    rep['candidates'] = {l: {k: v[k] for k in ['K', 'null_mean', 'z', 'p']} for l, v in res.items()}
    sig = b['p'] < alpha; beats = b['z'] is not None and (not others or b['z'] > max(others))
    rep['verdict'] = 'PASS' if sig and beats else ('NONSPECIFIC' if sig else ('FAIL' if rep['power'] >= 0.8 else 'INCONCLUSIVE'))
    return rep
