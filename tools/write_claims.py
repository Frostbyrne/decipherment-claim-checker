"""Write decipherment-claim JSON files for Phaistos Disc and Cretan Hieroglyphic.
Usage: nice -n 19 python3 -I write_claims.py <table72_parsed.json> <outdir>
All values transcribed from the sources named in each record (see 'notes').
"""
import json
import os
import sys

table72_path, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)

PD_NOTE = "single short text (~241 tokens, 45 sign types): low statistical power."
EVANS = "Evans PD01-45"


def pd(d):
    return {("PD%02d" % k if isinstance(k, int) else k): v for k, v in d.items()}


claims = []

# ---------------------------------------------------------------- Owens & Coleman
owens = {
    1: "je", 2: "i", 3: "u", 4: "nwa", 5: "pu?", 6: "de", 7: "ti", 8: "no", 9: "pe (*301)",
    10: "zu? / wjo?", 11: "twe", 12: "qe", 13: "pa?", 14: "ta? (*305?)", 15: "so", 16: "ze",
    18: "ru2 (rju) / ai2?", 19: "da", 20: "ki? / two? / ne? (*417?)", 21: "swi / pa3?",
    22: "zo", 23: "na", 24: "e", 25: "dwa (*86)", 26: "ra2 (rja)", 27: "wi / wa?", 28: "jo",
    29: "au? / sa2 (sja)", 30: "me? / qim (kwi)", 31: "ku", 32: "ra", 33: "sa", 34: "pi",
    35: "te", 36: "ni", 37: "ra3 (raj)", 38: "ka", 39: "re", 40: "tu", 41: "si?", 43: "ta2 (tja)",
    44: "mi?", 45: "di",
}
claims.append({
    "id": "pd_owens_coleman2017",
    "script": "Phaistos Disc",
    "citation": "J. Coleman & G. Owens, 'A table of similarities between signs of the Phaistos Disk, Cretan hieroglyphs and seals, signs on the Arkalochori axes, and Linear A/B' (signary_July2017b; first posted 28 Nov 2012, last update 20 Jul 2017), Daidalika, Hellenic Mediterranean University (formerly TEI Crete). Basis of Owens & Coleman 2014 'Minoan goddess hymn' reading.",
    "url": "https://daidalika.hmu.gr/wp-content/uploads/2020/11/signary_July2017b.pdf",
    "language": "Minoan (read with Mycenaean Linear B values transferred via Linear A homomorphs)",
    "licence": "not stated",
    "numbering": EVANS,
    "sign_values": pd(owens),
    "notes": PD_NOTE + " Source quality: author's own online table (not peer-reviewed; Owens's PD reading has no peer-reviewed publication). Values = the 'Received reading from Myc Gk in Lin B' column, sign order verified against the rendered PDF pages (sign numbers are drawn beside each glyph) and against the word readings quoted in the same PDF (B7 pa-je-re-sa, B16 de-te-ra-re-sa, B17-26 i-*301-wi-je au-ni-ti-no ... ti-di-ti, B13 AUEENETE with 20=ne). Where the source gives alternatives they are separated by ' / ' in the source's order. PD17 has only a Linear A comparison (*322), no value; PD42 has no value. PD22: table gives 'zo' (A318), but the word readings in the same PDF transliterate PD22 as di2 (Younger's value for A318). PD36: row headed 'OLIVE? A syllabic value is not known' followed by 'ni (FIGS)'; word readings use ni. PD09 = Linear A *301, read pe (source cites '? B72'). PD20: 'ne?' alternative stated explicitly (AB24 ne). Raw copy: /home/frost/dcc/raw/claims/owens_daidalika/.",
})

# ---------------------------------------------------------------- Woudhuizen 2016 (PD part)
w_pd = {
    1: "SARU(+r)+má", 2: "ÁMU, á", 3: "ḪARMAḪI, [ḫár]", 4: "ḪISḪIA, [ḫì]", 5: "TIWA, ti; PATA",
    6: "domina; mi4", 8: "KATA, kà; ANAN", 11: "sol suus", 12: "TURPI, [tu6]; pa4", 14: "UTNA, tu5",
    15: "TUZI", 16: "li", 17: "anulus", 18: "sa6", 20: "yá", 24: "[PARNA, pa5]", 25: "navis, na",
    26: "SURNA, sú", 28: "lí", 29: "WALWA, wal, ú", 30: "ma", 31: "ARA, ar, ra", 32: "TINTAPU, ti5; zì; i5",
    33: "wa8", 36: "WIANA, wi; TUWARSA", 38: "WÁSU, [wa10]", 39: "TARḪUNT; TÉSUP; ḫà", 43: "ASU, [as], su",
    44: "TESUP, tes, té, tí", 45: "ḪAPA; NAḪAR, ná", "PD46": "[+ti], +r, +ra, +ri", "PD47": "(determ. of PN)",
}
claims.append({
    "id": "pd_woudhuizen2016",
    "script": "Phaistos Disc",
    "citation": "F.C. Woudhuizen, Documents in Minoan Luwian, Semitic and Pelasgian (Publications of the Henri Frankfort Foundation 14), Amsterdam: Dutch Archaeological and Historical Society, 2016; section I.1.2 'Signary' pp. 42-44 (CH/PD signs vs Luwian hieroglyphic), with the disc text in section I.10.",
    "url": "https://www.talanta.nl/wp-content/uploads/2014/08/2016_Documents_in_Minoan_Luwian_Semitic_and_Pelasgian.pdf",
    "language": "Luwian (Cretan dialect), Luwian-hieroglyphic-derived values",
    "licence": "not stated (PDF openly hosted by talanta.nl)",
    "numbering": "Evans PD01-45 plus PD46 (oblique 'thorn'/virgule stroke) and PD47 (personal-name determinative) as in Achterberg et al. 2004 (D01-D47); Woudhuizen numbers the disc as CHIC # 333.",
    "sign_values": pd(w_pd),
    "notes": PD_NOTE + " Source quality: book (privately-published monograph series of the Henri Frankfort Foundation; not peer-reviewed in the usual sense; Woudhuizen is a co-author of Achterberg et al. 2004). Values copied verbatim from the 'value' column of the Signary list (checked against page images: UPPERCASE = Luwian logogram reading per Laroche convention, lowercase = syllabic value; values in [ ] are 'attested for CH only'; Latin words in bold = logograms with Latin glosses). Only the 32 disc signs with a Luwian-hieroglyphic correspondence are listed there; the remaining disc signs (07, 09, 10, 13, 19, 21-23, 27, 34, 35, 37, 40-42) have no entry in this list although the book's transliterations (e.g. A1 á-tu6 mi1-SARU, A2 pa5-ya1-tu6) imply further values. Same school as pd_achterberg2004 and broadly consistent with it.",
})

# ---------------------------------------------------------------- Achterberg et al.
ach = {
    1: "SARU (logogram)", 2: "a", 4: "hi", 7: "sa2", 11: "SOL SUUS (logogram)", 12: "tu", 13: "mi1",
    18: "sa", 22: "i", 24: "pa", 25: "na1", 27: "ku", 29: "u", 33: "wa", 34: "ri", 35: "ta",
    36: "wi", 38: "wa1", 39: "ha (TARHUNT thunderbolt logogram)", 40: "ya1", 45: "na2", "PD46": "ti",
}
claims.append({
    "id": "pd_achterberg2004",
    "script": "Phaistos Disc",
    "citation": "W. Achterberg, J. Best, K. Enzler, L. Rietveld & F. Woudhuizen, The Phaistos Disc: A Luwian Letter to Nestor (Publications of the Henri Frankfort Foundation 13), Amsterdam 2004; 3rd revised edition 2021.",
    "url": "https://en.wikipedia.org/wiki/Phaistos_Disc_decipherment_claims",
    "language": "Luwian",
    "licence": "not stated (book); Wikipedia text CC BY-SA 4.0; 12aiko55 repo MIT",
    "numbering": "Achterberg D01-D47 = Evans 01-45 + D46 (oblique stroke/virgule, value -ti) + D47; the 12aiko55 transcription states its D-numbers match Evans frequencies for all 16 matched signs.",
    "sign_values": pd(ach),
    "notes": PD_NOTE + " Primary book not accessed; values assembled from secondary transcriptions, per-sign provenance: (a) explicitly stated on English Wikipedia 'Phaistos Disc decipherment claims' (citing Achterberg et al. 2004): PD01 = logogram SARU, PD02 = word-initial a2, PD11 = logogram 'sol suus', PD12 = tu (TURPI), PD39 = thunderbolt logogram of Tarhunt, PD46 (stroke) = -ti; (b) GitHub 12aiko55/phaistos-disc-analysis, file phaistos_achterberg_arena.py dict ACH_2021, labelled 'Achterberg, Best, Enzler, Rietveld & Woudhuizen (2021) third revised edition': 02 a, 07 sa2, 12 tu, 22 i, 24 pa, 25 na1, 27 ku, 29 u, 33 wa, 35 ta, 36 wi, 38 wa1, 39 ha, 40 ya1, 45 na2 (repo comments note 02, 22, 29 occur only word-initially); (c) derived by me by aligning the Wikipedia-quoted opening transliteration 'a-tu mi1-SARU sa+ti / pa-ya-tu / u na-sa2-ti / u u-ri / a-tu hi-ya-wa' with the standard Evans transcription of A1-A5 (02-12-13-01-18 / 24-40-12 / 29-45-07 / 29-29-34 / 02-12-04-40-33): PD13 mi1, PD18 sa, PD34 ri, PD04 hi (all other aligned signs agree with (a)/(b)). All overlapping values also agree with pd_woudhuizen2016. Source quality: book, via Wikipedia + unreviewed repo transcription (medium-low). Not to be confused with the 12aiko55 author's own 'G_LUWIAN' key (pd_12aiko55_gluwian2026).",
})

# ---------------------------------------------------------------- Faucounau
fauc = {2: "ka", 12: "s", 13: "(a)r", 1: "ko", 18: "syo", 24: "pa", 40: "yi", 29: "a", 45: "ri",
        7: "o", 34: "mo", 4: "læ", 33: "to", 27: "te", 44: "tmæ", 8: "næ"}
claims.append({
    "id": "pd_faucounau",
    "script": "Phaistos Disc",
    "citation": "J. Faucounau, Le déchiffrement du Disque de Phaistos: preuves et conséquences, Paris: L'Harmattan, 1999 (first announced 1975); values here as quoted on English Wikipedia 'Phaistos Disc decipherment claims' (section 'Proto-Ionic').",
    "url": "https://en.wikipedia.org/wiki/Phaistos_Disc_decipherment_claims",
    "language": "proto-Ionic Greek (syllabic script with some consonant signs)",
    "licence": "Wikipedia text CC BY-SA 4.0; book not stated",
    "numbering": EVANS,
    "sign_values": pd(fauc),
    "notes": PD_NOTE + " Only PD12 = s is stated explicitly (Wikipedia: Duhoux 2000 'sceptical about the consonantal sign s (D12)'). All other values are derived by me by aligning Faucounau's quoted opening 'ka-s (a)r-ko-syo / pa-yi-s / a-ri-o / a-a-mo / ka-s læ-yi-to / te-ri-o-s / te-tmæ-næ' with the Evans transcription of A1-A7 (02-12-13-01-18 / 24-40-12 / 29-45-07 / 29-29-34 / 02-12-04-40-33 / 27-45-07-12 / 27-44-08); alignment is internally consistent across all repeats (02=ka x2, 12=s x4, 29=a x3, 40=yi x2, 45=ri x2, 07=o x2, 27=te x2). Faucounau reads side A first, from the rim inwards. His Anistoriton article (2000/2001, archived) gives no sign table; it states only negatives (sign 25 cannot be NA, sign 26 cannot be KE). Full 45-sign table is in the 1999 book (not accessed). Source quality: book via Wikipedia + my alignment (low-medium).",
})

# ---------------------------------------------------------------- Fischer
claims.append({
    "id": "pd_fischer1988",
    "script": "Phaistos Disc",
    "citation": "S.R. Fischer, Evidence for Hellenic Dialect in the Phaistos Disk, Bern: Peter Lang, 1988 (also Glyphbreaker, 1997); values as reported by B.E. Colless, 'The Phaistos Syllabary' (Collesseum website).",
    "url": "https://sites.google.com/view/collesseum/phaistosscript",
    "language": "Greek (Hellenic dialect)",
    "licence": "not stated",
    "numbering": EVANS,
    "sign_values": pd({10: "a", 42: "we"}),
    "notes": PD_NOTE + " Only two Fischer values found in open sources, both via Colless's blog: 'Steven Fischer suggests that A is represented on the Disc by the arrow (PD10)' and PD42 caterpillar 'Steven Fischer (p. 49) ... proposes WE'. Fischer's full grid (book) not accessed. Source quality: secondary blog report of a book (low). Essentially unusable for statistics.",
})

# ---------------------------------------------------------------- Colless
colless = {1: "ye?", 10: "ha?", 12: "qe?", 14: "pe?", 18: "ti?", 20: "yo?", 22: "sa", 24: "de",
           25: "pa?", 27: "ta?", 29: "ma?", 30: "qi? / qo?", 35: "te?", 37: "i?", 39: "re?", 42: "we?", 45: "rya??"}
claims.append({
    "id": "pd_colless",
    "script": "Phaistos Disc",
    "citation": "B.E. Colless, 'The Phaistos Syllabary', Collesseum (personal website, Google Sites), accessed 2026-12-07.",
    "url": "https://sites.google.com/view/collesseum/phaistosscript",
    "language": "Minoan (Linear A/B value transfer by sign similarity)",
    "licence": "not stated",
    "numbering": EVANS,
    "sign_values": pd(colless),
    "notes": PD_NOTE + " Values are the bracketed Linear A/B comparisons on the sign list, e.g. 'PD 1: man striding ... [LAB 46 YE?]'; question marks are the author's. PD10 given as '[LB 25 HA?]' (LB25 = a2/ha). PD43 only 'cp. LAB66 TYA?' (comparison, not recorded). Source quality: blog (retired academic, personal hypothesis).",
})

# ---------------------------------------------------------------- Rasmussen
ras = {1: "pa", 2: "is", 3: "si", 4: "ap", 5: "pu", 6: "wa", 7: "ti", 8: "ki", 9: "hut", 10: "u",
       11: "ar", 12: "ku", 13: "kwe", 14: "tu", 15: "at", 16: "a", 17: "ke", 18: "ra", 19: "lu", 20: "li",
       21: "we", 22: "isk", 23: "sa", 24: "ma", 25: "ha", 26: "wi", 27: "la", 28: "za", 29: "mi", 30: "ija",
       31: "ka", 32: "i", 33: "pi", 34: "zi", 35: "ta", 36: "vi", 37: "se", 38: "hi", 39: "na", 40: "it",
       41: "va", 42: "ru", 43: "su", 44: "he", 45: "ja"}
claims.append({
    "id": "pd_rasmussen2010",
    "script": "Phaistos Disc",
    "citation": "F. Rasmussen, 'The Phaistos Disc' (PDF, created 2010-05-03), Finn Rasmussens hjemmeside, finse.dk.",
    "url": "https://www.finse.dk/phaistos.pdf",
    "language": "Hittite/Anatolian (acrophonic, early Indo-European)",
    "licence": "not stated",
    "numbering": EVANS,
    "sign_values": pd(ras),
    "notes": PD_NOTE + " Full 45-sign key from the author's Table 1 (Decipherment) and Table 2 (syllable grid). Internal inconsistency: Table 1 assigns PD29 (cat) 'mi' (and the PD42 note says 'mi is used by P29'), but Table 2 lists '29 ni'; recorded as mi. Also transcribed in GitHub shandrokha/phaistos-disc app/js/engine/data.mjs (RASMUSSEN_PHONETIC), identical to the primary. Source quality: amateur web PDF (not peer-reviewed).",
})

# ---------------------------------------------------------------- Revesz
rev = {1: "m", 2: "k", 6: "ɒ", 7: "v", 8: "ɛ", 9: "n", 10: "t͡s", 11: "i", 12: "j / jom / jon", 14: "m",
       15: "s", 18: "s", 19: "t", 21: "u / uz", 22: "g", 23: "d", 24: "z", 25: "o", 26: "p", 27: "ʃ",
       28: "l", 29: "j", 30: "b", 31: "ɲ", 32: "l", 33: "h", 34: "m", 35: "n", 36: "r", 37: "k", 38: "f",
       39: "ʒ", 40: "u", 41: "ɟ͡ʝ", 45: "c͡ç"}
claims.append({
    "id": "pd_revesz2016",
    "script": "Phaistos Disc",
    "citation": "P.Z. Revesz, 'A Computer-Aided Translation of the Phaistos Disk', International Journal of Computers 10 (2016) 94-100 (preliminary version AMCSE 2015).",
    "url": "https://www.naun.org/main/NAUN/computers/2016/a282001-455.pdf",
    "language": "Proto-Finno-Ugric / Proto-Hungarian",
    "licence": "not stated",
    "numbering": EVANS,
    "sign_values": pd(rev),
    "notes": PD_NOTE + " Values are IPA sound values from Fig. 1 (read from the rendered figure); mostly single consonants/vowels (alphabetic-type, from Revesz's earlier sign correspondences with Old Hungarian/Phoenician/South Arabic/Greek), so not CV syllables. j* = /j/, /jom/ or /jon/; u* = /u/ or /uz/. PD09 /n/ (paper replaces the earlier /r/); PD28 /l/ new in this paper. Unvalued: 03, 04, 05, 13, 16, 17, 20, 42, 43, 44. Source quality: journal paper (NAUN, low-tier, peer review nominal).",
})

# ---------------------------------------------------------------- shandrokha (Daidalika-derived repo reading)
sh = {1: "je", 2: "° (determinative)", 3: "u", 4: "nwa", 5: "pu", 6: "de", 7: "ti", 8: "no", 9: "pe", 10: "zu",
      11: "twe", 12: "qe", 13: "pa", 14: "ta", 15: "so", 16: "ze", 18: "ti", 19: "sa", 20: "ra", 21: "swi",
      22: "zo", 23: "na", 24: "e", 25: "dwa", 26: "rja", 27: "wi", 28: "re", 29: "ma", 30: "me", 31: "ku",
      32: "ra2", 33: "sa", 34: "pi", 35: "te", 36: "ni", 37: "tu", 38: "ka", 39: "i", 40: "ru", 41: "si",
      42: "mi", 43: "tja", 44: "di", 45: "rja"}
claims.append({
    "id": "pd_shandrokha2026",
    "script": "Phaistos Disc",
    "citation": "S. Shandrokha, Phaistos Disc Statistical Analysis Workbench, v1.0.0 (2026-05-18), Zenodo doi:10.5281/zenodo.20267825; GitHub shandrokha/phaistos-disc, app/js/engine/data.mjs (PHONETIC).",
    "url": "https://github.com/shandrokha/phaistos-disc",
    "language": "Minoan / Linear A (values derived from Daidalika signary + Linear A homomorphs)",
    "licence": "CC BY-SA 4.0",
    "numbering": EVANS,
    "sign_values": pd(sh),
    "notes": PD_NOTE + " Repo author's own 'Daidalika-derived' reading with per-sign confidence tags (HIGH: 12 qe, 19 sa, 29 ma, 31 ku); PD17 unvalued ('?17'). Differs from the primary Owens/Coleman table in many places (e.g. 19, 20, 28-30, 32, 36-45: the repo re-derived values from its own HOMOMORPH_SET, e.g. 39 = AB28 i, 44 = AB07 di, 45 = AB76 rja, whereas Owens's table has 39 re, 44 mi?, 45 di). The repo itself documents two discrepancies (sign 02, 18) but the offsets 37-45 suggest a misalignment; treat as an independent derivative claim, not as Owens's key. Source quality: repo/Zenodo software release (preprint-level).",
})

# ---------------------------------------------------------------- 12aiko55 G_LUWIAN
claims.append({
    "id": "pd_12aiko55_gluwian2026",
    "script": "Phaistos Disc",
    "citation": "12aiko55, 'Statistical Analysis of the Phaistos Disc: A Computational Methodology for Phonetic Key Evaluation' (GitHub 12aiko55/phaistos-disc-analysis, PAPER_EN.md §3.3, phaistos_achterberg_arena.py G_LUWIAN; Zenodo metadata in .zenodo.json), 2026.",
    "url": "https://github.com/12aiko55/phaistos-disc-analysis",
    "language": "Luwian (Luwian hieroglyphic vocabulary, Hawkins 2000 / Melchert 2003)",
    "licence": "MIT",
    "numbering": "Ambiguous: PAPER_EN.md §2.2/§3.3 says these are 'Achterberg phonetic system numbers - not the same as Evans/Godart' (e.g. 'Achterberg #36 != Evans #36 VINE'), but phaistos_achterberg_arena.py says 'Sign numbers are Evans/Godart canonical' and §7.15.2 lists them beside Evans frequencies (#02 19x, #07 18x, #12 17x ...). Recorded under PD keys as given; no concordance supplied.",
    "sign_values": pd({2: "za", 36: "wa", 11: "tar", 22: "ha", 7: "ti", 29: "na", 6: "an", 12: "zi", 45: "tiwa", 1: "i"}),
    "notes": PD_NOTE + " Repo author's own 10-sign key, labelled 'G_LUWIAN (Achterberg 2004)' in code but described in the paper as derived from Hawkins/Melchert Luwian vocabulary; it disagrees with the Achterberg/Woudhuizen values (e.g. PD02 za vs a, PD12 zi vs tu), so it is NOT Achterberg's key. Paper admits 'G_LUWIAN was constructed with knowledge of disc statistics'. Source quality: repo/Zenodo preprint (low).",
})

# ---------------------------------------------------------------- Lackadaisical PD
lk = {2: "wa-na-ka", 1: "du-pu2-re", 40: "ghe-ra", 20: "ka", 26: "mu", 35: "ru-ma", 7: "ma-ru", 24: "ka-ko",
      39: "pa-ni", 3: "a-sa", 4: "se-la", 38: "te-la", 21: "wa-na-ka-ta", 14: "ku-ru-so", 15: "a", 9: "bu-ru",
      12: "qe", 19: "me-na", 22: "vi-ra-ap", 31: "ku-ro", 36: "a-pa-ad", 13: "ka-ta", 27: "ki-ro",
      23: "ko-re-te", 10: "bu-ru", 8: "ka-ra-ta", 11: "qa-si-re-u", 17: "hol", 30: "sa-ka-vi-ra",
      16: "tek-ka-ra", 37: "ya-ne", 33: "re", 6: "a-sa-sa-ra-me", 28: "e-re-pa", 29: "ma", 45: "hol-ti"}
claims.append({
    "id": "pd_lackadaisical2025",
    "script": "Phaistos Disc",
    "citation": "Lackadaisical Security, 'Phaistos Disc Script Decipherment: Complete Research Archive' (2025; master lexicon v2.0.0-UDM20, 2026-10-18), GitHub Lackadaisical-Security/Phaistos-Disc-Decipherment, file phaistos_disc_lexicon_MASTER-2026-10-28.json (field phonetic_value).",
    "url": "https://github.com/Lackadaisical-Security/Phaistos-Disc-Decipherment",
    "language": "Minoan (Linear-A/Linear-B administrative vocabulary; 'pre-IE substrate')",
    "licence": "Ghost License v1.0 + Ancient Scripts Attribution License v1.0 (restrictive; commercial licensing fees stated)",
    "numbering": EVANS,
    "sign_values": pd(lk),
    "notes": PD_NOTE + " Mostly word-level/logographic readings (one Mycenaean-style word per sign, e.g. 02 wa-na-ka, 31 ku-ro), not a syllabic key; generated with LLM co-authors (metadata lists GPT/Sonnet/Gemini). Omitted: entries with '—' (18, 25, 32, 34, 41, 42), a 'Stroke Modifier' entry, and ambiguous ids 'Sign 24B / 04' (a-sa) and 'Sign 35B / 43' (de-de-ro); PD05 and PD44 absent. Source quality: repo, unreviewed (very low).",
})

# ---------------------------------------------------------------- CH: Meissner & Salgarella table 7.2
t72 = json.load(open(table72_path, encoding="utf-8"))
ch_vals = {}
no_value = []
for k, v in t72.items():
    vals = list(v["values"])
    if k == "CH053":
        vals = ["ra?"]  # source: 'AB 60/ra ?' (question mark after glyph)
    keys = [k]
    if k == "CH074/75":
        keys = ["CH074", "CH075"]
    if not vals:
        no_value.append(k)
        continue
    for kk in keys:
        ch_vals[kk] = " / ".join(vals)
claims.append({
    "id": "chic_lineara_transfer",
    "script": "Cretan Hieroglyphic",
    "citation": "T. Meissner & E. Salgarella, 'The Relationship between Cretan Hieroglyphic and the Other Cretan Scripts', ch. 7 in M. Civitillo, S. Ferrara & T. Meissner (eds), Cretan Hieroglyphic, Cambridge University Press 2024, pp. 134-164, Table 7.2 'Cretan Hieroglyphic and Linear A signs and their real-world referents'. doi:10.1017/9781009490122.009",
    "url": "https://www.cambridge.org/core/product/identifier/9781009490122%23c7/type/book_part",
    "language": "unknown (Minoan); conventional transfer of Linear B values to Linear A homomorphs",
    "licence": "CC BY-NC-ND 4.0 (Open Access, as stated on the Cambridge Core chapter page)",
    "numbering": "CHIC (Olivier & Godart 1996) sign numbers; syllabograms CH001-096, logograms CH153-182 as in the table",
    "sign_values": ch_vals,
    "notes": "Standard-reference homomorph table (collected from CHIC and later scholarship, incl. Ferrara, Montecchi & Valério 2021, Salgarella 2021). Each value = the Linear B phonetic value of the Linear A comparandum ('AB nn/xx'); multiple comparanda are listed in the source 'in decreasing order of likelihood' and are joined here with ' / ' in that order. UPPERCASE = logogram/ideogram (VIR, MUL?, GRA, OLIV, FIC, VINa, AROM, OLE, CROC, TELA, SAG, JAC?), not phonetic. Comparanda without a known value (A 3xx, AB *22, *47, *56, *65, *79, *86, AB 180, B 204, B 209) are dropped; CH signs whose comparanda are all unvalued or absent: " + ", ".join(no_value) + ". The table compares shapes only, not functions; CHIC itself accepts only ~30 CH-LA syllabogram equations (p. 19), so many entries here are tentative. The authors' own new proposals (bold in print) are not distinguished. Equivalences noted in the table: CH077 = CH178, CH155 = CH024, CH174 = CH031, CH175 = CH042, CH176 = CH050, CH177 = CH062. CH053 'ra?' carries the source's question mark. Parsed with /home/frost/dcc/tools/parse_chic_table72.py from pdftotext output (raw: /home/frost/dcc/raw/claims/ferrara/). Source quality: peer-reviewed academic book (CUP).",
})

# ---------------------------------------------------------------- CH: Woudhuizen 2016
w_ch = {
    "CH001": "AMU",                       # E2
    "CH018": "PÁRA",                      # E73
    "CH016": "TARKU",                     # E65
    "CH028": "KURUNT; rú",                # E99
    "CH011": "SÁSA, sà",                  # E63
    "CH012": "MUWA (m+UWA), mu",          # E62
    "CH014": "TAPAR, tà",                 # E68
    "CH025": "TELIPINU, [te]",            # E97
    "CH031": "NURATI, nú",                # E92
    "CH070": "*luk-, lu",                 # E112
    "CH005": "TIWATA, ti6",               # E5
    "CH034": "UTNA, tu5",                 # E114
    "CH039": "PARNA, pàr, [pa5]",         # E46
    "CH043": "TUZI",                      # E12
    "CH051": "ZITI, zí",                  # E15
    "CH056": "SASA, sa5",                 # E24-5
    "CH050": "(determ. of PN)",           # E14
    "CH057": "SARU(+r)+má",               # E27
    "CH044": "pí",                        # E18 (stated p. ~ section on Cypro-Minoan)
    "CH049": "ni",                        # E13
    "CH092": "ru",                        # E30
    # Evans 1909 numbers with no CHIC concordance given in the book:
    "E16": "tá", "E7": "ḪISḪIA, [ḫì]", "E57": "navis, na", "E10": "TÀ, tà", "E9": "PIA, pi; ár",
    "E11": "TA6, ta6", "E64": "MALIA, ma6", "E67": "ma", "E77": "lí", "E82": "TINTAPU, ti5; zì; i5",
    "E79": "ARA, ar, ra", "E59": "wa8", "E84": "NATARA, [na6]", "E100": "(+)tì", "E88": "sá",
    "E96": "LALA, la", "E115": "ḪAPA; NAḪAR, ná", "E42": "sa6", "E41": "WANA, wa9", "E17": "li",
    "E Fig. 70b": "KARKARIS, ká", "E47": "kí", "E122": "sa", "E138": "magistratus (torque)",
    "E19": "ta5, ti4", "E69": "aper2",
    # signs cited by CHIC document number, line (seal face), Arkalokhori axe (DA), Malia altar (MA), etc.
    "#271,3": "PÁRANA", "#300,2": "TARKASNA, ta4", "#213,1 (bucranium)": "WAWA, UWA, u", "#213,1 (*391)": "mi, má, m",
    "#303,4 (*179-180)": "hordeum; ḪWÀ", "#303,4 (*446)": "ki", "#236,1": "arcus cum sagitta", "#277,1": "ḪASU, ḫa8",
    "#293,3 (*306)": "ḫí", "#293,3 (*439)": "wa", "#294,3 (*397-398)": "TINATA/I, ta?", "#294,3 (*400)": "“1000”",
    "#297,3": "à", "#271,2": "ḫur", "DA8": "l(a)", "DA11": "NAWA, na4, nā4; [ḫù]", "DA12": "[ḫa5]",
    "MA12": "ḪAWA, ḫa4", "MA13": "ḪWI, ḫù", "MA6": "ti8", "LF VIIb": "mà, mì",
    "B Abb. 3": "MASANA, ma4; sí", "B p. 13": "vita; WÀSU, wa12",
}
claims.append({
    "id": "ch_woudhuizen2016",
    "script": "Cretan Hieroglyphic",
    "citation": "F.C. Woudhuizen, Documents in Minoan Luwian, Semitic and Pelasgian (Publications of the Henri Frankfort Foundation 14), Amsterdam 2016, section I.1.2 'Signary' pp. 42-44 (85 CH signs vs Luwian hieroglyphic) and Fig. 25.",
    "url": "https://www.talanta.nl/wp-content/uploads/2014/08/2016_Documents_in_Minoan_Luwian_Semitic_and_Pelasgian.pdf",
    "language": "Luwian (Cretan Luwian), values from Luwian hieroglyphic homomorphs",
    "licence": "not stated (PDF openly hosted by talanta.nl)",
    "numbering": "Mixed. Source uses Evans 1909 (Scripta Minoa) numbers 'E##'; converted to CHIC 'CH###' only where the same book states the concordance ('E## or CHIC###'): E2=001, E5=005, E12=043, E13=049, E14=050, E15=051, E18=044, E24-25=056, E27=057, E30=092, E46=039, E62=012, E63=011, E65=016, E68=014, E73=018, E92=031, E97=025, E99=028, E112=070, E114=034 (also E36=042, E44=038, E60=019, E86=020, E101=029 without values here). Unconverted keys kept as in source: E## (Evans 1909), '#nnn,line' (CHIC inscription number and sign position), DA# (Arkalokhori axe), MA# (Malia altar stone), 'LF VIIb' (as printed, unexplained), 'B' (Bossert 1932). Phaistos-disc entries of the same list are in pd_woudhuizen2016.",
    "sign_values": w_ch,
    "notes": "UPPERCASE = Luwian hieroglyphic logogram reading, lowercase = syllabic value, [ ] = value attested for CH only (per source). CH044 pí, CH049 ni, CH092 ru come from running text (Cypro-Minoan paragraph and note 9 of the toponym section), the rest from the Signary list. Source quality: book (Henri Frankfort Foundation monograph; fringe Luwian-hypothesis school; Woudhuizen's LH work has been criticised as unreliable).",
})

# ---------------------------------------------------------------- CH: Lackadaisical
lkc = {"CH001": "wa-na-ka", "CH002": "qa-si-re-u", "CH003": "du-pu2-re", "CH004": "i-je-re-u", "CH005": "ko-re-te",
       "CH011": "ri-no", "CH012": "e-ra-wo", "CH013": "ka-ko", "CH014": "si-to", "CH017": "ku-ru-so", "CH018": "a-ke-ro",
       "CH024": "me-to", "CH025": "me-ri", "CH026": "wi-no", "CH027": "tu-na-no", "CH029": "po-ti-ni-ja",
       "CH032": "de-de-ro", "CH035": "po-pu-re-ja", "CH036": "e-re-pa", "CH060": "ku-ro"}
claims.append({
    "id": "ch_lackadaisical2025",
    "script": "Cretan Hieroglyphic",
    "citation": "Lackadaisical Security Linguistics Division, 'Cretan Hieroglyphic Script Decipherment: Complete six-phase Bronze Age Aegean analysis' (2025; master lexicon 2026-05-04), GitHub Lackadaisical-Security/Cretan-Hieroglyphics-Decipherment, file cretan_hieroglyphs_MASTER_2026-05-04.json (field transliteration).",
    "url": "https://github.com/Lackadaisical-Security/Cretan-Hieroglyphics-Decipherment",
    "language": "Minoan (Linear-B-style administrative vocabulary)",
    "licence": "Ghost License v1.0 + Ancient Scripts Attribution License v1.0 (restrictive)",
    "numbering": "NOT CHIC: the repo's own semantic ids CH001-CH309 (e.g. CH001 'KING (head/profile motif)', CH042 'TIMBER', CH049 'WHEEL', CH301-309 fractions) do not match CHIC sign numbers (CHIC 042 = double axe, 049 = arrow); no concordance given. Keys are the repo's ids and must not be joined to CHIC keys.",
    "sign_values": lkc,
    "notes": "Whole-word logographic readings (Mycenaean Greek words such as wa-na-ka, ku-ro), not syllabic values; entries with '—' or numerals omitted (61 entries total, 20 with word readings). LLM-assisted, claims '99.9% confidence'. Source quality: repo, unreviewed (very low); unusable for CHIC-keyed tests without a concordance.",
})

for c in claims:
    assert set(c) == {"id", "script", "citation", "url", "language", "licence", "numbering", "sign_values", "notes"}
    path = os.path.join(outdir, c["id"] + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=1)
    print(c["id"], len(c["sign_values"]))
