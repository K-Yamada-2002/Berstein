"""Add a one-rival exact necessary condition on the central height slab."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
p=s.index('constexpr int WN=')
s=s[:p]+'''// For a Markov center t and a position j to one side, p/q is
// [3;a_1,...,a_(j-1)]. Writing U=qx+p and V=q(3+y)-p,
// rival <= t iff U * abs(V) >= 1. Sign(V) is (-1)^(j-1).
// This computes an exact maximum on one outer rectangle/slab;
// it is a necessary test only. Variables are integers scaled by D.
bool product_at_least(W a,W b,W n){
  return a>0 && b>0 && a>=(n+b-1)/b;
}
bool plausible(I x,I y,I target,Z p,Z q,bool odd) {
  W ul=W(q)*x.l+W(p)*D,uh=W(q)*x.h+W(p)*D;
  W vl=W(q)*(3*W(D)+y.l)-W(p)*D,vh=W(q)*(3*W(D)+y.h)-W(p)*D;
  const W c0=W(q)*target.l,c1=W(q)*target.h;
  assert(ul>0 && c0<=c1);
  if(odd)vl=std::max<W>(0,vl);
  else vh=std::min<W>(0,vh);
  if(vl>vh||ul+vl>c1||uh+vh<c0)return false;
  if(odd) {
    W c=std::min(c1,uh+vh);
    W u0=std::max(ul,c-vh),u1=std::min(uh,c-vl);
    assert(u0<=u1);
    // Maximize U(c-U) at the feasible point closest to c/2.
    W u=std::clamp(c,2*u0,2*u1);
    return product_at_least(u,2*c-u,4*W(D)*D);
  }
  // -U*V increases with U and with -V. If their simultaneous
  // extreme violates the slab, the optimal point is on its closest cut.
  if(uh+vl>c1)uh=c1-vl;
  else if(uh+vl<c0)vl=c0-uh;
  assert(uh>=ul && vl<=vh);
  return product_at_least(uh,-vl,W(D)*D);
}
'''+s[p:]
s=s.replace(' std::vector<B> live{{0,0,clip}};', ' std::vector<B> live{{0,0,clip}};')
s=s.replace(' const I clip{lo.l,hi.h};',''' const I clip{lo.l,hi.h};
 const bool use_slab=std::getenv("USE_SLAB")!=nullptr;
 std::uint64_t tests=0, rejects=0;''')
a=s.index('   return true;');s=s[:a]+'''   if(use_slab)for(int sign:{-1,1}){
     Z p=3,q=1,oldp=1,oldq=0;
     auto x=sign>0?left:right;auto y=sign>0?right:left;
     for(int j=1;j<=dep;++j){
       int d=v[C+sign*j];
       if(d==3){
         ++tests;
         if(!plausible(x,y,o,p,q,j%2==1)){++rejects;return false;}
       }
       Z n=p*d+oldp,m=q*d+oldq;
       oldp=p;oldq=q;p=n;q=m;
     }
   }
'''+s[a:]
needle='<<"],\\"dyadic_denominator\\":"<<D'
replacement='<<"],\\"slab_tests\\":"<<tests<<",\\"slab_rejects\\":"<<rejects<<",\\"dyadic_denominator\\":"<<D'
assert needle in s
s=s.replace(needle,replacement)
Path(sys.argv[2]).write_text(s)
