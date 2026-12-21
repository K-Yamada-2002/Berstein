"""Find actual itineraries entering the holes of the four-step central test."""
from central import A,B,E,Q,Node,advance,lang,union
from returns import levels
from chart import Chart

STATES=[11,12,1,35,36,22,23,34,63,71,56,64,65,72,7,48,49,46,37,13,2,73,66,24,14,67,50]
chart=Chart(tuple(levels.words('cp35')),6,40,"1.5",memory=1)


def state(x):
    return chart.index[chart.key((2,)*10+tuple(map(int,x.word)))]


def free_moves(x,y,l,h):
    stack=[(x,y,0,0)]
    while stack:
        a,b,i,j=stack.pop()
        if a.a+b.a>=2*h or a.b+b.b<=2*l or j and 2*b.w<a.w:
            continue
        if i+j<6:
            if not j:
                stack.extend((z,b,i+1,0) for z in a.next())
            stack.extend((a,z,i,j+1) for z in b.next())
        if i+j and max(a.w,b.w)+3*E<2*min(a.w,b.w):
            yield a,b


def search(x,y,l,h,budget,depth=0):
    if (x.a+y.a>2*(l+2*E) and x.b+y.b<2*(h-2*E) and
        state(x) in STATES and state(y) in STATES):
        return []
    if depth>=8 or budget[0]<=0:
        return None
    budget[0]-=1
    def rank(pair):
        a,b=pair
        u,v=a.a+b.a,a.b+b.b
        return (u>=2*l and v<=2*h and state(a) in STATES and state(b) in STATES,
                u<=l+h<=v, min(2*h,v)-max(2*l,u), -(v-u))
    for a,b in sorted(free_moves(x,y,l,h),key=rank,reverse=True):
        z=search(a,b,l,h,budget,depth+1)
        if z is not None:
            return [(a.word,b.word)]+z
        if budget[0]<=0:
            break
    return None


def recover(l,h,x,y,parents,out):
    if not parents:
        return [(l,h,out)]
    paths=[]
    for u,v,a,b in parents[-1][x,y]:
        if max(l,u+E)>=min(h,v-E):
            continue
        if not x.word.startswith(a.word) or not y.word.startswith(b.word):
            # Reorder suffix steps into the physical order of the parent.
            tail=[(q,p) for p,q in out]
        else:
            tail=out
        if a.word==b.word=="":
            return [(max(l,u+E),min(h,v-E),tail)]
        paths.extend(recover(max(l,u+E),min(h,v-E),a,b,parents[:-1],
                             [(a.word,b.word)]+tail))
    return paths


def find(l,h,layers,parents):
    for k in range(3,-1,-1):
        options=[]
        for (x,y),pieces in layers[k].items():
            if all(max(l,u+E)>=min(h,v-E) for u,v in pieces):
                continue
            paths=recover(l,h,x,y,parents[:k],[(x.word,y.word)] if k else [])
            for a,b,path in paths:
                options.append((a,b,x,y,path))
        for a,b,x,y,path in sorted(options,key=lambda r:r[0]-r[1]):
            extra=search(x,y,a,b,[20])
            if extra is not None:
                return k,path+extra
    return -1,[]


def run():
    o=Node()
    layers=[{(o,o):[(A-E,B+E)]}]
    parents=[]
    for _ in range(3):
        parents.append({})
        rows,n=advance(layers[-1],parents=parents[-1])
        layers.append(rows)
    rows,n=advance(rows)
    outer=union((a-E,b+E) for p in rows.values() for a,b in p)
    assert len(outer)==285 and outer[0][0]<A and outer[-1][1]>B
    gaps=[(b,c) for (a,b),(c,d) in zip(outer,outer[1:])]
    result=[find(l,h,layers,parents) for l,h in gaps]
    return gaps,result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    gaps,results=run()
    assert all(k==3 for k,path in results)
    for k,path in results:
        print(" ".join(a+"/"+b for a,b in path))
