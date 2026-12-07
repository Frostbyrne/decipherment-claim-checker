"""Fast regression tests for the Decipherment Claim Checker (python -m unittest discover tests)."""
import os, sys, json, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from dcc.spell import spell
from dcc.check import (load_corpus, corpora, lexicons, load_lexicon, clean_value, clean_map, read, lm_power,
                       check_lexical, CALIBRATION)


class TestSpelling(unittest.TestCase):
    def test_linear_b_conventions(self):
        # Ventris-Chadwick spellings of known Greek words
        self.assertEqual(spell('Phaistos'), 'pa-i-to')
        self.assertEqual(spell('khalkeus'), 'ka-ke-u')
        self.assertEqual(spell('basileus'), 'pa-si-re-u')
        self.assertEqual(spell('Knossos'), 'ko-no-so')

    def test_claimed_values_do_not_merge_across_signs(self):
        # regression for the 2026-12-07 correction (vowels merged across sign boundaries)
        from dcc.spell import respell_signs
        self.assertEqual(respell_signs(['ma', 'ri', 're', 'i']), 'ma-ri-re-i')
        self.assertEqual(respell_signs(['ka', 'ri', 'in', 'i']), 'ka-ri-i-ni')
        self.assertEqual(respell_signs(['a', 'a', 'na']), 'a-a-na')
        self.assertEqual(respell_signs(['pj', 'a', 'n', 'ta']), 'pa-ja-ta')


class TestData(unittest.TestCase):
    def test_corpora_load(self):
        for c in ['linear_a', 'cypro_minoan', 'cretan_hieroglyphic', 'proto_elamite', 'phaistos_disc', 'linear_b']:
            self.assertIn(c, corpora())
            d = load_corpus(c)
            self.assertGreater(len(d['inscriptions']), 1 if c == 'phaistos_disc' else 100)
        pd = load_corpus('phaistos_disc')
        self.assertEqual(sum(len(w) for i in pd['inscriptions'] for w in i['words']), 241)

    def test_lexicons(self):
        lx = lexicons()
        for l in ['AncientGreek', 'Akkadian', 'Hungarian', 'Luwian', 'Elamite', 'MycenaeanGreek_LinearB']:
            self.assertIn(l, lx)
        self.assertGreater(len(load_lexicon('AncientGreek')), 30000)

    def test_claims_are_valid_json(self):
        cdir = os.path.join(ROOT, 'src', 'dcc', 'data', 'claims')
        for f in os.listdir(cdir):
            c = json.load(open(os.path.join(cdir, f), encoding='utf-8'))
            for k in ['id', 'script', 'sign_values', 'languages']:
                self.assertIn(k, c, f)


class TestCleaning(unittest.TestCase):
    def test_clean_value(self):
        self.assertEqual(clean_value('pu?'), 'pu')
        self.assertEqual(clean_value('KURUNT; rú'), 'rú')
        self.assertIsNone(clean_value('VIR'))
        self.assertEqual(clean_map({'A': 'ka', 'B': 'MUL?'}), {'A': 'ka'})


class TestCalibration(unittest.TestCase):
    def test_lm_power_table(self):
        p = lm_power(250, 32000)
        self.assertIsNotNone(p); self.assertGreaterEqual(p, 0.8)
        self.assertLess(lm_power(30, 5000), lm_power(500, 5000) + 1e-9)

    def test_protocol_constants(self):
        self.assertAlmostEqual(CALIBRATION['excess_rate_full'], 0.020)


class TestVerdicts(unittest.TestCase):
    def test_revesz_inconclusive(self):
        c = json.load(open(os.path.join(ROOT, 'src', 'dcc', 'data', 'claims', 'revesz2017_linear_a_ugric.json'), encoding='utf-8'))
        r = check_lexical(load_corpus('linear_a'), c['sign_values'], 'Hungarian', controls=['Basque', 'Tamil'], nperm=10)
        self.assertEqual(r['K'], 0)
        self.assertEqual(r['verdict'], 'INCONCLUSIVE')


if __name__ == '__main__':
    unittest.main()
