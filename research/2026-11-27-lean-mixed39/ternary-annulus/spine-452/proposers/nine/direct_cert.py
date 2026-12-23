"""Untrusted witness extractor for physical R7 prefix charts."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json,sys
D=2**48
FLOOR=Q(4373476835167,10**12)
CEIL=Q(437363719,10**8)
def matrix(w):
    a,b,c,d=1,0,0,1
    for x in map(int,w): a,b,c,d=b,a+x*b,d,c+x*d
    return a,b,c,d
def fold(w,x):
    a,b,c,d=matrix(w)
    return (a*x+b)/(c*x+d)
def enclose(w,X):return tuple(sorted(fold(w,x) for x in X))
def ratio(w,x):
    _,_,c,d=matrix(w)
    return (d+c*x)**2
def interp(a,b,x):return (1-x)*a+x*b
def source(path):
    pinned={
      '24667bb9c4ed12f6d984a036af2ccf5f506972107147f059c1054b2f4fc63173':(
          82,
          '182ea6b3075030e42d37b5b3a58ef9c944ee9ccb17406d7ceabe04be14f00018',
          '81de7df8775a0d3237d37f63812ea8b5f520592538ab059ac253371d65b919f6',
      ),
      '90c3277d97cdf043a5e19eb5ce07f8355cda4671456d3de26d5737abfcd35e6e':(
          62,
          '022f540fda32a51b310d6f461bbfd5830493c1da7ceb9cafd5ff4a5f41f0bdf9',
          '83cc1146dab7d0804b6614a05f18d0bc4724a1bcc2d18ab54df69960f1753b7b',
      ),
      '1167c35b12823060c4d7a7e9612911ec5a8f25ed372f113c13226bc3d5a9c709':(
          80,
          'c49a1f943dbf81c95605b42bd88b6512d485c4d779b47324e3df2c17058f3160',
          '6c36231f7f01e474cd3e3d5e3af2b0416ce18b7b97365d8c1fbcd76a3e1edcf9',
      ),
    }
    pinned['30c9ab07fc65114f4291227fa6fa4351ff5aee9263e9c2df3d7fcf8fdc426bf2'] = (
        26, '9c4e7c417dc4f2d4e0d9cb9fa1f071dc5f380d0fbb4a60b15354210e588c2a26',
        '0f86154d2aa6a1986dc32e637b53506e845aac1bcba2aecdafe90aefacd33d93')
    pinned['31aa0d48770d96f62f8f31056da05a07e4d4b2b04af28e5af7e6e7ecd2922a90'] = (
        26, '04c098823586fb3921d2e554cf0c3991ac0979588895d50e8cc5dbed0340eb0f',
        'ed9ae6692951a6a04f3c2c55e0a396cfcd406575b1a47e60bd8702bb8c75ce91')
    observed=sha256((path/'candidate.dat').read_bytes()).hexdigest()
    pinned['b144804dc5a12358a691232df770e7856831a931d80947fbe70724267ec78920'] = (22,'6ed705e8d6e3095a2819d958f68b3ebe3bba6696f848306fff8736be6f2bf818','aed65dcb1b694fd7fab78da642207473898bcd78685585fa8d2806e16099b58c')
    pinned['cf476b7ccfb4ab2b7d83c5f07d4bfe918c5332498b8c60cf4ce93c4f277febf1'] = (18,'f579852e09e9079f2d0bc3abc470026e8eab5731491fe886ac36cdd0fd50eef1','ad37228981e9a6c8ef275255224df159ad3538007fb5b970b5353e01bcc3207d')
    pinned['944dea7b67cc989cf7884a56826ede15f3339ae0167bad50cd5579c0b3344bcb'] = (30,'281649113acdecad8c58ceb154b16f18555b83417a277d9abba9e92631067526','c937277b8bb7b18ab4f26ef05d9c06b609939799de9ae4b3612144f6c741738d')
    expected_n,json_hash,mask_hash=pinned[observed]
    verify={'candidate.json':json_hash,'adopted.bin':mask_hash}
    for f,h in verify.items(): assert sha256((path/f).read_bytes()).hexdigest()==h
    S=json.loads((path/'candidate.json').read_text())
    B=(path/'adopted.bin').read_bytes()
    tokens=iter((path/'candidate.dat').read_text().split())
    assert next(tokens)=='FREIMAN_DYADIC_GRAPH_V1'
    i=lambda:int(next(tokens))
    b=lambda:(Q(i(),D),Q(i(),D))
    n,e,lo,hi,T,P,ex=(i() for _ in range(7))
    bands=[b() for _ in range(T)]
    pairs=[tuple(i() for _ in range(3)) for _ in range(P)]
    grid=[b() for _ in range(hi-lo+2)]
    sides=[]
    for s in range(n):
        width,parity,shape,anchor,rlen=b(),i(),b(),i(),i()
        tails=[b() for _ in range(rlen)]
        row=[]
        for ext in range(e):
            dst=i()
            if dst<0: row.append(None);continue
            spine,tag=i(),i()
            derivative=b()
            delta,delta2,first,last=b(),b(),i(),i()
            assert ext or (dst==s and first==anchor)
            row.append((dst,spine,tag,derivative,first,last))
        sides.append((parity,shape,tails,row))
    assert next(tokens,None) is None and n==expected_n and len(B)==n*n*(hi-lo+1)*T
    if 'ext' not in S and S.get('language') == '313':
        string = lambda w: ''.join(map(str,w))
        S['ext'] = [string(w) for w in S['extensions']]
        S['forbidden'] = [string(w) for w in S['forbidden']]
        S['geometry'] = [[string(q),p,string(w)] for q,p,w in S['keys']]
    ext=S['ext']
    @lru_cache(None)
    def arm(w,s):
        parity,shape,ends,row=sides[s]
        old=S['forbidden']
        extra=S.get('additional_bans',[])
        assert all(b not in w for b in old+extra)
        def suffix(bans):
            return max((b[:i] for b in bans for i in range(len(b)) if w.endswith(b[:i])),key=len)
        assert S['geometry'][s]==[suffix(old),len(w)%2,w[-2:]]
        if extra: assert S['copied_base_states'][s][1]==suffix(extra)
        _,_,c,d=matrix(w)
        assert shape[0]<=Q(c,d)<=shape[1]
        x,y=(ends[z] for z in row[0][-2:])
        low,high=enclose(w,x),enclose(w,y)
        assert low[1]<high[0]
        return x,y,low,high
    @lru_cache(None)
    def chart(l,r,g):
        a,b=g//n,g%n
        xl,yl,al,bl=arm(l,a)
        xr,yr,ar,br=arm(r,b)
        A=tuple(3+a+b for a,b in zip(al,ar))
        U=tuple(3+a+b for a,b in zip(bl,br))
        RA=(ratio(l,xl[0])/ratio(r,xr[1]),ratio(l,xl[1])/ratio(r,xr[0]))
        cuts=[k for k in range(len(grid)-1) if grid[k][1]<=RA[0] and RA[1]<=grid[k+1][0]]
        return A,U,RA,cuts,(xl,yl,xr,yr)
    def slice_bits(g,k):
        off=(g*(hi-lo+1)+k)*T
        return [int(q) for q in B[off:off+T]]
    def data(l,r,g,k,A,U):
        ch=chart(l,r,g)
        return {"l":l,"r":r,"g":g,"bin":k+lo,"boxes":ch[-1],"cut":(grid[k][1],grid[k+1][0]),
            "shape":[sides[g//n][1],sides[g%n][1]],"types":[A,U],"bits":slice_bits(g,k)}
    return n,lo,pairs,ext,sides,chart,data,slice_bits
def cover_from(src,l,r,g,k,a,b):
    n,lo,pairs,ext,sides,chart,data,slice_bits=src
    k-=lo
    root=data(l,r,g,k,a,b)
    left,right=g//n,g%n
    A,U,RA,cuts,_=chart(l,r,g)
    assert cuts==[k]
    assert slice_bits(g,k)[a:b+1]==[1]*(b+1-a)
    target0=interp(A[0],U[0],Q(a,32))
    target1=interp(A[1],U[1],Q(b+1,32))
    if (l,r,a,b)==('11133','12132',2,27):
       # Both exact endpoints of the adopted parent band, not just released interval.
       assert interp(A[1],U[1],Q(a,32))<=FLOOR<=CEIL<=interp(A[0],U[0],Q(b+1,32))
    candidates=[]
    for x,y,spine in pairs:
        X,Y=sides[left][3][x],sides[right][3][y]
        if not X or not Y or spine and not (X[1] and Y[1]):continue
        cg=X[0]*n+Y[0]
        cl,cr=l+ext[x],r+ext[y]
        V,W,RR,bb,boxes=chart(cl,cr,cg)
        if len(bb)!=1:continue
        bk=bb[0]
        bit=slice_bits(cg,bk)
        i=0
        while i<32:
            if not bit[i]:i+=1;continue
            j=i+1
            while j<32 and bit[j]:j+=1
            inf=interp(V[1],W[1],Q(i,32))
            sup=interp(V[0],W[0],Q(j,32))
            if inf<=sup and inf<=target1 and sup>=target0:
                candidates.append((inf,sup,len(cl)+len(cr),cg,bk,cl,cr,i,j-1))
            i=j
    # Greedy only chooses witnesses, not claims. Recheck every chosen comparison.
    chain=[]
    bound=target0
    while bound<target1:
        opt=[c for c in candidates if c[0]<=bound<c[1]]
        if not opt:break
        c=max(opt,key=lambda q:q[1])
        chain.append(c)
        bound=c[1]
    js=lambda q: str(q) if isinstance(q,Q) else q
    return {"root":root,"parent_bounds":[target0,target1],"chain":[data(c[5],c[6],c[3],c[4],c[7],c[8]) for c in chain],
            "reached":bound,"complete":bound>=target1,"candidates":len(candidates)}
if __name__=='__main__':
    a=int(sys.argv[2]) if len(sys.argv)>2 else 2
    b=int(sys.argv[3]) if len(sys.argv)>3 else 27
    src=source(Path(sys.argv[1]))
    print(json.dumps(cover_from(src,'11133','12132',2067,-3,a,b),default=str,indent=2))
