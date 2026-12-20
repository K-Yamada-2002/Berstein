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
    from projection import determinize, loop_discriminants, chart_data, components
    import periods
    import growth
    from size import reversal, U, R, Z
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


class GrowthTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f,_,cls.chart,cls.graph,_ = chart_data()
        edges,_ = determinize(cls.graph)
        main = components(edges)[0]
        cls.edges = [[main.index(j) if j>=0 else -1 for j in edges[i]] for i in main]

    def test_reversal_uses_preimages(self):
        self.assertEqual(reversal(self.edges,range(len(self.edges))),595)
        with self.assertRaises(AssertionError):
            reversal([[1,-1,-1],[-1,2,-1],[-1,-1,0]],range(3))

    def test_growth_proposals_cannot_certify_an_arbitrary_vector(self):
        bad = {i:(1,0,1,0) for i in self.graph}
        with self.assertRaises(AssertionError):
            growth.audit(self.graph,bad)
        vec,_ = periods.propose(periods.paths(self.edges))
        vec[0] = (1,0,1,0)
        with self.assertRaises(AssertionError):
            periods.audit(self.edges,vec)

    def test_actual_periodic_height_from_each_rotation(self):
        # Compute the discriminant separately at every position. For a
        # period matrix the squared height there is disc/b^2.
        for indices in ("", "0", "0110", "100010", "11100011"):
            loops = [(periods.FAST,periods.AUX)[int(k)] for k in indices]
            for side,cap in enumerate(periods.CAPS):
                arms = ["".join(row[t] for row in [periods.ENTRY,*loops,cap])
                        for t in (0,1)]
                period = "3"+arms[0]+arms[1][::-1]
                values = []
                for i in range(len(period)):
                    a,b,c,d = self.f.Mat(period[i:]+period[:i])
                    values.append(F((a+d)**2-4*(a*d-b*c),b*b))
                _,_,_,den = self.f.Mat(period[1:])
                self.assertEqual(values[0],F(41,10)**2+F(4 if side else -4,den**2))
                self.assertLess(max(values[1:]),F("4.099131")**2)

    def test_marker_pair_with_a_modified_tail(self):
        # A concrete P=S=empty two-marker word. Compute its heights from
        # both sides with arbitrary exterior tails beyond 90 extra 2s.
        bridge = U+Z+R*4
        tails = []
        for w in (bridge, U+Z[::-1]+R*4):
            todo = [(0,0,"")]
            while todo:
                i,n,v = todo.pop()
                if n==len(w):
                    tails.append(v+"111322"+"2"*90)
                    break
                for j,d,left in self.chart[i]:
                    if left:
                        if d==w[n]:
                            todo.append((j,n+1,v))
                    else:
                        todo.append((j,n,v+d))
        self.assertEqual(len(tails),2)
        t = tails[0][::-1]+"3"+bridge+"213"+tails[1]
        for i,d in enumerate(t):
            if d!="3":
                continue
            left,right = t[:i][::-1],t[i+1:]
            lo = 3+sum(self.f.edge_extreme(w,True) for w in (left,right))
            hi = 3+sum(self.f.edge_extreme(w,False) for w in (left,right))
            if i in (len(tails[0]),len(t)-len(tails[1])-1):
                self.assertTrue(F("4.099999")<lo<=hi<F(41,10))
            else:
                self.assertLess(hi,F("4.099131"))


if __name__=="__main__":
    unittest.main()
