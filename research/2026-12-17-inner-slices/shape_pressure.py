"""Measure finite multiplicity and find outer holes in a single tangent entry."""
from fractions import Fraction as F
from sys import argv
import json
import entry_global as t

def scan(root,L,U,depth,budget):
    L=L*t.S//1; U=-(-U*t.S//1)
    todo=[root]; spans=[]; count=0
    while todo:
        x,y=todo.pop(); count+=1
        if count>budget: return dict(status='cap',visits=count)
        a,b=t.side(0,x); c,d=t.side(1,y)
        if b+d<L or a+c>U: continue
        if len(x)+len(y)>=depth:
            spans.append((max(L,a+c),min(U,b+d)))
        elif b-a>=d-c:
            todo.extend((w,y) for w in t.children(x))
        else:
            todo.extend((x,w) for w in t.children(y))
    frontier=L; gaps=[]
    jumps={}
    for a,b in sorted(spans):
        if a>frontier: gaps.append((frontier,a))
        frontier=max(frontier,b)
        if a<b: jumps[a]=jumps.get(a,0)+1; jumps[b]=jumps.get(b,0)-1
    if frontier<U: gaps.append((frontier,U))
    x=L; active=0; counts={}
    for y,n in sorted(jumps.items()):
        if y>x: counts[active]=counts.get(active,0)+y-x
        active+=n
        x=y
    if U>x: counts[active]=counts.get(active,0)+U-x
    if gaps:
        a,b=max(gaps,key=lambda z:z[1]-z[0])
        assert b>a
    return dict(status='gap' if gaps else 'no outer gap',visits=count,
                hulls=len(spans),lowest=min(counts),highest=max(counts),
                low_mass=float(F(counts[min(counts)],U-L)),
                largest_gap=[str(F(z,t.S)) for z in (a,b)] if gaps else None)

if __name__=='__main__':
    lo,hi=F('.00229'),F('.006')
    depth=int(argv[1]) if len(argv)>1 else 25
    for sign,stride in ((-1,1),(1,1)):
        roots=dict(t.enumerate_roots(sign))
        tags=('2/21','4/12','4/21') if sign==-1 else ('3/21',)
        for tag in tags:
            for j in range(8):
                x,y=sorted(sign*(lo+(hi-lo)*k/8) for k in (j,j+1))
                receipt=scan(roots[tag],x,y,depth,500000)
                print(json.dumps(dict(tag=tag,tile=j,**receipt)),flush=True)
