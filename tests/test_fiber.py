"""Checks for the one-sided 4.1 witness graphs and transfer inequalities."""
from fractions import Fraction as F
import importlib.util
from itertools import product
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parents[1] / "research" / "2026-12-20-fiber"
sys.path.insert(0,str(HERE))
try:
    spec = importlib.util.spec_from_file_location("witness_41",HERE/"check.py")
    witness = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(witness)
    from projection import determinize, loop_discriminants
    from transfer import UNIT, expansion, power
finally:
    sys.path.pop(0)


class FiberTests(unittest.TestCase):
    def test_positive_base_and_binomial_enclosures(self):
        for h in (3,5,7):
            for p,q in ((1,2),(2,7),(4,9)):
                a,b = power(h,F(p,q))
                expected = UNIT**q*F(2,h)**p
                self.assertLess(a**q,expected)
                self.assertLess(expected,b**q)
            for j,(terms,tail) in enumerate(expansion(h,F(1,2),7)):
                self.assertGreater(tail,0)
                squared = UNIT**2*F(2,h)*F(-4,h)**(2*j)
                for n,(l,r) in enumerate(terms):
                    if j%2:
                        l,r = -r,-l
                    self.assertLessEqual(max(0,l)**2,squared)
                    self.assertLessEqual(squared,r*r)
                    squared *= F(2*j+2*n+1,2*h*(n+1))**2

    def test_denominator_identity(self):
        for n in range(1,6):
            for digits in product((1,2,3),repeat=n):
                z = F(1,2)
                a,b,c,d = 1,0,0,1
                deriv = 1
                for e in digits:
                    a,b,c,d = b,a+b*e,d,c+d*e
                    z = 1/(z+e)
                    deriv *= z*z
                self.assertEqual(deriv,1/(b*F(1,2)+d)**2)
                self.assertTrue(F(1,4*d*d)<=deriv<=F(1,d*d))

    def test_projection_right_epsilon(self):
        edges,stats = determinize({0:[(1,"2",False),(2,"1",True)],
                                   1:[(0,"3",True)],2:[(2,"1",True)]})
        self.assertEqual(len(edges),3)
        self.assertEqual(stats["max_size"],2)
        self.assertEqual(edges[0],(2,-1,0))
        self.assertEqual(edges[2],(2,-1,-1))

    def test_missing_loop_rejected(self):
        with self.assertRaises(AssertionError):
            loop_discriminants([[-1,-1,-1]])

    def test_wrong_bound_and_altered_vector(self):
        graph,_ = witness.binary()
        vec = witness.read_vector("bin4")
        with self.assertRaises(AssertionError):
            witness.verify(graph,vec,F(1,5),True)
        with self.assertRaises(AssertionError):
            witness.verify(graph,vec,F(1,10),False)
        vec[0][0] = 0
        with self.assertRaises(AssertionError):
            witness.verify(graph,vec,F(witness.BOUNDS["bin4"][0]),True)

    def test_binary_lower_and_upper(self):
        receipt = witness.check("bin4")
        self.assertEqual(receipt["states"],13)
        for key in ("upper","lower"):
            self.assertGreater(receipt[key]["minimum_margin_times_10_22"],0)


if __name__=="__main__":
    unittest.main()
