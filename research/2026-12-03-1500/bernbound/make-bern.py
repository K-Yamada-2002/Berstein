"""Optional exact Bernstein rational-function lower bound for difficult overlaps.
The original range guards and all successful inequalities remain unchanged."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a=s.index('struct Vertex {')
bern=r'''// Polynomial arithmetic in the local shape parameter u in [0,1].
using Poly=std::vector<Range>;
Poly poly_mul(const Poly& a,const Poly& b) {
    Poly p(a.size()+b.size()-1,{0,0});
    for(size_t i=0;i<a.size();++i)for(size_t j=0;j<b.size();++j)
        p[i+j]=sum(p[i+j],product(a[i],b[j]));
    return p;
}
void poly_add(Poly& a,const Poly& b) {
    a.resize(std::max(a.size(),b.size()),{0,0});
    for(size_t i=0;i<b.size();++i)a[i]=sum(a[i],b[i]);
}
Integer choose_small(int n,int k){
    Integer ans=1;
    for(int i=1;i<=k;++i)ans=ans*(n-i+1)/i;
    return ans;
}
Range bern_coeff(const Poly& P,int i,int n) {
    Wide lo=0,hi=0;
    for(int j=0;j<=i && j<int(P.size());++j){
        auto a=choose_small(i,j),b=choose_small(n,j);
        lo+=floor_quotient(Wide(a)*P[j].lower,b);
        hi+=ceil_quotient(Wide(a)*P[j].upper,b);
    }
    return {narrow(lo),narrow(hi)};
}
Integer bern_lower(const Side& side,Endpoint left,Endpoint right) {
    std::array<int,4> id{};
    std::array<Integer,4> coeff{};
    int used=0;
    auto push=[&](int j,Integer c){
        if(side.parity)c=-c;
        for(int i=0;i<used;++i)if(id[i]==j){coeff[i]+=c;return;}
        id[used]=j;coeff[used++]=c;
    };
    auto a=side.transitions[left.extension].endpoint;
    auto b=side.transitions[right.extension].endpoint;
    push(a[0],unit-left.proportion);push(a[1],left.proportion);
    push(b[0],right.proportion-unit);push(b[1],-right.proportion);
    auto form=[&](Integer x){
        Integer lo=side.shape.lower,w=side.shape.upper-lo;
        return Poly{sum({unit,unit},product({lo,lo},{x,x})),
                    product({w,w},{x,x})};
    };
    std::vector<Poly> terms;std::vector<Range> weights;
    for(int j=0;j<used;++j)if(coeff[j]){
        const auto tail=side.tails[id[j]];
        auto x=(coeff[j]>0)?tail.lower:tail.upper;
        terms.push_back(form(x));
        weights.push_back(product({coeff[j],coeff[j]},{x,x}));
    }
    if(terms.empty())return 0;
    Poly d{{unit,unit}},n{{0,0}};
    for(size_t i=0;i<terms.size();++i){
        d=poly_mul(d,terms[i]);
        Poly p{weights[i]};
        for(size_t j=0;j<terms.size();++j)if(i!=j)p=poly_mul(p,terms[j]);
        poly_add(n,p);
    }
    auto anc=side.tails[side.anchor];
    Integer ans=std::numeric_limits<Integer>::max();
    for(Integer x:{anc.lower,anc.upper}){
        auto m=form(x);auto num=poly_mul(n,poly_mul(m,m));
        auto deg=int(std::max(num.size(),d.size()))-1;
        for(int i=0;i<=deg;++i){
            auto p=bern_coeff(num,i,deg),q=bern_coeff(d,i,deg);
            ans=std::min(ans,quotient(p,q).lower);
        }
    }
    return ans;
}

'''
s=s[:a]+bern+s[a:]
s=s.replace('bool tighten=true;', 'bool tighten=true;\n    bool use_bern=std::getenv("BERN_OVERLAP")!=nullptr;')
s=s.replace('std::uint64_t cells=0,rows=0,vertices=0,endpoint_tests=0,pair_tests=0,unions=0;', 'std::uint64_t cells=0,rows=0,vertices=0,endpoint_tests=0,pair_tests=0,unions=0,bern_tests=0,bern_recovered=0;')
anchor='''            return lower>=0;'''
patch='''            if(lower>=0)return true;
            if(!use_bern)return false;
            Wide upper2=Wide(a.upper)*unit+std::max(Wide(ratio.lower)*b.upper,Wide(ratio.upper)*b.upper);
            if(upper2<0)return false;
            auto Z=[&](int s,int e,Integer t) {
                auto i=std::lower_bound(knots.begin(),knots.end(),t)-knots.begin();
                return midpoint_bound[(std::size_t(s)*data.extensions+e)*knots.size()+i];
            };
            auto U=sum(Z(l,au,at),negative(Z(l,bu,bt)));
            auto V=sum(Z(r,av,at),negative(Z(r,bv,bt)));
            const auto rho=ratio.lower+(ratio.upper-ratio.lower)/2;
            if(Wide(U.upper)*unit+Wide(rho)*V.upper<0)return false;
            if(counts.bern_tests>=1000)return false;
            ++counts.bern_tests;
            auto nl=std::max(a.lower,bern_lower(left,{au,at},{bu,bt}));
            auto nr=std::max(b.lower,bern_lower(right,{av,at},{bv,bt}));
            bool ok=Wide(nl)*unit+std::min(Wide(ratio.lower)*nr,Wide(ratio.upper)*nr)>=0;
            if(ok)++counts.bern_recovered;
            return ok;'''
assert s.count(anchor)==1
s=s.replace(anchor,patch)
s=s.replace('  int checks=0,atomchecks=0,failures=0,reopened=0;', '  int checks=0,atomchecks=0,failures=0,reopened=0;\n  std::uint64_t bern_tests=0,bern_recovered=0;')
a='''const auto& result=job.result;'''
if a not in s:a='''    auto& result=job.result;'''
assert a in s
s=s.replace(a,a+'\n    bern_tests+=result.counts.bern_tests;bern_recovered+=result.counts.bern_recovered;')
a='''<<",\\"queued_cells\\":"<<todo.size()'''
assert a in s
s=s.replace(a,a+'''<<",\\"bern_tests\\":"<<bern_tests<<",\\"bern_recovered\\":"<<bern_recovered''')
Path(sys.argv[2]).write_text(s)
