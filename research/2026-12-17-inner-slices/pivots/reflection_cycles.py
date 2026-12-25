"""Synchronous exponents are not necessary for a reflection-symmetric macro."""
import json
from itertools import product
from coupled_returns import *

def actual(rows,letters,counts):
    w=''.join(rows[a]['stop'][0]+'1'*b for a,b in zip(letters,counts))
    z=''.join(rows[a]['stop'][1]+'1'*b for a,b in zip(letters,counts))
    assert context(w)==context(z)=='111'
    return w,z

def reversed_schedule(a,n):
    return tuple(reversed(a)),tuple(reversed(n[:-1]))+(n[-1],)

def cyclic_pairs(a,n):
    pairs=tuple(zip(a,n))
    return {pairs[j:]+pairs[:j] for j in range(len(pairs))}

def main():
    cases={}
    for name,rows in [('C21',P['C21'][1:]),('C12',P['C12'])]:
        ncases=nsym=nextra=0
        for k in (2,3,4,5):
            for letters in product((0,1),repeat=k):
                for pads in product((0,1,2),repeat=k):
                    rev,rs=reversed_schedule(letters,pads)
                    w,z=actual(rows,letters,pads)
                    wrev,_=actual(rows,rev,rs)
                    L,R=reverse_matrix(w),reverse_matrix(z)
                    assert tr(R)==tr(reverse_matrix(wrev)) and det(L)==det(R)
                    ncases+=1
                    if tuple(zip(rev,rs)) in cyclic_pairs(letters,pads):
                        assert tr(L)==tr(R)
                        nsym+=1
                    elif tr(L)==tr(R):nextra+=1
        choices=(((0,1,0),(0,0,1)),((1,0,1),(1,1,0)))
        macros=[]
        for ls,ps in choices:
            w,z=actual(rows,ls,ps)
            assert tr(mm(w))==tr(mm(z))
            macros.append((w,z,tr(mm(w)),det(mm(w))))
        a,b=macros[0][:2]; c,d=macros[1][:2]
        mismatch=tr(mm(a+c))-tr(mm(b+d))
        cases[name]=dict(checked=ncases,reflection_symmetric=nsym,
                         equal_without_reflection=nextra,macros=macros,mixed_trace_difference=mismatch)
    print(json.dumps(cases,indent=2))
if __name__=='__main__':main()
