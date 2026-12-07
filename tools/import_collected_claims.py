"""Convert the collected claim files (data/claims/*.json) into package claims (src/dcc/data/claims/) with the
bundled corpus name, sign keys in the corpus's ID scheme, and the lexicons to test against.
'*' = test against every natural-language lexicon (claim names no language, or a language we do not bundle).
'kind: logographic' claims assign whole words to signs; the syllabic protocol cannot test them and they are listed
as NOT TESTABLE with the reason."""
import os, json, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'data', 'claims'); OUT = os.path.join(ROOT, 'src', 'dcc', 'data', 'claims')
conc = json.load(open(os.path.join(SRC, '_concordance_icit_m77.json')))['map']
QUAL = {}
for line in open(os.path.join(SRC, 'INDEX.md'), encoding='utf-8'):
    cells = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(cells) == 6 and cells[0] not in ('id', '---'): QUAL[cells[0]] = cells[5]

LANG = {
    'pd_owens_coleman2017': ['LinearA_readings', 'MycenaeanGreek_LinearB', '*'], 'pd_rasmussen2010': ['Hittite', 'Luwian'],
    'pd_woudhuizen2016': ['Luwian', 'Hittite'], 'pd_revesz2016': ['Hungarian'], 'pd_colless': ['LinearA_readings', 'MycenaeanGreek_LinearB'],
    'pd_shandrokha2026': ['LinearA_readings'], 'pd_12aiko55_gluwian2026': ['Luwian', 'Hittite'],
    'pd_lackadaisical2025': ['LinearA_readings', 'MycenaeanGreek_LinearB'], 'pd_achterberg2004': ['Luwian', 'Hittite'],
    'pd_faucounau': ['AncientGreek', 'MycenaeanGreek_LinearB'], 'pd_fischer1988': ['AncientGreek'],
    'cm_valerio2016': ['*'], 'cm_consensus1956_2013': ['*'], 'cm_lackadaisical2025': ['MycenaeanGreek_LinearB', '*'],
    'chic_lineara_transfer': ['LinearA_readings', 'MycenaeanGreek_LinearB', '*'], 'ch_woudhuizen2016': ['Luwian', 'Hittite'],
    'ch_lackadaisical2025': ['LinearA_readings', 'MycenaeanGreek_LinearB'], 'la_lackadaisical2025': ['*'],
    'indus_yajnadevam2024': ['Sanskrit'], 'indus_rao1982': ['Sanskrit'], 'indus_kak1988': ['Sanskrit'],
    'rr_alba_sivan2026': ['RapaNui'],
}
CORPUS = {'Phaistos Disc': 'phaistos_disc', 'Cypro-Minoan': 'cypro_minoan', 'Cretan Hieroglyphic': 'cretan_hieroglyphic',
          'Linear A': 'linear_a', 'Indus': 'indus', 'Rongorongo': 'rongorongo'}
LOGOGRAPHIC = {'indus_fairservis1992': 'assigns Dravidian words (logograms) to signs',
               'indus_parpola1994': 'assigns Dravidian words (logograms/rebus) to signs',
               'indus_mahadevan2014': 'assigns Dravidian words (logograms) to signs; 5 signs',
               'indus_raj2026': 'assigns whole Old Tamil words (logograms) to signs',
               'rr_lackadaisical2025': 'assigns whole Rapa Nui words to signs',
               'rr_lxgf_meanings2026': 'gives English meanings, not sound values'}
CI_FETCHED = {'indus', 'rongorongo'}


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(SRC, '*.json'))):
        cid = os.path.basename(f)[:-5]
        if cid.startswith('_'): continue
        c = json.load(open(f, encoding='utf-8'))
        sv = c['sign_values']
        corpus = CORPUS.get(c['script'])
        if c['script'] == 'Indus':          # ICIT (Wells) -> Mahadevan 1977, keep the value of the most frequent ICIT sign
            best = {}
            for k, v in sv.items():
                e = conc.get(k)
                if not e: continue
                m = 'M%03d' % int(e['m77'])
                if m not in best or e['icit_count'] > best[m][1]: best[m] = (v, e['icit_count'])
            sv = {m: v for m, (v, _) in best.items()}
        if c['script'] == 'Rongorongo':
            sv = {k.zfill(3): v for k, v in sv.items()}
        out = {'id': cid, 'script': c['script'], 'corpus': corpus, 'kind': 'claim',
               'quality': QUAL.get(cid, ''), 'citation': c.get('citation', ''), 'url': c.get('url', ''),
               'claimed_language': c.get('language', ''), 'licence': c.get('licence', ''), 'notes': c.get('notes', ''),
               'sign_values': sv, 'languages': LANG.get(cid, ['*'])}
        if cid in LOGOGRAPHIC:
            out['not_testable'] = LOGOGRAPHIC[cid]
        if corpus in CI_FETCHED:
            out['corpus_fetched_in_ci'] = True
        if c['script'] == 'Rongorongo':
            out['modes'] = ['lm']
        elif c['script'] in ('Indus', 'Phaistos Disc', 'Cypro-Minoan', 'Cretan Hieroglyphic'):
            out['modes'] = ['lexical', 'lm'] if any(l != '*' for l in out['languages']) else ['lexical']
        json.dump(out, open(os.path.join(OUT, cid + '.json'), 'w'), indent=1, ensure_ascii=False)
        n += 1
    print('imported', n)


if __name__ == '__main__':
    main()
