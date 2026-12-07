# Decipherment Claim Checker

Undeciphered scripts attract confident "decipherments" and few tests. **dcc** runs any proposed sign-value map through one fixed, pre-registered battery of statistical controls, calibrated on Linear B where the answer (Greek) is known. Each claim gets one of these verdicts: **PASS**, **FAIL**, **NONSPECIFIC** (unrelated languages do as well), **LANGUAGE-LIKE** (only the non-specific likeness check is positive), **INCONCLUSIVE** (the corpus is too small to tell), **UNREADABLE**, or **NOT TESTABLE** (the claim assigns whole words, not sounds).

- Site, leaderboard and in-browser demo: https://frostbyrne.github.io/decipherment-claim-checker/
- Install: `pip install git+https://github.com/Frostbyrne/decipherment-claim-checker`

```bash
dcc list
dcc check --corpus linear_a --map my_claim.json --lang Akkadian           # lexical test
dcc check --corpus proto_elamite --map desset.json --lang Elamite --mode lm  # language-model test
```

A claim file is `{"sign_values": {"AB08": "a", "A301": "na", ...}}`. Keys are the bundled corpus's sign IDs:
- Linear A: AB/A numbers.
- Cypro-Minoan: CM numbers (Olivier).
- Cretan Hieroglyphic: CH numbers (CHIC).
- Proto-Elamite: M numbers.

## What it tests

| test | what passes | why |
|---|---|---|
| lexical (≥4 syllables) | exact matches with the claimed language's lexicon beat that lexicon's own phonotactics (exact trigram null) at p < 0.05/(controls+1), **and** beat every control language | this is specific on Linear B: Greek z≈8, while all 20 unrelated lexicons stay at \|z\| ≤ 2.2 |
| value permutation | reported only; fitted claims beat it even when false | |
| power | P(detect \| claim true), from a Linear B/Greek-calibrated model with lexicon-size scaling (validated: 0.31 predicted vs 0.35 simulated) | a non-significant result means something only if power is high |
| LM: language-*likeness* | readings score higher under the claimed language's syllable model than under shuffled values | **Not language-specific.** On real Linear B text with its correct values, the Hebrew and Hungarian models beat the Greek one, so a significant result is labelled LANGUAGE-LIKE and never counts as support. A non-significant result is a FAIL when real text of that size, with 20% wrong values, would look language-like at least 80% of the time (calibrated in `data/lm_power.json`: 0.55–0.8 at 30 runs, 0.6–0.95 at 60–120, ≥ 0.85 from 250) |

The protocol's false-positive rate on unrelated control languages is 2 in 1,820 (Linear B calibration).

## Bundled data

| corpus | source | licence |
|---|---|---|
| Linear A | lineara.xyz (GORILA), with the AB21/22 fix of Tsirkas 2026 | CC0 derivative |
| Cypro-Minoan | Corazza et al. 2022 | CC BY-NC 4.0 |
| Cretan Hieroglyphic | CHIC via plasma-ai/kaphtor | CC BY 4.0 |
| Proto-Elamite | CDLI | CDLI terms |
| Linear B (calibration) | DĀMOS | CC BY-NC-SA 4.0 |

Lexicons: 21 languages from Wiktionary via kaikki.org (CC BY-SA 4.0); Elamite from CDLI; and two derived target lexicons (Mycenaean Greek from Linear B, and Linear A readings). Derived lexicons are never used as controls.

## Leaderboard (v0.2: 34 claims across 7 scripts)

`tools/build_leaderboard.py` runs every claim in `src/dcc/data/claims/`. To add a claim, open a pull request with a claim JSON giving citation, URL, claimed language(s) and sign values.

## Method papers (companion repos)

[Linear A](https://github.com/Frostbyrne/linear-a-tested) · [Proto-Elamite](https://github.com/Frostbyrne/proto-elamite-tested) · [Rongorongo](https://github.com/Frostbyrne/rongorongo-tested) · [Indus](https://github.com/Frostbyrne/indus-feasibility-seals) · [Cypro-Minoan](https://github.com/Frostbyrne/cypro-minoan-tested) · [Cretan Hieroglyphic](https://github.com/Frostbyrne/cretan-hieroglyphic-tested)

## Archived (Software Heritage)

| repository | SWHID |
|---|---|
| decipherment-claim-checker | swh:1:snp:1e1abf3a771e7bd1ee743c92d2e9666789196a79 |
| linear-a-tested | swh:1:snp:eee98c298127d8708537995fe483907d09f7f119 |
| proto-elamite-tested | swh:1:snp:a537d2e6b25201ec80c965a9872c317c6f757050 |
| rongorongo-tested | swh:1:snp:b16b236c183f519a4b53e683e1c2c65534ea328c |
| indus-feasibility-seals | swh:1:snp:586972faa07dd6d0e8983b8c4756de9212a02a51 |
| cypro-minoan-tested | swh:1:snp:89c4de6009178b6a73706fae245ef85915fc65e4 |
| cretan-hieroglyphic-tested | swh:1:snp:bd28828f385b736df16e37a4cdcf7c63faa512cd |

Built with AI assistance (Claude). Code MIT; data under the licences above.
