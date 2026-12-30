import sys, json, time, bisect
from pathlib import Path
from fractions import Fraction as F
root=Path('../reserved/research').resolve()
sys.path.insert(0,str(root/'2026-12-29-paths'))
from reader import best, G, ADJ, old
from eight import build
from collections import defaultdict
from math import floor,ceil
Q=1<<58

def matrices(p):
    a,b,c,d=1,0,0,1
    for z in map(int,p): a,b,c,d=b,a+b*z,d,c+d*z
    return a,b,c,d

def apply(P,t):
    a,b,c,d=P
    return (a*t+b)/(c*t+d)

def enclosure(w):
    # alternating-digit greedy tail with 90-digit prefix, appended [0,1]
    x,y=w
    p=(x+y*100)[:90]; M=matrices(p)
    a,b=apply(M,F(0)),apply(M,F(1));return min(a,b),max(a,b)

def hulls(out, live):
    # best() chooses lex alternating max, min uses initial reversed parity
    def extreme(s,par):
        seen={}; w='';i=s
        while (i,par) not in seen:
            seen[i,par]=len(w)
            d,j=(min if par==0 else max)(out[i]);w+=d;i=j;par^=1
        t=seen[i,par];return enclosure((w[:t],w[t:]))
    return {s:(extreme(s,1)[0],extreme(s,0)[1]) for s in live}

def arm(out,h,s,p,n):
    A=[(s,matrices(p))]
    for _ in range(n):
        A=[(j,(b,a+b*int(z),d,c+d*int(z))) for i,(a,b,c,d) in A for z,j in out[i]]
    ints=[]
    for s,(a,b,c,d) in A:
        v,w=h[s]; z=[]
        for t in (v,w):
            x,y=t.numerator,t.denominator; z.append(((a*x+b*y)*Q,c*x+d*y))
        low=min(x//y for x,y in z);high=max(-(-x//y) for x,y in z);ints.append((low,high))
    return sorted(ints)

def scan(A,B,lo,hi):
    # for every A and B meeting requested interval, stream sorted sums via heap.
    import heapq
    bs=[b[0] for b in B]; be=[b[1] for b in B]
    assert bs==sorted(bs) and be==sorted(be), 'same order needed'
    seq=[]
    for k,(a,b) in enumerate(A):
        j=bisect.bisect_left(be,lo-b)
        if j<len(B) and a+bs[j]<=hi: seq.append((a+bs[j],k,j))
    heapq.heapify(seq);cur=lo;gaps=[]; pairs=0
    while seq:
        l,k,j=heapq.heappop(seq);a,b=A[k];pairs+=1
        if l>cur:gaps.append((cur,l));cur=l
        j=max(j,bisect.bisect_right(bs,cur-a)-1)
        r=b+be[j]
        cur=max(cur,r)
        if cur>=hi: break
        j+=1
        if j<len(B) and a+bs[j]<=hi:heapq.heappush(seq,(a+bs[j],k,j))
    if cur<hi:gaps.append((cur,hi))
    return {'pairs':pairs,'gaps':len(gaps),'largest':sorted(gaps,key=lambda p:p[1]-p[0],reverse=True)[:10],'max_width':max((b-a for a,b in gaps),default=0)}

if __name__=='__main__':
    words=((17,'11312112'),(21,'21311231'))
    states,E,live=build(words); out=defaultdict(list)
    for i,d,j in E:out[i].append((str(d),j))
    h=hulls(out,live)
    for n in map(int,sys.argv[1:] or [6,7,8]):
        start=time.monotonic(); A=arm(out,h,1,'111111',n);B=arm(out,h,32,'1231',n)
        lo=floor(F('1.311068411675008714521')*Q);hi=ceil(F('1.311350055452570359')*Q)
        r=scan(A,B,lo,hi)
        print(json.dumps(dict(n=n,A=len(A),B=len(B),min_sum=A[0][0]+B[0][0],max_sum=A[-1][1]+B[-1][1],**r,wall=time.monotonic()-start)),flush=True)
