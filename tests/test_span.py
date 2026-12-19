"""Entry chains and failure cases for the variable threshold proof."""
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

D = Path(__file__).resolve().parents[1] / "research" / "2026-12-20-width"
sys.path.insert(0, str(D))
from span import connect
sys.path.pop(0)


class Sample:
    chart = None

    @staticmethod
    def bands(l,r):
        yield F(l),F(r),dict(words=[l,r])


class EntrySequence(unittest.TestCase):
    def setUp(self):
        self.pairs = [["4.31","4.40100000000009"],["4.401","4.53"]]

    def test_directed_rounding(self):
        calls = []

        def observe(chart,pair,threshold,radius):
            calls.append(threshold)
            return 3,4

        log = connect(Sample(),self.pairs,F("4.32"),F("4.52"),24,observe)
        self.assertEqual(calls,[F("4.32"),F("4.401")])
        self.assertEqual(log["visits"],[6,8])
        self.assertEqual(F(log["last_bound"]),F("4.53"))

    def test_missing_or_nonadvancing(self):
        for first in ("4.41","4.40100000000001"):
            with self.assertRaises(AssertionError):
                connect(Sample(),self.pairs[:1]+[[first,"4.53"]],
                        F("4.32"),F("4.52"),24,lambda *args:(0,0))
        with self.assertRaises(AssertionError):
            connect(Sample(),self.pairs[:1],F("4.32"),F("4.52"),24,lambda *args:(0,0))

    def test_failed_noncentral_check_stops_chain(self):
        def reject(chart,pair,level,radius):
            if level > F("4.33"):
                raise ValueError("rival")
            return 1,1
        with self.assertRaisesRegex(ValueError,"rival"):
            connect(Sample(),self.pairs,F("4.32"),F("4.52"),24,reject)


if __name__ == "__main__":
    unittest.main()
