"""Exact search and annotated-window pilot; not an all-n formal proof."""
import explore_guard as G

P="311131312131"
def root(l,r,n):return l[:15]+P*n+l[15:],r[:15]+P*n+r[15:]
def windows(l,r):
    w=l[::-1]+'3'+r
    def tag(i):
        return ('L',-i-1) if i<0 else ('R',i-len(w)) if i>=len(w) else w[i]
    return {tuple(tag(j) for j in range(i-24,i+25))
            for i in range(-3,len(w)+3) if i!=len(l) and (tag(i)=='3' or type(tag(i))==tuple)}
maxdepth=0; probes=0; tested=0; types=0
for l,r,*_ in G.base[36:81]:
    five=windows(*root(l,r,5))
    types+=len(five)
    for n in [6,7,8,9,17,41,137]:
        assert windows(*root(l,r,n))<=five
        tested+=1
    for n in range(1,6):
        _,st=G.generate(*root(l,r,n),G.Q('4.52078001'),24)
        maxdepth=max(maxdepth,st['max depth'])
        probes+=1
print(f"{probes} exact tree proposals, max accepted side depth {maxdepth}; {tested} finite transport comparisons against n=5, {types} annotated reference shapes summed over roots")
