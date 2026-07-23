import unittest

from scripts.score_cebraspe import normalize, score


class ScoreCebraspeTest(unittest.TestCase):
    def test_abin_penalty(self):
        result = score("CEEC", "C_EE", 1)
        self.assertEqual((result.correct, result.wrong, result.blank), (2, 1, 1))
        self.assertEqual(result.net_score, 1)

    def test_bacen_penalty_and_annulled_item(self):
        result = score("CE-C", "E___", 0.5)
        self.assertEqual(result.valid_items, 3)
        self.assertEqual(result.annulled, 1)
        self.assertEqual(result.net_score, -0.5)

    def test_normalization(self):
        self.assertEqual(normalize("c, e | _;c"), "CE_C")

    def test_length_mismatch(self):
        with self.assertRaises(ValueError):
            score("CE", "C", 1)

    def test_invalid_symbol(self):
        with self.assertRaises(ValueError):
            score("CX", "CE", 1)


if __name__ == "__main__":
    unittest.main()
