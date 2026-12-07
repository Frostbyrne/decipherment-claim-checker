"""Write data/claims/INDEX.md from the claim JSONs."""
import json, glob, os
D = '/home/frost/dcc/data/claims/'
Q = {'indus_yajnadevam2024': 'self-published paper + repo', 'indus_raj2026': 'preprint (Zenodo)', 'indus_fairservis1992': 'book (3rd-party transcription)',
     'indus_parpola1994': 'book, peer-reviewed press (3rd-party transcription)', 'indus_kak1988': 'peer-reviewed (Cryptologia; 3rd-party transcription)',
     'indus_mahadevan2014': 'journal/web essay (3rd-party transcription)', 'indus_rao1982': 'book (3rd-party transcription)',
     'rr_alba_sivan2026': 'preprint + repo', 'rr_lackadaisical2025': 'repo (LLM-generated)', 'rr_lxgf_meanings2026': 'repo (secondary aggregation, semantic)',
     'la_lackadaisical2025': 'repo (LLM-generated)', 'cm_valerio2016': 'PhD thesis', 'cm_consensus1956_2013': 'thesis compilation of peer-reviewed proposals',
     'cm_lackadaisical2025': 'repo (LLM-generated)', 'chic_lineara_transfer': 'peer-reviewed (CUP, OA)', 'ch_woudhuizen2016': 'book (fringe)',
     'ch_lackadaisical2025': 'repo (LLM-generated)', 'pd_owens_coleman2017': 'author website / blog', 'pd_rasmussen2010': 'blog / amateur PDF',
     'pd_woudhuizen2016': 'book (fringe)', 'pd_achterberg2004': 'book via secondary (Wikipedia + repo); partly aligned', 'pd_revesz2016': 'journal (low-tier)',
     'pd_faucounau': 'book via secondary; mostly aligned by transcriber', 'pd_colless': 'blog', 'pd_fischer1988': 'book via blog (2 values)',
     'pd_shandrokha2026': 'preprint/repo', 'pd_12aiko55_gluwian2026': 'repo', 'pd_lackadaisical2025': 'repo (LLM-generated)'}
def lab(d):
    import re
    ks = list(d['sign_values']); pre = {re.match(r'[A-Za-z]*', k).group(0) for k in ks}
    m = {'ICIT': 'ICIT/Wells', 'CM': 'Olivier CM', 'CH': 'CHIC', 'PD': 'Evans PD', '': 'Barthel', 'LA': 'own LA### (ambiguous)'}
    out = '+'.join(sorted(m.get(x, x) for x in pre))
    if d['id'] in ('ch_woudhuizen2016', 'ch_lackadaisical2025', 'pd_12aiko55_gluwian2026'): out += ' (partly non-standard; see notes)'
    return out
lines = ['# Decipherment claims index', '', 'One line per claim: id | script | claimed language | #values | source quality. Files: `<id>.json`. `_concordance_icit_m77.json` maps ICIT (Wells) Indus ids to Mahadevan 1977 numbers (empirical alignment, many-to-one); all Indus claims here are keyed ICIT###.', '',
         '| id | script | language | #values | numbering | source quality |', '|---|---|---|---|---|---|']
for f in sorted(glob.glob(D + '*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if d['id'].startswith('_'): continue
    lines.append(f"| {d['id']} | {d['script']} | {d['language'][:60]} | {len(d['sign_values'])} | {lab(d)} | {Q.get(d['id'], '?')} |")
lines += ['', 'Pre-existing claims held elsewhere (not duplicated here): Linear A Di Mino 2026 (kaphtor), Revesz 2017; Proto-Elamite Desset 2022, Dahl 2019.', '']
open(D + 'INDEX.md', 'w').write('\n'.join(lines)); print('\n'.join(lines))
