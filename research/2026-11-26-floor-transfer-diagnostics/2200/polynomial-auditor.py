from pathlib import Path
s=Path("shape-audit.cpp").read_text()
p=s.index('struct Vertex {')
code=r'''
// With zero-sum coefficients c_i, the normalizing anchor contributes
// only the common positive factor (1+r*A)^2. Remove the exactly
// vanishing top degree before evaluating the quadratic numerator.
Range polynomial_difference(const Side& side,Endpoint left,Endpoint right) {
    std::array<int,4> id{};
    std::array<Integer,4> coeff{};
    int n=0;
    auto append=[&](int i,Integer c){
        for(int j=0;j<n;++j)if(id[j]==i){coeff[j]+=c;return;}
        id[n]=i;coeff[n++]=c;
    };
    const auto& a=side.transitions[left.extension].endpoint;
    const auto& b=side.transitions[right.extension].endpoint;
    append(a[0],unit-left.proportion); append(a[1],left.proportion);
    append(b[0],right.proportion-unit); append(b[1],-right.proportion);
    int m=0;Integer total=0;
    for(int i=0;i<n;++i)if(coeff[i]){
        coeff[m]=(side.parity?-1:1)*coeff[i];id[m]=id[i];total+=coeff[m];++m;
    }
    require(total==0,"polynomial coefficient imbalance");
    if(!m)return {0,0};
    require(m>=2,"unbalanced numerator");
    auto bound=[&](bool upper){
        std::array<Range,4> x;
        for(int i=0;i<m;++i){
            Range t=side.tails[id[i]];
            Integer z=(upper==(coeff[i]>0))?t.upper:t.lower;
            x[i]={z,z};
        }
        std::array<Range,3> p{};
        for(int i=0;i<m;++i){
            std::array<Range,4> term{};
            term[0]=product({coeff[i],coeff[i]},x[i]);
            int deg=0;
            for(int j=0;j<m;++j)if(i!=j){
                for(int k=std::min(++deg,m-2);k>0;--k)
                    term[k]=sum(term[k],product(term[k-1],x[j]));
            }
            for(int k=0;k<=m-2;++k)p[k]=sum(p[k],term[k]);
        }
        auto r=side.shape;
        Range l{r.lower,r.lower},h{r.upper,r.upper};
        auto middle=Range{floor_quotient(Wide(r.lower)+r.upper,2),
                          ceil_quotient(Wide(r.lower)+r.upper,2)};
        auto q=[&](Range u,Range v,Range w){
            return sum(p[0],sum(product(p[1],u),product(p[2],product(v,w))));
        };
        auto A=q(l,l,l), B=q(middle,l,h), C=q(h,h,h);
        Range nr{std::min({A.lower,B.lower,C.lower}),std::max({A.upper,B.upper,C.upper})};
        Range den{unit,unit};
        for(int i=0;i<m;++i)den=product(den,sum({unit,unit},product(r,x[i])));
        Range a=sum({unit,unit},product(r,side.tails[side.anchor]));
        auto z=product(quotient(nr,den),product(a,a));
        return upper?z.upper:z.lower;
    };
    return {bound(false),bound(true)};
}
'''
s=s[:p]+code+s[p:]
needle='''            Wide lower=Wide(a.lower)*unit+std::min(Wide(ratio.lower)*b.lower,Wide(ratio.upper)*b.lower);
            return lower>=0;'''
new='''            auto total=[&](Range a,Range b){
                return Wide(a.lower)*unit+std::min(Wide(ratio.lower)*b.lower,Wide(ratio.upper)*b.lower);
            };
            if(total(a,b)>=0)return true;
            Wide upper=Wide(a.upper)*unit+std::max(Wide(ratio.lower)*b.upper,Wide(ratio.upper)*b.upper);
            if(upper<0)return false;
            auto c=polynomial_difference(left,{au,at},{bu,bt});
            auto d=polynomial_difference(right,{av,at},{bv,bt});
            a.lower=std::max(a.lower,c.lower);
            b.lower=std::max(b.lower,d.lower);
            return total(a,b)>=0;'''
assert needle in s
s=s.replace(needle,new)
Path("polynomial-audit.cpp").write_text(s)
