"""Independent finite checks for the periodic-background calculations."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parents[1] / "research" / "2026-12-20-width"
sys.path.insert(0, str(HERE))
from edge_gaps import Cut, contraction, gaps, groups
from maxima import Language, candidates, digits, maximum, periodic_word
sys.path.pop(0)


def direct(word):
    x = F(0)
    for d in reversed(word):
        x = 1/(d+x)
    return x


class BackgroundTests(unittest.TestCase):
    def test_record_and_periods(self):
        data = json.loads((HERE / "maxima.json").read_text())
        for tag, bound, bans in candidates():
            self.assertEqual(data[tag], dict(bound=bound,bans=bans,**maximum(bans)))
        self.assertEqual([k for k,t in data.items() if t["periodic"]], ["cp26","cp29"])
        self.assertEqual(data["cp26"]["algebraic"], [0,3,2,1])
        self.assertEqual(data["cp33"]["algebraic"], [609,-31,26,110])

    def test_greedy_windows_against_literal_words(self):
        for bans in [["131"], ["1313","3131","2131","1312"]]:
            result = maximum(bans)
            top = F(result["upper"])
            m = max(map(len,bans))-1

            def exact_extension(w):
                t = w
                for k in range(100):
                    t += next(d for d in ("321" if len(t)%2 else "123")
                              if not any((t+d).endswith(b) for b in bans))
                return direct(digits(t))

            arms = {"".join(s) for s in product("123", repeat=m)}
            vals = {w:exact_extension(w) for w in arms}
            candidate = max(3+vals[u]+vals[v] for u in arms for v in arms
                            if not any(b in u[::-1]+"3"+v for b in bans))
            self.assertLess(top-F(1,10**24),candidate)
            self.assertLess(candidate,top)
            self.assertTrue(result["periodic"])
        self.assertIsNone(periodic_word(["111","111"],["11","11"]))

    def test_limit_against_continuants(self):
        # Directly compare differences of two very long continued fractions.
        for tag,bans in groups():
            if tag not in ("cp21","cp34","hazel","kf","mix"):
                continue
            lg = Language([1,2,3],map(digits,bans))
            peak = maximum(bans)
            for u,w in zip(peak["stems"],peak["period"]):
                for offset in range(len(w)):
                    c = Cut(lg,u,w,offset)
                    if len(c.options)<2:
                        continue
                    t = digits(w[offset:]+w[:offset])
                    cut = c.u+t*9
                    b = c.options[1]
                    x = cut+(b,)
                    v = lg.extremal_tail(lg.scan(x),bool(len(x)%2)).digits(140)
                    diff = direct(cut+t*70)-direct(x+v)
                    self.assertGreater(diff,0)
                    lo,hi = contraction(c.trace)
                    _,limit = c.scalar()
                    self.assertLess(abs(diff/lo**9/limit-1), F(1,10**15))
                    self.assertLess(abs(diff/hi**9/limit-1), F(1,10**15))

    def test_three_gap_cases(self):
        data = json.loads((HERE/"edge-gaps.json").read_text())
        self.assertEqual(len(data),49)
        for key,bans in groups():
            if key not in ("cp21","cp34","nine"):
                continue
            peak = dict(bans=bans,**maximum(bans))
            self.assertEqual(data[key],dict(maximum=peak["upper"],**gaps(peak)))
        self.assertEqual(data["cp21"]["mode"],"union")
        self.assertEqual(data["cp34"]["mode"],"dense")
        self.assertEqual(data["nine"]["mode"],"single")
        self.assertGreater(min(F(x["relative_lower"]) for x in data.values()),F(1,500))


if __name__ == "__main__":
    unittest.main()
