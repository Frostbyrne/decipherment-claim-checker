"""Write claim JSONs for Yajnadevam (Indus) and Alba (Rongorongo) from downloaded raw files (data only)."""
import csv, json, sys
RAW = '/home/frost/dcc/raw/claims/'; OUT = '/home/frost/dcc/data/claims/'
def w(c):
    json.dump(c, open(OUT + c['id'] + '.json', 'w'), ensure_ascii=False, indent=1); print(c['id'], len(c['sign_values']))
# Yajnadevam
rows = list(csv.DictReader(open(RAW + 'yajnadevam/src_assets_data_xlits.csv', encoding='utf-8')))
sv, canon, empty = {}, {}, []
for r in rows:
    s = r['sign']
    if s in ('000', '999'): continue
    if r['xlit'].strip() == '': empty.append(s); continue
    sv['ICIT' + s] = r['xlit']
    if r['canonical'] and r['canonical'] != s: canon['ICIT' + s] = 'ICIT' + r['canonical']
w({'id': 'indus_yajnadevam2024', 'script': 'Indus',
   'citation': 'Yajnadevam (Bharath Rao) (2024) A cryptanalytic decipherment of the Indus script. Self-published (Internet Archive, 2024-11-13); values from the author\'s corpus site source yajnadevam/lipi src/assets/data/xlits.csv',
   'url': 'https://github.com/yajnadevam/lipi/blob/HEAD/src/assets/data/xlits.csv',
   'language': 'Sanskrit (Paninian / Vedic)', 'licence': 'not stated (yajnadevam/lipi has no licence file; sister repo indus-website is GPL-3.0)',
   'numbering': 'ICIT (Wells & Fuls 2023) 3-digit sign numbers, keyed ICIT###; NOT Mahadevan 1977. No ICIT->Mahadevan concordance in the source. The author\'s Unicode PUA glyphs are U+E000+ICIT number (verified against decipher.csv).',
   'sign_values': sv, 'variant_canonical': canon,
   'notes': f'Values are Latin transliterations as used by the site (lowercase, A = long a, consonant values imply inherent schwa). Many signs are multi-phoneme (e.g. nama, nasan). {len(empty)} listed signs have an empty value (unread): {" ".join(empty)}. ICIT000 (separator) and ICIT999 (space) omitted. variant_canonical maps variant signs to the canonical sign the author treats them as. Paper: https://archive.org/details/a-cryptanalytic-decipherment-of-the-indus-script . Critiques: praveen686/yajnadevam (null-model readability test), Equationist/indusscript-decipherment-stats.'})
# Alba
sv, typ, conf = {}, {}, {}
for r in csv.DictReader(open(RAW + 'alba/results_grid_48_signs.csv', encoding='utf-8')):
    if r['phoneme']:
        sv[r['barthel_code']] = r['phoneme']; typ[r['barthel_code']] = r['type']
for r in csv.DictReader(open(RAW + 'alba/results_CONFIDENCE_MATRIX_v1.csv', encoding='utf-8')):
    if r['barthel_code'] in sv: conf[r['barthel_code']] = r['confidence']
w({'id': 'rr_alba_sivan2026', 'script': 'Rongorongo',
   'citation': 'Sivan, J. (2026) A Computational Approach to Rongorongo: A 48-Sign Phonetic Grid Validated by Leave-One-Family-Out Cross-Validation and External Concordance with Pozdniakov (2007). ALBA Research, preprint; results/grid_48_signs.csv',
   'url': 'https://github.com/Alba-Research/rongorongo-decipherment', 'language': 'Rapa Nui (Old Rapanui)',
   'licence': 'data CC-BY-4.0; code GPL-3.0', 'numbering': 'Barthel 3-digit codes (as given in the repo; corpus via rongopy)',
   'sign_values': sv, 'sign_type': typ, 'confidence': conf,
   'notes': 'Grid lists 54 rows; 7 have no phonetic value (280 glottal/pause; 200, 400 word separators; 000, 660, 700, 901 structural markers) and are omitted from sign_values. Bare consonant values (t,k,h,m,n,r,p,ng,v) are as stated. Confidence A/B/C from CONFIDENCE_MATRIX_v1.csv (A = kill-shot + Pozdniakov-52 + cross-tablet). Author says not peer-reviewed (Sproat class D).'})
# Raj 2026 (Indus, Dravidian, logographic)
rows = list(csv.DictReader(open(RAW + 'raj2026/Indus_Sign_Readings_v0.7.csv', encoding='utf-8-sig')))
sv = {'ICIT' + r['sign']: r['reading'] for r in rows if r['reading']}
w({'id': 'indus_raj2026', 'script': 'Indus',
   'citation': 'Raj, Siva (2026) Indus Script Read as Early Dravidian, with AI Assistance, v0.7. Zenodo preprint, doi:10.5281/zenodo.24383779 (Indus_Sign_Readings_v0.7.csv)',
   'url': 'https://doi.org/10.5281/zenodo.24383779', 'language': 'Early Dravidian (read via Old Tamil)', 'licence': 'CC-BY-4.0',
   'numbering': 'ICIT / Wells codes (3-digit, keyed ICIT###; "W705" in some register entries). Same corpus copy as Yajnadevam (lipi inscriptions.csv). No Mahadevan concordance given.',
   'sign_values': sv,
   'tamil_script': {'ICIT' + r['sign']: r['tamil'] for r in rows},
   'gloss': {'ICIT' + r['sign']: r['gloss'] for r in rows},
   'confidence': {'ICIT' + r['sign']: r['group_v07'] for r in rows},
   'variant_canonical': {'ICIT' + r['sign']: 'ICIT' + r['variant_of'] for r in rows if r['variant_of']},
   'notes': 'LOGOGRAPHIC claim: values are whole Tamil words (romanised), not syllables; a phonetic-substitution test must treat each value as a word. 150 signs: V. High 36, High 83, Moderate 9, Open 5, Number sign 17. Independent negative-control audit: https://github.com/tdimino/raj-2026-indus-audit (REP-1).'})
