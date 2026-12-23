"""Replace only span bounds; leave fixed-table search and projection intact."""
from pathlib import Path
import sys
p=Path(sys.argv[1])
s=p.read_text()
insert=s.index('// Compare (a/Q)')
s=s[:insert]+r"""
// Exact interval version of the normalized width identity:
// w = (v-u)/(M-m) * (1+r*M)/(1+r*v) * (1+r*m)/(1+r*u).
// First ratio increases in r, second decreases in r.
Range fac(Range a,Range b,Int r){
    Wide p=Wide(Q)*Q+Wide(r)*a.lo, q=Wide(Q)*Q+Wide(r)*b.hi;
    Int l=Int(p*Q/q);
    p=Wide(Q)*Q+Wide(r)*a.hi; q=Wide(Q)*Q+Wide(r)*b.lo;
    return {l,Int((p*Q+q-1)/q)};
}
Range prod(Range a,Range b){
    return {floor_q(Wide(a.lo)*b.lo,Q),ceil_q(Wide(a.hi)*b.hi,Q)};
}
Range factor_span(const Side& parent,const Axis& ax,int left,int right){
    const Side& child=sides[ax.state];
    bool odd=ax.length%2;
    Range u=image(ax.f,odd?child.M:child.m),v=image(ax.f,odd?child.m:child.M);
    check(v.lo>u.hi,"bad endpoint gap");
    Range k{floor_q(Wide(v.lo-u.hi)*Q,parent.M.hi-parent.m.lo),
      ceil_q(Wide(v.hi-u.lo)*Q,parent.M.lo-parent.m.hi)};
    Int a=shape(parent,left),b=shape(parent,right);
    auto lo=prod(prod(k,fac(parent.M,v,a)),fac(parent.m,u,b));
    auto hi=prod(prod(k,fac(parent.M,v,b)),fac(parent.m,u,a));
    check(lo.lo>0 && lo.lo<=hi.hi,"bad factor width");
    return {lo.lo,min(Q,hi.hi)};
}
""" + s[insert:]
a='span(x0,x1,shape(sides[i],box.x.b)-shape(sides[i],box.x.a))'
b='span(y0,y1,shape(sides[j],box.y.b)-shape(sides[j],box.y.a))'
c='span(l0,l1,shape(sides[i],box.x.b)-shape(sides[i],box.x.a))'
d='span(r0,r1,shape(sides[j],box.y.b)-shape(sides[j],box.y.a))'
for old,new in [(a,'factor_span(sides[i],x,box.x.a,box.x.b)'),(b,'factor_span(sides[j],y,box.y.a,box.y.b)'),(c,'factor_span(sides[i],a,box.x.a,box.x.b)'),(d,'factor_span(sides[j],b,box.y.a,box.y.b)')]:
 assert s.count(old)==1;s=s.replace(old,new)
opening="                Segment x0,Segment x1,Segment y0,Segment y1) {\n        int parity="
assert s.count(opening)==1
s=s.replace(opening, opening.replace('        int parity=','        if (x.length+y.length == 0) return;\n        int parity='))
print(s,end='')
