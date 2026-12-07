"""Parse Table 7.2 (Meissner & Salgarella 2024, CUP 'Cretan Hieroglyphic' ch.7) from pdftotext -layout output.
Usage: nice -n 19 python3 -I parse_chic_table72.py cup_ch7.txt out.json
Emits {"CH001": {"comparanda": "...raw...", "values": ["ko", ...]}, ...}
"""
import json
import re
import sys

src, out = sys.argv[1], sys.argv[2]
lines = open(src, encoding="utf-8").read().splitlines()

start = next(i for i, l in enumerate(lines) if "Table 7.2 Cretan Hieroglyphic and Linear A signs" in l)
end = next(i for i, l in enumerate(lines) if "7.7 Towards Further Identifications" in l)

entries = {}
order = []
cur = None
# column boundaries are roughly fixed per page; use regex on content instead
ch_re = re.compile(r"^\s*(?:\(= *)?CH (\d{3})(?:[–-](\d{1,3}))?(?:/(\d{2}))?(bis)?")
val_re = re.compile(r"\b(AB|A|B) \*?(\d+[a-z]?)/([A-Za-z0-9]+)(\?)?")
skip_re = re.compile(r"Downloaded from|cambridge\.org/core/terms|Table 7\.2|CH Sign|clay variant|available\)|^\s*\d+\s*$|Torsten Meissner|Cretan Hieroglyphic and Other")


def la_column(line):
    # LA comparanda column: drop the leading CH-sign cell and trailing referent cells (separated by >=3 spaces)
    cells = [c for c in re.split(r"\s{3,}", line.strip()) if c]
    return cells


in_logograms = False
for i in range(start, end):
    l = lines[i]
    if "Logograms/ideograms" in l:
        in_logograms = True
        continue
    if skip_re.search(l) or not l.strip():
        continue
    if re.match(r"^\s*\d{2,3}\s*$", l):
        continue
    if re.match(r"^\s*(\d{2}\s+)?(Following CHIC|list signs|and|of revision|take into|For specific|Salgarella 2021|= AB|This is not|CH 013, as logogram|A signs|Linear A sign|The shape of|in the KN|\(cf\.)", l):
        continue
    m = ch_re.match(l)
    if m and not l.strip().startswith("(= CH"):
        num = m.group(1)
        key = "CH" + num
        if m.group(2):
            key = "CH%s-%s" % (num, m.group(2))
        if m.group(3):
            key = "CH%s/%s" % (num, m.group(3))
        if m.group(4):
            key += "bis"
        cur = key
        entries[cur] = {"raw": [l.strip()], "logogram_section": in_logograms}
        order.append(cur)
    elif cur is not None:
        entries[cur]["raw"].append(l.strip())

result = {}
for k in order:
    raw = " || ".join(entries[k]["raw"])
    vals = []
    for m in val_re.finditer(raw):
        v = m.group(3) + (m.group(4) or "")
        if v not in vals:
            vals.append(v)
    result[k] = {"raw": raw, "values": vals, "logogram_section": entries[k]["logogram_section"]}

json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in result.items():
    print(k, v["values"], "|", v["raw"][:110])
