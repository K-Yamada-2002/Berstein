"""Free backgrounds for prescribed left and right limsups."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]/"research"
sys.path.insert(0,str(ROOT/"2026-12-20-levels"))
from levels import BOUNDS,HERE,check,graph,words
sys.path.pop(0)
sys.path.insert(0,str(ROOT/"2026-12-20-fiber"))
from transfer import UNIT,power,verify
sys.path.pop(0)


class LevelTests(unittest.TestCase):
    def test_exponents_above_one(self):
        for h in (3,5,7):
            for a,b in ((3,2),(13,10),(19,10)):
                l,r=power(h,F(a,b))
                val=UNIT**b*F(2,h)**a
                self.assertLessEqual(l**b,val)
                self.assertLessEqual(val,r**b)

    def test_return_and_sign(self):
        stored=json.loads((HERE/"levels.json").read_text())
        for name in BOUNDS:
            self.assertEqual(check(name),stored[name])
            edges,hub=graph(words(name))
            self.assertEqual(edges[hub][1],hub)
            vec=[list(map(int,row.split())) for row in (HERE/(name+".poly")).read_text().splitlines()]
            with self.assertRaises(AssertionError):
                verify(edges,vec,F(BOUNDS[name]),False)
            for reverse in (True,False):
                reached={hub}
                for _ in range(len(edges)):
                    for i,row in enumerate(edges):
                        for j in row:
                            a,b=(j,i) if reverse else (i,j)
                            if j>=0 and a in reached:
                                reached.add(b)
                self.assertEqual(reached,set(range(len(edges))))


if __name__=="__main__":
    unittest.main()
