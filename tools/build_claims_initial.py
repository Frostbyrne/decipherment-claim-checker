"""Assemble the initial claim set (keys normalised to bundled corpus sign IDs)."""
import json, os, sys
sys.path.insert(0, os.path.expanduser('~/undeciphered/src'))
from exp3_tribunal import claim_map
from corpus import LB
OUT = os.path.expanduser('~/dcc/src/dcc/data/claims')
os.makedirs(OUT, exist_ok=True)
def w(c): json.dump(c, open(os.path.join(OUT, c['id'] + '.json'), 'w'), indent=1, ensure_ascii=False)
U = os.path.expanduser('~/undeciphered/data/claims/')
w({'id': 'dimino2026_linear_a_semitic', 'script': 'Linear A', 'corpus': 'linear_a', 'kind': 'claim', 'quality': 'repository + press',
   'citation': 'Di Mino, T. (2026) kaphtor: a decipherment of Linear A as Central Semitic (github.com/plasma-ai/kaphtor, commit ced0671)',
   'url': 'https://github.com/plasma-ai/kaphtor', 'languages': ['Akkadian', 'Aramaic', 'Hebrew', 'Syriac', 'Ugaritic', 'ProtoSemitic'],
   'sign_values': claim_map(U + 'dimino_kaphtor_2026.json')})
w({'id': 'revesz2017_linear_a_ugric', 'script': 'Linear A', 'corpus': 'linear_a', 'kind': 'claim', 'quality': 'journal (WSEAS)',
   'citation': 'Revesz, P. Z. (2017) Establishing the West-Ugric language family with Minoan, Hattic and Hungarian by a decipherment of Linear A. WSEAS Trans. Inf. Sci. Appl. 14:306-335 (Table 12)',
   'url': 'https://www.wseas.org/multimedia/journals/information/2017/a705909-122.php', 'languages': ['Hungarian'],
   'sign_values': claim_map(U + 'revesz_2017_west_ugric.json')})
la_signs = {s for l in open(os.path.expanduser('~/undeciphered/data/corpus.jsonl')) for t in json.loads(l)['tokens'] if t['t'] == 'word' for s in t['s']}
w({'id': 'reference_linear_b_values_on_linear_a', 'script': 'Linear A', 'corpus': 'linear_a', 'kind': 'reference', 'quality': 'standard transfer',
   'citation': 'Standard Linear B values (Ventris & Chadwick) transferred to the shared AB signs', 'url': '',
   'languages': ['AncientGreek', 'Hittite', 'Luwian', 'Hurrian', 'Akkadian', 'Etruscan', 'MycenaeanGreek_LinearB'],
   'sign_values': {s: LB[int(s[2:])] for s in la_signs if s.startswith('AB') and LB.get(int(s[2:]))}})
pv = json.load(open(os.path.expanduser('~/protoelamite/data/proposed_values.json')))
for who, cit, url in [('desset', 'Desset, Tabibzadeh, Kervran, Basello & Marchesi (2022) The decipherment of Linear Elamite writing, ZA 112: values carried to Proto-Elamite (via sfu-natlang/pe-sign-value-data)', 'https://github.com/sfu-natlang/pe-sign-value-data'),
                      ('dahl', 'Dahl (2019) proposed Proto-Elamite syllabic values (via sfu-natlang/pe-sign-value-data)', 'https://github.com/sfu-natlang/pe-sign-value-data')]:
    sv = {k.upper(): v[0] for k, v in pv[who].items() if not v[0].upper().startswith('M')}
    w({'id': f'{who}_proto_elamite_values', 'script': 'Proto-Elamite', 'corpus': 'proto_elamite', 'kind': 'claim', 'quality': 'peer-reviewed' if who == 'desset' else 'monograph',
       'citation': cit, 'url': url, 'languages': ['Elamite'], 'modes': ['lexical', 'lm'], 'sign_values': sv})
cor = json.load(open(os.path.expanduser('~/cretanhiero/data/cretan_hieroglyphic_ch_la_correspondences.json')))
sv = {}
for r in cor['records']:
    if r['confidence'] in ('HIGH', 'MEDIUM') and not r['id'].endswith('_alt'):
        sv.setdefault('CH' + r['ch_number'], r['linear_b_value'])
w({'id': 'reference_linear_a_values_on_cretan_hieroglyphic', 'script': 'Cretan Hieroglyphic', 'corpus': 'cretan_hieroglyphic', 'kind': 'reference', 'quality': 'published correspondences',
   'citation': 'CH->Linear A correspondences (Ferrara, Montecchi & Valerio 2022 App. 1; Davis 2024 Table 8.2) with Linear B values', 'url': '',
   'languages': ['LinearA_readings', 'MycenaeanGreek_LinearB', 'Luwian', 'Hittite'], 'sign_values': sv})
print(os.listdir(OUT))
