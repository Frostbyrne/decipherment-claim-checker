"""Write Cypro-Minoan claim JSON files (values transcribed by hand from sources)."""
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/frost/dcc/data/claims"
os.makedirs(OUT, exist_ok=True)


def key(n):
    return "CM%03d" % int(n)


def dump(obj):
    with open(os.path.join(OUT, obj["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print(obj["id"], len(obj["sign_values"]))


# ---- Valerio 2016, section 5.8 (pp. ~430-442) / Table 5.27 ----
# (sign group as printed, value as printed with marks removed, marks)
V = [
    ("01", "we2", "??"), ("02", "ne", "??"), ("04", "ta", "?"), ("05", "lo", "?"),
    ("06", "pa", "?"), ("07", "te", "??"), ("08", "na", "?"), ("09", "li", ""),
    ("11", "pe", "??"), ("12", "po", "?"), ("13/78", "to", "?"), ("17", "no", "?"),
    ("19/79", "u", ""), ("21/15", "ko", "?"), ("23", "ti", ""), ("24", "le", "?"),
    ("25", "ka", "?"), ("27", "si", "?"), ("28", "lu", "?"), ("29", "wo2", "??"),
    ("33", "re", "?"), ("34/56", "ne", "??"), ("35", "wi2/we", "??"),
    ("37", "pu2/so", "??"), ("41", "zi", "?"), ("38", "e", "?"), ("39/49", "mu", "??"),
    ("40", "ji", "?"), ("44", "se", "??"), ("46/47", "su/tu", "?"), ("50/51", "pi", "?"),
    ("53/54/55", "ma", "?"), ("59", "zo", "??"), ("61", "tu/pu", "??"),
    ("62", "(C)o", "??"), ("64", "o", "?"), ("65/67/99/100", "ni", "?"),
    ("68", "nu", "??"), ("69/71/72", "ja", "?"), ("70", "ki", "?"), ("73", "mo", "?"),
    ("74", "wi", "?"), ("75", "ra", ""), ("82", "sa", "?"), ("85/96/114", "ri", ""),
    ("87", "la", "?"), ("88/89/90", "jo", ""), ("91", "mi", "?"), ("92", "zi2", "??"),
    ("95", "wa", "?"), ("97", "ro", ""), ("98", "qa", "??"), ("102/101", "a", ""),
    ("104", "i", ""), ("107", "za2", "??"), ("110", "ke/ku", "??"), ("112", "ze/ke", "??"),
]
GRADE = {"": "validated", "?": "unconfirmed", "??": "dubious"}
sv, conf = {}, {}
for grp, val, m in V:
    for n in grp.split("/"):
        k = key(n)
        assert k not in sv, k
        sv[k] = val
        conf[k] = GRADE[m]

dump({
    "id": "cm_valerio2016",
    "script": "Cypro-Minoan",
    "citation": "Valério, Miguel F. G. (2016). Investigating the Signs and Sounds of Cypro-Minoan. PhD thesis, Universitat de Barcelona (supervisor I.-X. Adiego).",
    "url": "http://hdl.handle.net/10803/385842 (also https://hdl.handle.net/2445/99521; text via https://diposit.ub.edu/server/api/core/bitstreams/6f4aca19-7b30-4b09-9c6e-4ccf22368ea6/content)",
    "language": "unspecified (value transfer)",
    "licence": "(c) Valério, 2016; repository marks it openAccess (no CC licence stated in metadata)",
    "numbering": "Olivier CM (e.g. CM102). Valério merges Olivier signs into allograph groups (e.g. 102/101, 85/96/114, 65+67+99/100); every member of a group gets the group value here. His sub-forms 37b and 72b have no Olivier number of their own: CM037 below = his 'CM 37' (pu2?? or so??); his '37b/41' -> zi? is stored under CM041 only; his '72b' -> pa2?? is NOT stored (CM072 = ja?, from the group 69/71/72).",
    "sign_values": sv,
    "confidence": conf,
    "notes": "Source: section 5.8 'Summary of the results' (sign-by-sign, thesis pp. ~430-442) and Table 5.27 'Grid of phonetic values after their testing' (p. 443). Grading per Introduction p. 33: no mark = supported by all three methods (comparative, internal/distributional, readings) = 'validated'; one '?' = two methods = 'unconfirmed'; '??' = one method = 'dubious'. Thesis summary: 9 validated groups, 29 unconfirmed, 22 dubious, 10 untransliterated (60 forms with values). Alternatives kept as printed: CM035 'wi2?? or we??', CM037 'pu2?? or so??', CM046/047 's/tu?' (stored su/tu), CM061 'tu?? or pu??', CM110 'ke/u??' (stored ke/ku), CM112 'z/ke??' (stored ze/ke), CM062 '(C)o??' (vowel o, consonant unknown). Subscript-2 values (we2, wo2, wi2, pu2, zi2, za2) are Valério's labels for second series, by analogy with Linear B/Cypro-Greek conventions. Left untransliterated (no value): CM010, 026, 030, 036, 052, 060, 076, 080, 081, 086, 103, 105. Also not stored: 72b -> pa2??. Values largely by comparison with Linear A and the Cypro-Greek syllabary, tested on RASH Atab 004 (Ugarit) personal names. The thesis also has Table 3.126 (comparative-only hypotheses) and Table 4.21 (after internal analyses), superseded by Table 5.27.",
})

# ---- Consensus table compiled by Valerio 2016, Table 3.2 ----
C = [("01", "we", "near-consensual"), ("04", "t/da", "consensual"), ("05", "l/ro", "consensual"),
     ("06", "p/ba", "consensual"), ("08", "na", "near-consensual"), ("23", "ti", "consensual"),
     ("25", "k/ga", "near-consensual"), ("44", "se", "near-consensual"),
     ("87", "l/ra", "near-consensual"), ("102", "a", "consensual")]
dump({
    "id": "cm_consensus1956_2013",
    "script": "Cypro-Minoan",
    "citation": "Consensus of nine comparative studies 1956-2013 (Sittig 1956; É. Masson 1973/1974; Saporetti 1976; Faucounau 1977/1980; Nahm 1981/1984; Duhoux 2009/2013; Facchetti et al. 2013; Olivier 2013; Steele 2013), as compiled in Valério 2016, PhD thesis, Universitat de Barcelona, Table 3.2 (p. 169).",
    "url": "http://hdl.handle.net/10803/385842",
    "language": "unspecified (value transfer)",
    "licence": "(c) Valério, 2016; repository marks it openAccess (no CC licence stated)",
    "numbering": "Olivier CM",
    "sign_values": {key(n): v for n, v, _ in C},
    "confidence": {key(n): c for n, _, c in C},
    "notes": "Table 3.2 'Consensual or near-consensual hypothetical values of Cypro-Minoan syllabograms from comparative approaches (1956-2013)'. Consensual = 8-9 of 9 authors agree; near-consensual = 6-7 of 9. Stop values are generic ('p/ba' = p or b or other marked variant; 'l/ro' = l or r). A summary of earlier scholarship, not a new claim; useful as a baseline.",
})

# ---- Lackadaisical Security 2025 (GitHub repo; AI-assisted) ----
L = {"01": "wa-na-ka", "02": "du-pu-re", "03": "te-re-ta", "04": "qa-si-re-u", "05": "ko-re-te",
     "10": "si-to", "11": "a-ge-ja", "12": "qo-o", "13": "e-pi-ko-wo", "14": "ka-ko",
     "15": "ke-ra-me-ja", "20": "ku-pi-ri-jo", "21": "ri-me-ne", "22": "wa-na-ka-te-ro",
     "23": "do-e-ro", "24": "a-po-te-ka", "30": "a-ka-wi-ja", "31": "ke-re-te",
     "32": "a-ka-i-wi-jo", "33": "de-se-mo", "40": "ta-ra-si-ja", "41": "su-no-do",
     "42": "e-pi-ko-wo", "43": "o-mo-ro", "44": "me-ta-ki-ti-me-na"}
dump({
    "id": "cm_lackadaisical2025",
    "script": "Cypro-Minoan",
    "citation": "Lackadaisical Security ('The Operator') & 'Spectre Node Drift-007 (GPT)'. Cypro-Minoan Script Master Lexicon, v9.0 (2025-08-17), file cypro_minoan_lexicon_MASTER-2025-09-11.json.",
    "url": "https://github.com/Lackadaisical-Security/Cypro-Minoan-Research",
    "language": "not explicitly stated; readings are Mycenaean-Greek/Linear-B-style words (e.g. wa-na-ka 'king', ku-pi-ri-jo 'Cyprus')",
    "licence": "JSON metadata: CC BY-NC 4.0; repo README: dual Ghost License v1.0 + Ancient Scripts Attribution License v1.0 (GitHub: NOASSERTION)",
    "numbering": "Olivier-style CM### ids (symbol_id CM001...). No concordance or glyph images given, so it is unclear that ids match Olivier's sign shapes.",
    "sign_values": {key(n): v for n, v in L.items()},
    "notes": "Repo/AI-generated claim (co-author is a GPT 'node'); claims '35 deciphered with 99.9% confidence'. Values are WHOLE WORDS per sign (logographic readings), not CV syllables, so they are not comparable to syllabic value claims. Per-sign confidences 0.993-0.999 in source. CM013 and CM042 both given 'e-pi-ko-wo'. Excluded non-phonetic entries: CM050-054 (numerals/'decimal-base' etc.) and CM060-062 ('CV-structure', 'phonetic-value', 'script-system'). The FINAL_..._COMPLETE.json companion file is malformed JSON (missing comma, line 11) and was not used. Flagged as low quality.",
})
