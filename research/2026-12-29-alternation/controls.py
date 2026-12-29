"""Checks for orientation, indexing and damaged bridge proposals."""
from collections import Counter
import json
from scope import HERE, tails
from short import score, in_gap, verify
from bridges import compare, CORE, CYCLE


def corrupt(f, *args):
    try:
        f(*args)
    except AssertionError:
        return 1
    raise AssertionError("wrong word accepted")


def phases_by_heights(word):
    # Direct CF combinations with a prefix much longer than one period.
    square, central, i, multiplicity = score(word)
    assert multiplicity==1 and in_gap(central)
    for k,target in ((0,central),(i,square)):
        w = word[k:]+word[:k]
        both = w*12
        j = 6*len(w)
        x,y = tails(both[:j][::-1]),tails(both[j+1:])
        low,high = (int(w[0])+x[d]+y[d] for d in range(2))
        assert low**2<target<high**2
    return 2


def check():
    damaged = rechecks = 0
    periods = (HERE/"short.txt").read_text().split()
    for n,w in enumerate(periods,40):
        rechecks += phases_by_heights(w)
        damaged += corrupt(verify, n, "2"+w[1:], Counter())
    table = (HERE/"bridges.txt").read_text().split()
    for j,z in enumerate(table):
        for k in (0,1):
            for a in (0,len(z)//2,len(z)-1):
                w = z[:a]+("2" if z[a]=="1" else "1")+z[a+1:]
                damaged += corrupt(compare,k,w)
        for k in (0,1,3,7):
            w = CORE+CYCLE[0]*k+z+CYCLE[1][::-1]*k
            rechecks += phases_by_heights(w[8:]+w[:8])
    assert damaged==172 and rechecks==248
    return dict(rejected=damaged, direct_sites=rechecks)


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
