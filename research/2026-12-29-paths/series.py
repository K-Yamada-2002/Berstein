"""Check the greedy maxima for all active lengths, by affine induction."""
from collections import defaultdict
import json

from reader import (F, G, LIVE, NODES, EDGES, NEXT, graph, bounds, compare,
                    product, special, two)

A,B,P,C = "121122","131123","1323","132131111113"
W,E,D,H = "12131133","1333","1322","1113"
X,Y = ("112311","1311"),(A+B,P)


def formulas(j,r,inside,power):
    # A star produced by power stands for h further copies of P.
    # In this case j is the constant part and N=8+4(j+h)+r.
    p,q,t = (power(j+i) for i in range(3))
    if inside:  # past at 49 -> 56
        if r==0:
            return A+B+p+C,H
        if r==1:
            return A,B+p+D
        if r==2:
            return A+B+q+W+t+C,H
        return A,B+q+W+t+D
    if r==0:
        return A,B+p+D
    if r==1:
        return A,B+q+"23"+q+D
    if r==2:
        return A+B+q+W,t+E
    return A,B+q+E+t+D


def y(n,inside):
    j,r = divmod(n-8,4)
    return formulas(j,r,inside,lambda m:P*m)


def maximal(n):
    assert n>=9
    return y(n,n%4==2)


def integer(t):
    return (t,0,0)


def shift(a,t):
    return a[0]+t,a[1],a[2]


def lift(a):
    # Outside a repeated word use h only. Inside use h=1+i+u.
    c,b,z = a
    assert not z
    return c+b,b,b


def le(a,b):
    return all(i<=j for i,j in zip(a,b))


def least(values):
    # (constant, i coefficient, u coefficient), i,u independent
    # nonnegative integers. Require one literal least form.
    a = min(values)
    assert all(le(a,b) for b in values)
    return a


class Proof:
    def __init__(self):
        self.edges = graph()
        v = {i:100 for i in self.edges}
        for _ in range(20):
            v = {i:min(1+v[j] if active else 0 for d,j,active in rows)
                 for i,rows in self.edges.items()}
        assert max(v.values())==10
        assert all(v[i]==min(1+v[j] if active else 0 for d,j,active in rows)
                   for i,rows in self.edges.items())
        self.cost = v
        self.blocks = self.tests = 0

    def literal(self,states,n,offset,text):
        for k,digit in enumerate(text,offset):
            options = defaultdict(lambda:defaultdict(list))
            for i,c in states.items():
                for d,j,active in self.edges[i]:
                    options[d][j].append(shift(c,1) if active else integer(0))
            # Test all better digits for absence, then retain every
            # viable state for the requested digit.
            for d in ("123" if k%2==0 else "321"):
                targets = {}
                for j,values in options[d].items():
                    a = least(values)
                    need = shift(a,self.cost[j])
                    if le(shift(need,1),n):
                        targets[j] = a
                    else:
                        assert le(n,need),(n,d,need,j)
                if d==digit:
                    assert targets
                    states = targets
                    break
                assert not targets,(n,k,d,digit,targets)
            else:
                raise ValueError(digit)
            self.tests += 1
        return states

    def repeat(self,states,n,offset):
        assert len(P)==4 and n[1:]==(4,0)
        start = {v:lift(c) for v,c in states.items()}
        once = self.literal(start,lift(n),offset,P)
        assert once.keys()==start.keys()
        delta = {v:once[v][0]-start[v][0] for v in start}
        assert all(once[v]==shift(c,delta[v]) for v,c in start.items())
        # The predicted counts after i periods must imply the counts
        # after i+1 periods whenever h=i+u+1.
        during = {v:(c,b+delta[v],z) for v,(c,b,z) in start.items()}
        assert all(le(integer(0),x) for x in during.values())
        result = self.literal(during,lift(n),offset,P)
        assert result=={v:shift(c,delta[v]) for v,c in during.items()}
        self.blocks += 1
        return {v:(c,b+delta[v],z) for v,(c,b,z) in states.items()}

    def run(self,v,n,word):
        states = {v:integer(0)}
        assert le(integer(1+self.cost[v]),n)
        offset = 0
        for k,text in enumerate(word):
            before = states
            for j,part in enumerate(text.split("*")):
                if j:
                    states = self.repeat(states,n,offset)
                states = self.literal(states,n,offset,part)
                offset += len(part)
            if k:
                assert len(text.replace("*",""))%2==0 and states==before,(v,n,word)
        return True


def bridge():
    # Forward reset by a path of length at most 4 and a 2-loop,
    # and access to every vertex from a root at threshold 11.
    assert max(map(len,G.padding(NODES,EDGES)))<=4
    nodes,_,live = product(11)
    assert {nodes[i][0] for i in live}==set(LIVE)
    for i,j in ((46,53),(49,56)):
        assert ("3",j,True) in NEXT[i]
    # The two sides both attain their individual maxima together.
    # At most 2 active steps precede the central edge at these maxima
    # and the initial five active steps after it are followed by a reset.
    graph0 = graph()
    for v,text,count in ((~49,"121",2),(56,"112311",5),(~46,"112",2),(53,"121122",5)):
        sources = {v}
        for z,d in enumerate(text):
            dest = [(j,t) for i in sources for a,j,t in graph0[i] if a==d]
            assert dest and all(t==(z<count) for j,t in dest)
            sources = {j for j,t in dest}
    return len(live)


def check():
    info = dict(others=two(),reachable_at_11=bridge())
    p = Proof()
    table = {k:special(k) for k in range(1,11)}
    assert all(F(table[k]["upper"])<F(table[k+1]["lower"]) for k in range(1,10))
    for k in (9,10):
        x,z = table[k]["left"],table[k]["right"]
        if k==10:
            x,z = z,x
        assert compare(x,X)==compare(z,maximal(k))==0
    j0 = 5
    for n in range(11,8+4*j0):
        for v in (53,~49):
            p.run(v,integer(n),y(n,v<0))
        p.run(56,integer(n),X)
        p.run(~46,integer(n),("1123111","3111"))
    for r in range(4):
        size = 8+4*j0+r,4,0
        for v in (53,~49):
            form = formulas(j0,r,v<0,lambda m:P*2+"*"+P*(m-2))
            p.run(v,size,form)
        p.run(56,size,X)
        p.run(~46,size,("1123111","3111"))
    assert compare(X,("1123111","3111"))==0
    assert F(table[9]["lower"])>F("4.31135005544417")
    info.update(small=table,constant_part=j0,inductions=p.blocks,digit_checks=p.tests)
    return info


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
