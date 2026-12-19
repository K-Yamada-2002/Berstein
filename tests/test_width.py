"""Small checks independent of the full width-table replay."""
from fractions import Fraction as F
from itertools import product
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parents[1] / "research" / "2026-12-20-width"
sys.path.insert(0, str(HERE))
from chart import Chart, UNIT, digits, ratio_cuts
from verify import Binding, background, periodic, periods


def examples():
    for name in json.loads((HERE / "verification.json").read_text()):
        cfg = json.loads((HERE / (name + ".json")).read_text())
        yield cfg, Chart(tuple(cfg["bans"]), cfg["width"], cfg["grid"],
                         cfg["scale"], split=tuple(cfg.get("split", ())))


class WidthTest(unittest.TestCase):
    def test_suffixes_without_automaton(self):
        # Use literal forbidden substrings and shift the whole history.
        for cfg, c in examples():
            span = max(c.memory, max(map(len, c.bans))-1,
                       max((len(t)+1 for t in c.split), default=0))
            histories = {}
            for word in product("123", repeat=span):
                w = "".join(word)
                if not any(b in w for b in c.bans):
                    histories[w] = c.index.get(c.key(digits(w)))
            self.assertEqual(set(histories.values()) - {None}, set(range(c.n)))
            for w, i in histories.items():
                if i is None:
                    continue
                for d, t in zip("123", c.edges[i]):
                    if any(b in w+d for b in c.bans):
                        self.assertEqual(t, -1)
                    else:
                        self.assertEqual(t, histories[w[1:]+d])

    def test_axis_extrema(self):
        # Evaluate CF endpoints by successive reciprocals. Use only the raw
        # suffix and alternate chosen digits, independent of the quotient.
        for cfg, c in examples():
            for rep, bounds in zip(c.reps, c.ends):
                w = "".join(map(str, rep))
                for lo, hi, reverse in [(bounds[0], bounds[1], 1), (bounds[2], bounds[3], 0)]:
                    t = ""
                    for k in range(70):
                        choices = "321" if reverse ^ (k % 2) else "123"
                        t += next(d for d in choices if not any((w+t+d).endswith(b) for b in c.bans))
                    x, y = F(0), F(1)
                    for d in map(int, t[::-1]):
                        x, y = 1/(d+y), 1/(d+x)
                    self.assertLessEqual(lo, x*UNIT)
                    self.assertLessEqual(y*UNIT, hi)
                    self.assertLessEqual(hi-lo, 2)

    def test_period_and_reversed_entry(self):
        for cfg, c in examples():
            arms = periodic(c, cfg)
            for pair in cfg["roots"]:
                for w in pair:
                    self.assertTrue(all(w[::-1] not in arm for arm in arms))

    def test_mixed_periods(self):
        data = dict(period=["1323", "1113"], stems=["11231323", "121113"],
                    algebraic=[1041, -28, 10, -13, 165, 182])
        self.assertEqual(background(data), data["algebraic"])
        self.assertEqual(periods({"period": "1323"}), ["1323", "1323"])
        for cycles in (["1323"], ["1323", "111"], ["1323", "1214"]):
            with self.assertRaises(AssertionError):
                periods({"period": cycles})
        for wrong in ([1041, -28, 10, -14, 165, 182], [1041, -28, 10, -13, 10, 182]):
            with self.assertRaises(AssertionError):
                background(dict(data, algebraic=wrong))

    def test_entry_rejects_false_claim(self):
        c = Chart(("131",), 3, 8, "2.765")
        bind = Binding(c, [b""]*(c.n*c.n*2*c.width))
        with self.assertRaises(AssertionError):
            bind.side("1131311")
        with self.assertRaises(AssertionError):
            bind.chain([("11111","1211")], F("4.34"), F("4.35"))

    def test_reciprocal_bins(self):
        for cfg, c in examples():
            t = cfg["ratio_parts"]
            knots = ratio_cuts(c.width, t, c.scale)
            self.assertEqual(knots[::t], ratio_cuts(c.width, 1, c.scale))
            pos = [F(UNIT,k) for k in reversed(knots)]
            self.assertEqual(pos[0], 1)
            self.assertTrue(all(x < y for x, y in zip(pos, pos[1:])))

    def test_conditional_rows(self):
        c = Chart(("131",), 3, 8, "2.765")
        bind = Binding(c, [b"1 1 0 3 3 1 1 6 4 1 4 8"]*(c.n*c.n*2*c.width),4)
        def read(l,h):
            return bind.cell(0,0,0,0,F(bind.cuts[l],UNIT),F(bind.cuts[h],UNIT))
        self.assertEqual(read(0,1), (0,[-3,0,1],[(0,3)]))
        self.assertEqual(read(1,3), (0,[-3,1,3],[(1,6)]))
        self.assertEqual(read(3,4), (0,[-3,3,4],[(4,8)]))
        with self.assertRaises(AssertionError):
            read(0,2)
        with self.assertRaises(AssertionError):
            read(2,4)


@unittest.skipUnless(shutil.which(os.environ.get("CXX", "c++")), "requires C++17")
class RejectWidthTable(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        path = Path(cls.tmp.name)
        cls.graph, cls.fixed, cls.binary = path/"chart", path/"rows", path/"check"
        c = Chart(("131",), 3, 8, "2.765")
        c.write(cls.graph, 2)
        cls.count = 2*c.n*c.n*c.width
        subprocess.run([os.environ.get("CXX","c++"), "-std=c++17",
                        HERE/"verify.cpp", "-o", cls.binary], check=True)

    def check_bad(self, row, status, message):
        self.fixed.write_text(row + "\n"*self.count)
        result = subprocess.run([self.binary,self.graph,self.fixed,"1","2"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, status)
        self.assertIn(message, result.stderr + result.stdout)

    def test_bad_run(self):
        for row in ("3", "0 9", "0 3 2 4", "4 4", "-1 7", "0 2 foo"):
            self.check_bad(row, 1, "bad mask run")

    def test_empty_table(self):
        self.check_bad("", 2, '"cells":0')

    def test_uncovered_cell(self):
        self.check_bad("0 8", 2, "unproved 0")

    def test_incomplete_or_malformed_partition(self):
        for bad in ("1 0", "0 0 2 0", "3 0", "1 1 1 3 1 1 2 6", "2 0 7", "2 1 2"):
            self.fixed.write_text(bad+"\n"+"2 0\n"*(self.count-1))
            result = subprocess.run([self.binary,self.graph,self.fixed,"1","2","2"],
                                    capture_output=True)
            self.assertEqual(result.returncode,1)
        self.fixed.write_text("1 1 0 8 2 0\n"+"2 0\n"*(self.count-1))
        result = subprocess.run([self.binary,self.graph,self.fixed,"1","2","2"],
                                capture_output=True)
        self.assertEqual(result.returncode,2)
        self.assertIn(b"unproved 0",result.stderr)


if __name__ == "__main__":
    unittest.main()
