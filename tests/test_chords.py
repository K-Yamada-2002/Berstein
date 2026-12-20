"""Independent rational tests of moving knots and malformed-table rejection."""
from fractions import Fraction as F
from functools import lru_cache
import json
import lzma
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

R = Path(__file__).resolve().parents[1] / "research"
HERE = R / "2026-12-20-chords"
sys.path[:0] = [str(HERE),str(R / "2026-12-20-width"),str(R / "2026-12-20-sections")]
from chart import Chart, UNIT
from check import Chords
import identities
del sys.path[:3]

CXX = os.environ.get("CXX","c++")


class Coordinates(unittest.TestCase):
    def test_affine_identities(self):
        identities.physical()
        identities.normalized()
        identities.child()

    def test_literal_entry_endpoints(self):
        cfg = json.loads((HERE/"plum.json").read_text())
        c = Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"])
        text = lzma.decompress((HERE/"plum.txt.xz").read_bytes())
        bind = Chords(c,text.splitlines())
        lo,hi = F(cfg["lower"]), F(cfg["upper"])
        a,b = cfg["roots"][0]
        front, = bind.chain([[a,b]],lo,hi)
        self.assertEqual(front["cell"],17888)
        self.assertEqual(front["run"],[(1,1),(383,383)])
        self.assertEqual(list(bind.bands(a,b))[0][:2],list(bind.bands(b,a))[0][:2])


@unittest.skipUnless(shutil.which(CXX), "requires C++17")
class ChordMaps(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        path = Path(cls.tmp.name)
        cls.chart = Chart(("1313","3131","21312"),4,384,"2.61")
        cls.graph,cls.fixed = path/"chart",path/"table"
        cls.chart.write(cls.graph,1)
        cls.count = 2*cls.chart.n**2*cls.chart.width
        for name in ("verify","probe_maps"):
            subprocess.run([CXX,"-std=c++17",HERE/(name+".cpp"),"-o",path/name],check=True)
        cls.binary,cls.probe = path/"verify",path/"probe_maps"

    def test_parser_and_empty_cover(self):
        for row,rc in (("",2),("0 0 384 384",2),("1 2 3",1),("0 -1 1 2",1),
                       ("0 0 1 385",1),("1 1 4 5 foo",1)):
            self.fixed.write_text(row+"\n"*self.count)
            cp = subprocess.run([self.binary,self.graph,self.fixed,"2","4","2"],capture_output=True)
            self.assertEqual(cp.returncode,rc)
        for a,b in (("0","1"),("4","6"),("3","2"),("256","512")):
            cp = subprocess.run([self.binary,self.graph,self.fixed,a,b,"2"],capture_output=True)
            self.assertIn(b"bad settings",cp.stderr)

    def test_all_three_digit_maps(self):
        # Recover every allowed word by breadth-first enumeration. Evaluate
        # its knot by direct CF substitution through the raw tail coordinate.
        c = self.chart
        self.fixed.write_text("\n"*self.count)
        data = subprocess.check_output([self.probe,self.graph,self.fixed],text=True)

        def attach(w,x):
            for d in reversed(w):
                x = 1/(d+x)
            return x

        @lru_cache(None)
        def endpoints(i):
            values = []
            for low in (True,False):
                point = c.reps[i]
                tail = []
                for j in range(100):
                    order = (3,2,1) if low ^ bool(j%2) else (1,2,3)
                    d = next(k for k in order if not any(
                        "".join(map(str,point+tuple(tail)+(k,))).endswith(b) for b in c.bans))
                    tail.append(d)
                values.append(attach(tail,F(1,2)))
            return values

        def reference(i):
            return F(sum(c.shapes[i])//2,UNIT)

        words = {}
        for i in range(c.n):
            arm = [((),i)]
            for w,h in arm:
                if len(w)<3:
                    arm.extend((w+(d,),j) for d,j in enumerate(c.edges[h],1) if j>=0)
            words[i] = arm
        self.assertEqual(len(data.splitlines()),3*sum(map(len,words.values())))
        # Each 100-digit CF has error < 1/Fibonacci(101)^2. Even on
        # dividing by the shortest state hull this is below 10^-30.
        eps = F(1,10**30)
        for row in data.splitlines():
            i,index,_,h,k,t,a,b = map(int,row.split())
            word,state = words[i][index]
            self.assertEqual(h,state)
            l,u = endpoints(h)
            r = reference(h)
            e = F(k if len(word)%2==0 else c.grid-k,c.grid)
            v = (1-e)*l/(1+r*l)+e*u/(1+r*u)
            raw = attach(word,v/(1-r*v))
            l,u = endpoints(i)
            r = reference(i)
            x = (raw-l)*(1+r*u)/(u-l)/(1+r*raw)
            p = (2*UNIT+t)*x/(2*UNIT+t*(2*x-1))
            self.assertLessEqual(F(a,UNIT)-eps,p)
            self.assertLessEqual(p,F(b,UNIT)+eps)


if __name__ == "__main__":
    unittest.main()
