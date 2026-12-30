"""An exact strict comparison and an optional test of the injected C++ offer."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import os
import subprocess
from tempfile import TemporaryDirectory

from combine import combine, HERE


def offer(z, t):
    return (-1 + t * F(7, 4)) / (1 + t) + z / 4


def example():
    a, b = F(19, 20), F(20, 19)
    u, v = F(2, 5), F(3, 5)
    assert offer(F(0), a) == F(3, 8) - F(11, 312)
    assert offer(F(0), b) == F(3, 8) + F(11, 312)
    assert offer(u, b) > offer(v, a)
    lo = max(offer(u, 1), offer(F(0), b))
    hi = min(offer(F(1), a), offer(v, 1))
    assert (lo, hi) == (F(19, 40), F(21, 40))
    print("Exact projected offer", lo, hi)


def injection():
    src = combine((HERE.parent / "2026-12-29-restart" / "cover.hpp").read_text())
    methods = src[src.index("    Int project(Wide"):src.index("    void one_pair(")]
    return r'''
#include <algorithm>
#include <cassert>
#include <utility>
#include <vector>
using namespace std;
using Int=long long;
using Wide=__int128;
const Int Q=Int(1)<<40, Z=Q;
constexpr int D=10,W=1,F=1,T=1,N=2;
struct Range { Int lo,hi; };
using Pieces=vector<Range>;
struct Arm {int i,cost;Range l,h,w;bool flip;};
struct {int donations=0,moves=0;} all;
void check(bool ok,const char*){assert(ok);}
Int down(Wide n,Int d){return (n-(n<0?d-1:0))/d;}
Int up(Wide n,Int d){return -down(-n,d);}
Int cut(int k){assert(k==0||k==-1);return k==0?Q:Q/2;}
int locate(Int a,Int w,Int t,bool){assert(w==t);return a<Q?-1:0;}
vector<pair<int,int>> bands(int id,int){assert(id==2||id==4);return id==2?vector<pair<int,int>>{{4,10}}:vector<pair<int,int>>{{0,6}};}
void erase_part(Pieces& need,Int l,Int r){
    assert(!need.empty()&&l==19*Q/4&&r==21*Q/4);
    need.clear();
}
struct Task {
    Range ratio;
''' + methods + r'''
};
int main(){
    Arm x{0,1,{-Q,-Q},{-3*Q/4,-3*Q/4},{Q/4,Q/4},false};
    Arm y{1,1,{7*Q/4,7*Q/4},{2*Q,2*Q},{Q/4,Q/4},false};
    Task t{{19*Q/20,(20*Q+18)/19}};
    Pieces need{{19*Q/4,21*Q/4}};
    t.offer(x,y,need);
    assert(need.empty()&&all.donations==1);
}
'''


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cpp", action="store_true")
    args = parser.parse_args()
    example()
    if args.cpp:
        with TemporaryDirectory() as folder:
            exe = Path(folder) / "test"
            src = exe.with_suffix(".cpp")
            src.write_text(injection())
            subprocess.check_call([os.environ.get("CXX", "c++"), "-std=c++17", "-O2",
                                   "-fsanitize=undefined", "-fno-sanitize-recover=all", src, "-o", exe])
            subprocess.check_call([exe])
            print("Tested the injected width and projection code with two sample bands")
