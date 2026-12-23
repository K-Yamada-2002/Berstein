"""Adaptive past memory: remember enough last digits to bound the shape hull.

The memory is the shortest suffix with CF image of [0,1] of width <= epsilon.
If a prefix is short, retain it all. After a digit the old retained suffix plus
that digit is long enough, since x -> 1/(d+x) is 1-Lipschitz on [0,1].
Transitions therefore depend only on DFA state and remembered suffix.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from blend import A,B
from chart import Chart, digits,shape_image
import chart_pair
from language import cf_outer
import sys

@lru_cache(None)
def short(w,eps):
    for k in range(1,len(w)+1):
        a,b=cf_outer(reversed(w[-k:]))
        if b-a<=eps:return w[-k:]
    return w

class Adaptive(Chart):
    eps=F(1,20)
    def key(self,w):
        p=self.lg.scan(w)
        if p is None:return None
        return self.labels[p],short(w,self.eps)

class Separated(Adaptive):
    def add_partial_states(self,group):
        # Retain the exact parent's shape rather than merging restrictions
        # across physically disconnected suffix cylinders.
        assert group in ("12","23")
        partial=[-1]*len(self.edges)
        first,last=digits(group)
        for i in range(self.n):
            row0=self.edges[i]
            if min(row0)<0:continue
            row=tuple(t if first<=d<=last else -1 for d,t in enumerate(row0,1))
            j=len(self.edges)
            self.edges.append(row)
            self.shapes.append(self.shapes[i])
            low=shape_image(self.ends[row[last-1]][2:],last)
            high=shape_image(self.ends[row[first-1]][:2],first)
            assert low[1]<high[0]
            self.ends.append(low+high)
            partial.append(-1)
            partial[i]=j
            for d,t in enumerate(row,1):
                if t>=0:
                    lo,hi=shape_image(self.shapes[i],d)
                    assert self.shapes[t][0]<=lo<hi<=self.shapes[t][1]
        return partial
def audit(c):
    for w,key_i in zip(c.reps,range(len(c.reps))):
        word=short(w,c.eps)
        lo,hi=cf_outer(reversed(word))
        assert hi-lo<=c.eps
        a,b=c.shapes[key_i]
        # Graph invariance rounding is widened by <=1e-9.
        assert lo-F(1,10**9)<=F(a,chart_pair.UNIT)<F(b,chart_pair.UNIT)<=hi+F(1,10**9)
        for d,t in enumerate(c.edges[key_i],1):
            if t<0:continue
            assert short(w+(d,),c.eps)==short(word+(d,),c.eps)
    return len(c.reps),c.n,max(F(b-a,chart_pair.UNIT) for a,b in c.shapes)

def main():
    for e in ('0.12','0.09','0.07','0.05','0.035','0.025','0.02','0.0125'):
        for C in (Adaptive,Separated):
            C.eps=F(e)
            a=C(tuple(A),8,48,'1.57',memory=1,group='23+12')
            b=C(tuple(B),8,48,'1.57',memory=1,group='23+12')
            print(C.__name__,e,audit(a),audit(b))
    if len(sys.argv)>1:
        out,w,D,s,T,eps,g,mode=sys.argv[1:]
        C=Separated if mode=='s' else Adaptive
        C.eps=F(eps); chart_pair.Chart=C
        chart_pair.write(out,A,B,int(w),int(D),s,int(T),1,g)
if __name__=='__main__': main()
