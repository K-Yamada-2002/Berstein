"""Alternate exact upper bound on a normalized interval. Degree ten."""
from math import ceil
from operator_cf import S, R, setup
from subprocess import Popen, PIPE

UNIT=1<<51


def matrices(s):
    for mat in setup(s,10)[0]:
        for k,(a,err,tail) in enumerate(mat):
            coef=[round(v*UNIT*R**(j-k)/S) for j,v in enumerate(a)]
            cost=len(a)+ceil(UNIT*(2*err+tail)*R**(-k)/S)
            assert max(map(abs,coef+[cost]))<=UNIT
            yield " ".join(map(str,coef+[cost]))+"\n"


class Server:
    def __init__(self,exe,s):
        self.s=s
        self.mats="".join(matrices(s))
        self.p=Popen([exe],stdin=PIPE,stdout=PIPE,text=True)
        self.p.stdin.write(self.mats)

    def query(self,g,s):
        assert self.s==s and 0<len(g)<=1000 and all(len(r)==5 for r in g)
        self.p.stdin.write(str(len(g))+" "+" ".join(str(x) for r in g for x in r)+"\n")
        self.p.stdin.flush()
        out=self.p.stdout.readline()
        assert out in ("1\n","0\n")
        return out=="1\n"

    def finish(self):
        self.p.stdin.write("0\n")
        self.p.stdin.close()
        assert not self.p.stdout.read()
        assert self.p.wait()==0
        self.p.stdout.close()
