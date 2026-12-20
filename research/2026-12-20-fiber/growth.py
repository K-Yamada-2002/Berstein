"""Uniform slowest continuant growth on the accepted graph at 4.1."""
from functools import lru_cache


def blocks(graph):
    """All left-arm matrices of 18-edge paths, keeping multiplicities."""
    @lru_cache(None)
    def paths(i,n):
        if not n:
            return [(i,1,0,0,1)]
        row = []
        for j,e,left in graph[i]:
            for k,a,b,c,d in paths(j,n-1):
                if left:
                    row.append((k,c,d,a+int(e)*c,b+int(e)*d))
                else:
                    row.append((k,a,b,c,d))
        return row
    result = {i:paths(i,18) for i in graph}
    paths.cache_clear()
    return result


def negative(x,y):
    """Is x+y*lambda < 0 for lambda=118+sqrt(13925)?"""
    z = x+118*y
    if z<0:
        return y<=0 or z*z>13925*y*y
    return y<0 and z*z<13925*y*y


def failures(vector,i,edge):
    j,a,b,c,d = edge
    p,q,r,s = vector[i]
    x,y,u,v = vector[j]
    # lambda^2 = 236*lambda + 1
    return (negative(a*x+b*u-q, a*y+b*v-p-236*q),
            negative(c*x+d*u-s, c*y+d*v-r-236*s))


def propose(table):
    """This search only proposes a vector. Its output is tested from scratch."""
    slow = {i:(c,d) for i,row in table.items() for j,a,b,c,d in row
            if i==j and a+d==236 and a*d-b*c==-1}
    def initial(i):
        if i not in slow:
            return 10**6,0,10**6,0
        c,d = slow[i]
        t = 10**6//c
        return -d*t,t,c*t,0
    vec = {i:initial(i) for i in table}
    for epoch in range(80):
        changed = 0
        for i,row in table.items():
            for edge in row:
                f,g = failures(vec,i,edge)
                if not f and not g:
                    continue
                changed += 1
                p,q,r,s = vec[i]
                if i in slow:
                    c,d = slow[i]
                    t = q*97//100
                    vec[i] = -d*t,t,c*t,0
                    break
                vec[i] = p*97//100 if f else p,0,r*97//100 if g else r,0
        if changed==0:
            return vec, dict(slow_vertices=len(slow), sweeps=epoch+1)
    raise ValueError("No stable positive proposal")


def audit(graph, vec):
    # Independent path enumeration in forward order, multiplying on the right.
    assert set(graph)==set(vec)
    paths = 0
    for i in sorted(graph):
        p,q,r,s = vec[i]
        assert negative(-p,-q) and negative(-r,-s)
        stack = [(i,0,1,0,0,1)]
        while stack:
            j,n,a,b,c,d = stack.pop()
            if n==18:
                assert abs(a*d-b*c)==1
                x,y,u,v = vec[j]
                # Use 1 and sqrt(13925) instead of 1 and lambda here.
                def nonnegative(A,B):
                    if B<0:
                        return A>=0 and A*A>=13925*B*B
                    return A>=0 or A*A<=13925*B*B
                for h,k,l,m in ((a,b,p,q),(c,d,r,s)):
                    A = h*(x+118*y)+k*(u+118*v)-118*(l+118*m)-13925*m
                    B = h*y+k*v-(l+118*m)-118*m
                    assert nonnegative(A,B), (i,j,h,k)
                paths += 1
                continue
            for t,e,left in graph[j]:
                if left:
                    stack.append((t,n+1,b,a+int(e)*b,d,c+int(e)*d))
                else:
                    stack.append((t,n+1,a,b,c,d))
    return paths


def growth(f,graph):
    vec,stats = propose(blocks(graph))
    stats["paths"] = audit(graph,vec)
    stats["vertices"] = len(vec)
    for u in ("122111112","221211111"):
        a,b,c,d = f.Mat(u)
        assert a+d==236 and a*d-b*c==-1
        stats[u] = [a,b,c,d]
    return stats
