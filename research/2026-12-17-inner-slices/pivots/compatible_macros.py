"""Test whether a non-uniform balanced macro can be mixed with a short exit."""
from fractions import Fraction as F
from reflection_cycles import *

def eqs(A,B):
    a,b,c,d=A; e,f,g,h=B
    return [[a-e,c,-f,0],[b,d-e,0,-f],[-g,0,a-h,c],[0,-g,b,d-h]]

def solution(rows):
    t=[list(map(F,row)) for row in rows];rank=0; piv=[]
    for j in range(4):
        hit=next((i for i in range(rank,len(t)) if t[i][j]),None)
        if hit is None:continue
        t[rank],t[hit]=t[hit],t[rank]
        u=t[rank][j];t[rank]=[x/u for x in t[rank]]
        for i in range(len(t)):
            if i!=rank and t[i][j]:
                x=t[i][j];t[i]=[a-x*b for a,b in zip(t[i],t[rank])]
        piv.append(j);rank+=1
    basis=[]
    for j in set(range(4))-set(piv):
        v=[F(0)]*4;v[j]=1
        for i,p in enumerate(piv):v[p]=-t[i][j]
        basis.append(v)
    for j,x in enumerate(basis):
        for y in [x]+basis[j+1:]:
            z=add(x,y)
            if det(z):return z
    return None

def candidates(rows):
    out=[]
    for a in (0,1):
        for n in range(4):
            w,z=actual(rows,(a,),(n,))
            out.append((w,z,(a,),(n,)))
    for n in (2,3,4):
        for a in product((0,1),repeat=n):
            for b in product((0,1,2),repeat=n):
                w,z=actual(rows,a,b)
                if tr(mm(w))==tr(mm(z)):
                    out.append((w,z,a,b))
    return out

def main():
    result={}
    for name,rows in [('C21',P['C21'][1:]),('C12',P['C12'])]:
        w,z=actual(rows,(0,1,0),(0,0,1));A,B=mm(w),mm(z)
        good=[]
        for w,z,s,p in candidates(rows):
            C,D=mm(w),mm(z)
            if tr(mul(A,C))!=tr(mul(B,D)) or mul(A,C)==mul(C,A):continue
            X=solution(eqs(A,B)+eqs(C,D))
            if X is None:continue
            assert mul(X,A)==mul(B,X) and mul(X,C)==mul(D,X)
            good.append(dict(word=s,padding=p,Z=list(map(str,X))))
        good.sort(key=lambda x:(len(x['word']),sum(x['padding']),x['word'],x['padding']))
        result[name]=dict(compatible=len(good),first=good[:8])
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
