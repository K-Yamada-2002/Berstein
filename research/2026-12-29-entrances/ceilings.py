"""Background checks on the new pairs of entrance words."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
SHORT = HERE.parent/"2026-12-29-short-paths"
sys.path.insert(0,str(SHORT))
from shortest import bare, eight, evaluate
from reader import ADJ, MASKS


def interval(word):
    a,b = F(1,4),F(4,5)
    for d in reversed(word):
        a,b = 1/(int(d)+b),1/(int(d)+a)
    return a,b


def fixed(pairs):
    values = []
    for x,i,y,j in pairs:
        for w,v in ((x,y),(y,x)):
            for k,d in enumerate(w):
                if d=="3":
                    # The inward tail crosses the designated central digit.
                    values.append(3+interval(w[:k][::-1]+"3"+v)[1]+interval(w[k+1:])[1])
    return values
