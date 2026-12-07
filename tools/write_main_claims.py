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
# ---- Indus third-party keys (ICIT ids) ----
def tsv(path):
    head, sv, extra = [], {}, {}
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#'): head.append(ln[1:].strip()); continue
        if not ln.strip(): continue
        p = ln.split('\t')
        k = 'ICIT%03d' % int(p[0])
        if k in sv: continue
        sv[k] = p[1]; extra[k] = p[2:] 
    return head, sv, extra
B = RAW + 'bourdeau/targets_indus_keys_'
NUMB = 'ICIT / Wells sign ids (keyed ICIT###), assigned by the transcriber by matching the author\'s drawings to ICIT glyphs; original author numbering differs (see notes). ICIT->Mahadevan 1977 concordance: _concordance_icit_m77.json.'
def bour(id_, f, cit, lang, extra_note, url='https://github.com/dbourdeau/cyphersolver/tree/HEAD/targets/indus/keys'):
    head, sv, ex = tsv(B + f)
    w({'id': id_, 'script': 'Indus', 'citation': cit, 'url': url, 'language': lang,
       'licence': 'transcription: MIT (dbourdeau/cyphersolver); underlying publication copyright of author/publisher',
       'numbering': NUMB, 'sign_values': sv, 'gloss': {k: ' '.join(v) for k, v in ex.items()},
       'notes': 'Third-party transcription (dbourdeau/cyphersolver). Header: ' + ' | '.join(head[:-1]) + ' ' + extra_note})
bour('indus_fairservis1992', 'fairservis1992.tsv', 'Fairservis, W. A. (1992) The Harappan Civilization and its Writing: A Model for the Decipherment of the Indus Script. Leiden: Brill / New Delhi: Oxford & IBH. Appendix A',
     'Dravidian (Proto-Dravidian / Old Tamil equivalents)', 'Main key = sure/likely sign matches only; a wider version including unsure matches (fairservis1992_wide.tsv, ~170 signs) is in raw/claims/bourdeau. Values are Dravidian words/morphemes (logographic), first alternative only; Fairservis\'s own sign codes (P-1, O-11 ...) are in gloss.')
bour('indus_parpola1994', 'parpola1994.tsv', 'Parpola, A. (1994) Deciphering the Indus Script. Cambridge University Press. Fig. 15.2 and pp. 94-96, 179-280',
     'Proto-Dravidian', 'Rebus/logographic morpheme values for single signs; ligatured fish carry the whole compound. Small key (~30 signs): low power.')
bour('indus_kak1988', 'kak1988.tsv', 'Kak, S. (1988) A frequency analysis of the Indus script. Cryptologia 12(3):129-143, Table 4',
     'Sanskrit / Indo-Aryan via Brahmi values', 'Only 7 of Kak\'s ~17 tentative identifications matched unambiguously to ICIT glyphs; too few for testing.')
bour('indus_mahadevan2014', 'mahadevan2014.tsv', 'Mahadevan, I. (1998) The Arrow Sign in the Indus Script (harappa.com); Mahadevan, I. (2014) Dravidian Proof of the Indus Script via the Rig Veda, Bulletin of the Indus Research Centre 4',
     'Proto-Dravidian', '5 signs only; not testable statistically.')
head, sv, ex = tsv(RAW + 'savirinc/indus-lab_round49_keys_rao1982.tsv')
w({'id': 'indus_rao1982', 'script': 'Indus',
   'citation': 'Rao, S. R. (1982) The Decipherment of the Indus Script. Bombay: Asia Publishing House. Figs 4/4A, 8, 9, 10, 11-13C (transcribed by Savirinc/indus-script round49, 2026-10-18)',
   'url': 'https://github.com/Savirinc/indus-script/blob/HEAD/indus-lab/round49/keys/rao1982.tsv', 'language': 'Old Indo-Aryan (Sanskrit-like)',
   'licence': 'transcription: MIT (Savirinc/indus-script code; data per THIRD_PARTY_NOTICES); book copyright of author/publisher',
   'numbering': NUMB, 'sign_values': sv, 'confidence': {k: v[0] for k, v in ex.items() if v}, 'gloss': {k: ' '.join(v[1:]) for k, v in ex.items()},
   'notes': 'Third-party transcription; confidence sure/likely refers to the ICIT shape match, not Rao\'s certainty. Rao\'s logosyllables and most compounds omitted by transcriber. Rao reads the script as an alphabetic/acrophonic derivative of Semitic-like signs.'})
# concordance
conc = {}
for i, ln in enumerate(open(RAW + 'savirinc/indus-lab_raw_icit_m77_map.tsv', encoding='utf-8')):
    if i == 0: continue
    p = ln.rstrip('\n').split('\t')
    conc['ICIT%03d' % int(p[0])] = {'m77': p[1].replace('MSg', ''), 'pairs': int(p[2]), 'share': float(p[3]), 'icit_count': int(p[4])}
json.dump({'id': '_concordance_icit_m77', 'what': 'ICIT (Wells) sign id -> Mahadevan 1977 sign number, empirically aligned from parallel transcriptions of the same inscriptions (pairs = aligned token count, share = fraction of that ICIT sign\'s aligned tokens mapping to this M77 sign). Many-to-one.',
           'source': 'dbourdeau/cyphersolver targets/indus/data/icit_m77_map.tsv via Savirinc/indus-script indus-lab/raw/icit_m77_map.tsv (GPL-3.0 lineage)',
           'map': conc}, open(OUT + '_concordance_icit_m77.json', 'w'), ensure_ascii=False, indent=1)
print('concordance', len(conc))
# ---- Rongorongo: Lackadaisical (LLM-generated lexicon) ----
import io, re
t = open(RAW + 'lackadaisical_rr/final_decrypted_lexicon_v2.csv', encoding='utf-8').read().lstrip()
rows = list(csv.DictReader(io.StringIO(t)))
w({'id': 'rr_lackadaisical2025', 'script': 'Rongorongo',
   'citation': 'Lackadaisical Security ("The Operator") & "Spectre (GPT)" (2025-2026) Rongorongo Research Archive, final_decrypted_lexicon_v2.csv. GitHub repository',
   'url': 'https://github.com/Lackadaisical-Security/rongorongo-deciphered-public', 'language': 'Rapa Nui (Old Rapanui); claimed mnemonic/logographic system',
   'licence': 'Data CC BY-NC 4.0 per README (plus custom "Ghost License" with banned-institution clause)',
   'numbering': 'Barthel codes, unpadded in source (zero-padded to 3 digits here)',
   'sign_values': {'%03d' % int(r['glyph']): r['translit'] for r in rows},
   'gloss': {'%03d' % int(r['glyph']): r['english'] for r in rows},
   'confidence': {'%03d' % int(r['glyph']): r['confidence'] for r in rows},
   'notes': 'LOGOGRAPHIC/semantic claim: each value is one or more Rapa Nui words separated by ";" (alternatives), not syllables. LLM-assisted (GPT) per README; "about 4-5 days" of work. The "source" column cites Barthel/Fischer/Pozdniakov/Guy but attributions are unverified. Lowest source quality.'})
# ---- Rongorongo: lxgf semantic glosses ----
src = open(RAW + 'lxgf/GlyphMeaningSeeder.php.txt', encoding='utf-8').read()
sv, st, so = {}, {}, {}
for m in re.finditer(r"\['code' => '(\d+)', 'meaning' => '((?:[^'\\]|\\.)*)'.*?'status' => '(\w+)', 'source' => '((?:[^'\\]|\\.)*)'", src):
    k = m.group(1); sv[k] = m.group(2).replace("\\'", "'"); st[k] = m.group(3); so[k] = m.group(4).replace("\\'", "'")
w({'id': 'rr_lxgf_meanings2026', 'script': 'Rongorongo',
   'citation': 'lxgf (2026) rongorongo.top research platform, database/seeders/GlyphMeaningSeeder.php (glyph meanings with attributed sources)',
   'url': 'https://github.com/lxgf/rongorongo/blob/HEAD/database/seeders/GlyphMeaningSeeder.php', 'language': 'Rapa Nui (semantic glosses in English, some Rapa Nui words)',
   'licence': 'MIT', 'numbering': 'Barthel 3-digit codes', 'sign_values': sv, 'status': st, 'attributed_source': so,
   'notes': 'SEMANTIC (meaning) glosses, not sound values; usable only for semantic/collocation tests (e.g. lunar calendar). Secondary aggregation: "confirmed" = 040/041/050/060 (Mamari lunar calendar, Barthel/Guy) and 280; several Barthel-code/meaning pairings look doubtful (e.g. 004 "fish", 003 "bird") and attributions are unverified.'})
# ---- Linear A: Lackadaisical ----
import unicodedata
d = json.load(open(RAW + 'lackadaisical_la/FINAL_DECIPHERMENT_LINEAR_A.json', encoding='utf-8'))
sv, uni, gl, cf = {}, {}, {}, {}
for k, v in d['final_lexicon'].items():
    sv[k] = v['phonetic_value'].strip('/'); gl[k] = v.get('english_gloss'); cf[k] = v.get('confidence')
    cp = v.get('unicode_candidate', '')
    if cp.startswith('U+'): uni[k] = unicodedata.name(chr(int(cp[2:], 16)), '?').replace('LINEAR A SIGN ', '')
w({'id': 'la_lackadaisical2025', 'script': 'Linear A',
   'citation': 'Lackadaisical Security (2025) Linear A Decipherment Project: Universal Multi-Script Cross-Correlation Analysis. FINAL_DECIPHERMENT_LINEAR_A.json, GitHub repository',
   'url': 'https://github.com/Lackadaisical-Security/Linear-A-Decipherment', 'language': 'unspecified ("Minoan"; religious/administrative glosses)',
   'licence': 'CC-BY-NC-SA-4.0 (stated in file metadata)',
   'numbering': 'Source uses its own LA### labels plus a Unicode code point per sign; the two disagree from LA015 on (e.g. LA015 -> U+1060E = AB020). Keys kept as source labels; unicode_sign gives the Unicode-named AB sign. Neither has been reconciled.',
   'sign_values': sv, 'unicode_sign': uni, 'gloss': gl, 'confidence': cf,
   'notes': 'LLM-style generated claim (91% "publication standard" self-assessment). 9 signs only. Values contradict the standard Linear B transfer (e.g. AB001 = /a/ vs LB da). Very low quality; ambiguous keys.'})
