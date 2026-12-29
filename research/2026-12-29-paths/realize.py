"""Finite checks for the actual heights at the active cutoffs N>=8."""
import json
from reader import NEXT, LIVE, G, NODES, EDGES, F, FIX, special, product
from series import A,B,C,W,H,P,X,maximal


def read(i,text):
    mask = ""
    for c in text:
        j,t = [(j,t) for d,j,t in NEXT[i] if c==d][0]
        i = j
        mask += "a" if t else "."
    return i,mask


def through(i,w,j,mask):
    assert read(i,w)==(j,mask)


def check():
    # A short pad to 16 for every ordinary reachable state, regardless
    # of the cutoff. Use it in the counter graph after a reset.
    pads = G.padding(NODES,EDGES)
    assert max(len(pads[v]) for v in LIVE)<=4
    for i in LIVE:
        assert read(i,pads[i])[0]==16
    through(16,"2",16,".")
    through(16,"1111",1,"....")
    through(16,"331",32,"...")
    # Every live (v,r) has an edge. In an infinite continuation the
    # next reset must occur within N digits, or N active edges occur.
    for k in (8,9,10,11):
        nodes,edges,live = product(k)
        back = {nodes.index((16,0))}
        while True:
            old = set(back)
            back.update(i for i,d,j in edges if j in back)
            if old==back:
                break
        assert back==set(live)

    # The unrestricted other extreme X never goes through the marker.
    a,p = X
    for i,w,j in FIX:
        assert w not in a+p*(len(w)+2)
    # On crossing the marker the first arm can be exactly this one.
    assert C==FIX[1][1]+"3"
    through(1,"3",11,".")
    through(11,H,11,"....")

    # Second arm, a common block containing the new marked edge.
    through(32,(A+B)[::-1],49,"a"*7+"..."+"aa")
    through(49,"3",56,"a")
    # N=8
    v = special(8)
    special8 = v["lower"]
    assert v["left"]==(A+B+C,H)
    assert v["right"]==("11232","313231333132313232")
    through(56,v["right"][0],38,"aaaa.")
    through(38,v["right"][1],38,"a"*7+"..."+"a"*7+".")
    # N=10+4j. The initial path before the common block is
    # (3231)^(j+2) rev(W) (3231)^(j+1).
    through(32,P[::-1],32,"aaaa")
    through(32,W[::-1],7,"a.......")
    through(7,P[::-1],32,"..aa")
    through(56,X[0],0,"aaaaa.")
    through(0,X[1],0,"....")
    assert maximal(10)==(A+B+P+W+P*2+C,H)

    # Bound the original center before recentering at the high edge.
    x = G.q.enclosure((list(map(int,"1111113")),list(map(int,H))))[1]
    upper = []
    for prefix in ((A+B)[::-1],P[::-1]*2):
        v = "1231"+prefix
        a,b,c,d = G.q.matrix(list(map(int,v)))
        t = 3+x+max(F(b,d),F(a+b,c+d))
        assert t<F("4.31051")<F(special8)
        upper.append(G.q.decimal_bound(t,32,True))
    return dict(original_center_upper=upper,max_pad=max(map(len,pads)))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
