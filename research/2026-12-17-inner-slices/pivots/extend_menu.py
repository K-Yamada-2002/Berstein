"""Find extra exact conjugate return pairs in the fixed-padding charts."""
import json
from argparse import ArgumentParser
from functools import lru_cache
from itertools import product
from fractions import Fraction as F
from coupled_returns import *

@lru_cache(200000)
def decode(M):
    if M==I:return ''
    a,b,c,d=M
    if any(x<0 for x in M) or b==0:return None
    for k in (1,2,3):
        N=(c-k*a,d-k*b,a,b)
        if min(N)<0 or sum(N)>=sum(M):continue
        w=decode(N)
        if w is not None:return str(k)+w
    return None

def search(name,rows,idepth):
    A,B=matpair(rows[0],0);C,E=matpair(rows[1],0)
    T=mm('1'*8); Z=mul(adj(T),conjugator(A,C))
    Zi=adj(Z); D=det(Z)
    left,right=('2','1') if name=='C21' else ('1','2')
    next=[(left,mm(left))];results=[];counts=[]
    for depth in range(1,idepth+1):
        check=integral=fit=0; ch=[]
        for w,M in next:
            if depth<idepth:
                for v in opts(w):ch.append((v,mul(M,mm(v[-1]))))
            if context(w)!='111':continue
            check+=1
            prod=mul(mul(Z,M),Zi)
            if any(x%D for x in prod):continue
            integral+=1
            N=tuple(x//D for x in prod)
            p=decode(N)
            if p is None or not p.startswith(right) or context(p)!='111':continue
            assert mm(p)==N and mul(Z,M)==mul(N,Z)
            fit+=1
            results.append((w,p))
        counts.append((depth,len(next),check,integral,fit))
        next=ch
    return dict(chart=name,rows=counts,examples=results)

if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--depth',type=int,default=12);a=p.parse_args()
    for name,rows in [('C21',P['C21'][1:]),('C12',P['C12'])]:
        result=search(name,rows,a.depth)
        print(json.dumps(result),flush=True)
