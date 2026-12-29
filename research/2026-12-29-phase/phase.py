"""Data and convergents for the large-gap cutoff profiles."""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
import sys

if not __debug__:
    raise SystemExit("enable assertions")

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-largest"
for name,digest in [
    ("order.py","4a79acb287c2885c26622173d10a1124f06ea63fa44225ef38ef00641ddf36fe"),
    ("ends.py","837acdeb2dc598d41b820a6432560090a95d00d7d3aaa65a7cffa74a7874c6f5"),
    ("largest.py","987d191b353ae34b98390dc33c1cb66d15bbb33483e3593e021fdd4f64a4f0a1"),
    ("order.json","86a52e1804674d5adf39f3fa8966143ac3c250873e0339d6f2bd63683d8be02d"),
]:
    assert sha256((BASE/name).read_bytes()).hexdigest()==digest

sys.path.insert(0,str(BASE))
import order
from largest import matrix, tails
from ends import bracket

CORE = "313121313111"
MARKS = (0,2,6)
A,B = F("4.52103"),F("4.52174")
PERIODIC = "1L"


def gap(i):
    if i==1:
        return order.LEFT,order.RIGHT
    return tuple((row[:2],row[2:]) for row in order.ADDITIONAL[i][2:])


def cases():
    for i in range(1,5):
        left,right = gap(i)
        a0,a1 = bracket(left)
        b0,b1 = bracket(right)
        assert A<a0<a1<b0<b1<B
        assert b0-a1>F(1,100000)
        yield f"{i}L",1,left,a0,(a1+b1)/2
        yield f"{i}R",-1,right,(a0+b0)/2,b1


def phase(arm,k):
    head,word = arm
    j = (CORE*2).index(word)
    assert len(word)==12 and j<12
    return (j+k-len(head))%12


def initial(label,arm):
    if label==PERIODIC:
        return {order.LEFT[0]:5,order.LEFT[1]:1}[arm]
    k = len(arm[0])
    while phase(arm,k) not in MARKS:
        k += 1
    return k


def digits(arm,k):
    return (arm[0]+arm[1]*(k//len(arm[1])+1))[:k]


def convergent(arm,k):
    _,p,_,q = matrix(digits(arm,k))
    return p,q


def next_mark(arm,k):
    return k+{0:2,2:4,6:6}[phase(arm,k)]
