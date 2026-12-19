"""Small independent checks on the finite inputs to the renewal argument."""
from fractions import Fraction as F
import importlib.util
from itertools import product
from pathlib import Path
import unittest


HERE = Path(__file__).resolve().parents[1] / "research" / "2026-12-20-rational-windows"
spec = importlib.util.spec_from_file_location("renewal", HERE / "check.py")
renewal = importlib.util.module_from_spec(spec)
spec.loader.exec_module(renewal)


class RenewalTests(unittest.TestCase):
    def test_commuting_powers_rejected(self):
        with self.assertRaises(AssertionError):
            renewal.nonlinearity_test("12","1212")
        self.assertEqual(renewal.nonlinearity_test("11","22"),4)

    def test_wrong_pairing_rejected(self):
        args = (F(41,10),"12","21",("12221","1221122"))
        stem = "12"+"12221"*6
        self.assertGreater(renewal.family(*args,("22112","2212211"),stem)[0],0)
        with self.assertRaises(AssertionError):
            renewal.family(*args,("2212211","22112"),stem)

    def test_binary_pressure(self):
        # For F_i F_j the bottom row is (i,1+ij).
        s = sum(1/(1+i*j+i*F(3,4)) for i,j in product((1,2),repeat=2))
        self.assertGreater(s,1)
        self.assertEqual(str(s),renewal.binary_system()["lower_sum"])

    def test_ratio_distortion_bound(self):
        a,b = renewal.J
        self.assertLess(((1+b)/(1+a))**2/(2+a)**2,F(1,2))
        for n in range(1,5):
            for letters in product("123",repeat=n):
                word = "".join(letters)
                p,q,c,d = renewal.matrix(word)
                self.assertTrue(0<c<=d)
                x,y = renewal.hull(word)
                self.assertEqual(y-x,(b-a)/((c*a+d)*(c*b+d)))
                self.assertEqual(abs(p*d-q*c),1)
                self.assertLessEqual(y-x,F(1,2**(n-1)))


if __name__=="__main__":
    unittest.main()
