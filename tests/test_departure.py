"""Check the phase detection, costs and physical-side bookkeeping."""
from itertools import product
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

D=Path(__file__).resolve().parents[1]/"research"/"2026-12-20-width"
sys.path.insert(0,str(D))
from departure import cycle,run_bound
from chart import Chart,digits,cf_matrix,ratio_cuts
sys.path.pop(0)


class DepartureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cfg=json.loads((D/"hazel.json").read_text())
        cls.cfg=cfg
        cls.c=Chart(tuple(cfg["bans"]),cfg["width"],cfg["grid"],cfg["scale"],
                    split=tuple(cfg["split"]),group=cfg["group"])

    def test_literal_phases(self):
        ar=cycle(self.c,"1323")
        self.assertEqual(ar,{"17":3,"30":1,"32":3,"33":2,"36":3,"41":3})
        for rep in self.c.reps:
            for j in range(4):
                w=("1323"*5)[j:j+12]
                legal=rep+digits(w[:3])
                if any(b in "".join(map(str,legal)) for b in self.c.bans):
                    continue
                for k in range(3,12):
                    index=self.c.index[self.c.key(rep+digits(w[:k]))]
                    self.assertEqual(ar[str(index)],int(w[k]))
                    partial=self.c.partial[index]
                    if partial>=0:
                        self.assertEqual(str(partial) in ar,w[k]!="1")

    def test_continuant_dominance(self):
        def q(v):
            return cf_matrix(v)[2]
        for j in range(7):
            for w in product((1,2,3), repeat=j):
                self.assertLessEqual(q(w),q((3,)*j))
                for i in range(j+1):
                    prod=q(w[:i])*q(w[i:])
                    self.assertLessEqual(prod,q(w))
                    self.assertLessEqual(q(w),2*prod)

    def test_length_and_failure(self):
        class Cuts:
            cuts=ratio_cuts(419,1,"2.42")
        stats=dict(active=cycle(self.c,"1323"),rows=422352,atoms=76932800,weighted=0,
                   layers=[dict(layer=j,digits=min(j+3,8),missing=9-j,incomplete=9-j)
                           for j in range(1,10)])
        result=run_bound(self.c,Cuts,self.cfg,stats)
        self.assertEqual((result["turn_budget"],result["matched"],result["arm"]),(62,78,83))
        stats["layers"][-1]["missing"]=1
        with self.assertRaises(AssertionError):
            run_bound(self.c,Cuts,self.cfg,stats)

    def test_charged_lengths_and_prefix(self):
        class Cuts:
            cuts=ratio_cuts(419,1,"2.42")
        rec=json.loads((D/"departure.json").read_text())
        bound=run_bound(self.c,Cuts,self.cfg,rec["strategy"])
        self.assertEqual(bound,rec["bounds"])
        self.assertEqual((bound["matched"],bound["after_two"],bound["from_23"]),(44,43,44))
        size=rec["loss"]["common_prefix"]
        self.assertEqual(size,48)
        for prefix in ("11","1211"):
            a,b=1,0
            for d in (prefix+"2313"*20)[:size]:
                a,b=int(d)*a+b,a
            self.assertLess(4*32*(a+b)**2,10**rec["loss"]["epsilon_power"])

    def test_earned_and_unearned(self):
        source=r'''
#define main run_escape_checker
#include "escape.cpp"
#undef main
#include <cassert>
int main() {
    chosen=0; lower_end=true; weighted=true;
    table={{{1,12}}};
    complete={100,100};
    index_of[0]={0}; index_of[1]={1};
    earned.resize(4);
    for(int k=1;k<=3;k++) earned[k]={{{k,k+1}},{{k+5,k+6}}};
    Axis a{},b{};
    a.at_min=true; a.state=17; a.length=3; b.length=2;
    pass_number=3;
    assert(escape_row(0,-1,a,b).empty());
    pass_number=4;
    assert(escape_row(0,-1,a,b).front().a==1);
    assert(escape_row(0,0,a,b).front().a==6);
    a.at_min=false;
    assert(escape_row(0,0,a,b).front().b==12);
    chosen=1; lower_end=false; b.state=30; b.at_max=true;
    assert(escape_row(0,0,a,b).front().a==1);
    a.length=b.length=0;
    assert(escape_row(0,-1,a,b).front().a==8);
    complete[1]=3;
    assert(escape_row(0,-1,a,b).front().b==12);
    pass_number=1;
    assert(escape_row(0,-1,a,b).empty());
}'''
        with TemporaryDirectory() as tmp:
            program=Path(tmp)/"try"
            subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-I",str(D),
                            "-x","c++","-","-o",str(program)],input=source,text=True,check=True)
            subprocess.run([program],check=True)


if __name__=="__main__":
    unittest.main()
