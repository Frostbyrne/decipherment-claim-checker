"""CI-only: fetch corpora that are not redistributed in the package (no open licence) and build them in the
standard format: Indus (toddcolsen/indus_script, after Mahadevan 1977) and Rongorongo (kohaumotu.org, after
Barthel/CEIPP), plus a Rapa Nui syllable lexicon from the chant texts bundled with jgregoriods/rongopy."""
import os, re, json, gzip, urllib.request, collections, sys
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from dcc.spell import spell
D = os.path.join(ROOT, 'src', 'dcc', 'data')
UA = {'User-Agent': 'decipherment-claim-checker-ci/0.1'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()


def dump(name, d):
    with gzip.open(os.path.join(D, 'corpora', name + '.json.gz'), 'wt', encoding='utf-8') as f: json.dump(d, f)


def indus():
    import csv, io
    rows = list(csv.DictReader(io.StringIO(get('https://raw.githubusercontent.com/toddcolsen/indus_script/HEAD/data/txt/indus_corpus_alt.csv').decode('utf-8', 'replace'))))
    by = collections.defaultdict(list)
    for r in rows:
        by[r['ID']] += ['M%03d' % int(s) for s in r['SIGNS'].split('-') if s.isdigit() and s != '000']
    ins = [{'id': k, 'words': [v]} for k, v in by.items() if v]
    dump('indus', {'script': 'Indus', 'source': 'toddcolsen/indus_script (after Mahadevan 1977); each inscription = one word', 'licence': 'fetched, not redistributed', 'inscriptions': ins})
    print('indus', len(ins))


def rongorongo():
    ins = []
    for t in 'ABCDEFGHIJKLMNOPQRSTUVWXY':
        try: root = ET.fromstring(get(f'http://kohaumotu.org/Rongorongo/xml/{t}.xml'))
        except Exception as e: print('skip', t, e); continue
        for line in root.iter('line'):
            words, cur = [], []
            for g in line.iter('glyph'):
                m = re.match(r'(\d{3})', (g.findtext('code/ceipp') or '').strip())
                if m: cur.append(m.group(1))
                else:
                    if cur: words.append(cur)
                    cur = []
            if cur: words.append(cur)
            if words: ins.append({'id': f'{t}:{line.findtext("line-code")}', 'words': words})
    dump('rongorongo', {'script': 'Rongorongo', 'source': 'kohaumotu.org (Barthel/CEIPP codes); lacuna-free runs per line', 'licence': 'fetched, not redistributed', 'inscriptions': ins})
    print('rongorongo', len(ins))
    words = set()
    for f in ['barthel.txt', 'blixen.txt', 'fischer.txt']:
        try: txt = get(f'https://raw.githubusercontent.com/jgregoriods/rongopy/HEAD/rapa_nui_texts/{f}').decode('utf-8', 'replace')
        except Exception: continue
        for w in re.findall(r"[a-zA-Zāēīōū'ʻ]+", txt):
            s = spell(w)
            if s: words.add(s)
    with gzip.open(os.path.join(D, 'lexicons', 'RapaNui.tsv.gz'), 'wt', encoding='utf-8') as o: o.write('\n'.join(sorted(words)) + '\n')
    print('RapaNui words', len(words))


if __name__ == '__main__':
    indus(); rongorongo()
