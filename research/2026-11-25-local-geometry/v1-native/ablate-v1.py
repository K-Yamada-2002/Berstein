# Generate the ablation auditor from the pinned upstream C++ source.
# Base branch identical, ablations are sufficient tests with weaker comparisons.
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
a='''            Wide lower=Wide(a.lower)*unit+std::min(Wide(ratio.lower)*b.lower,Wide(ratio.upper)*b.lower);
            return lower>=0;'''
b='''            auto common_scale=[&](Range x){
                return std::min(Wide(ratio.lower)*x.lower,Wide(ratio.upper)*x.lower);
            };
            if(mode==0)return Wide(a.lower)*unit+common_scale(b)>=0;
            auto rel=[&](const Side &s,int e,Integer t) {
                return endpoint_difference(s,{e,t},{0,0});
            };
            Range ar=rel(left,au,at),br=rel(right,av,at),cr=rel(left,bu,bt),dr=rel(right,bv,bt);
            // On these ablations independently enclose endpoint projections in the same
            // anchored coordinate. mode=1 retains common rho; mode=2 varies rho independently.
            a=sum(ar,negative(cr));b=sum(br,negative(dr));
            if(mode==1)return Wide(a.lower)*unit+common_scale(b)>=0;
            return Wide(a.lower)*unit+common_scale(br)+common_scale(negative(dr))>=0;'''
assert s.count(a)==1
s=s.replace(a,b)
a='int main(int argc,char** argv) {'
s=s.replace('struct Verifier {','struct Verifier {\n    int mode=0;')
s=s[:s.index(a)]+'''int main(int argc,char** argv) {
    if(argc<6 || (argc-4)%2) return 2;
    audit::Verifier v(argv[1],argv[2]);
    v.mode=std::stoi(argv[3]);
    for(int j=4;j<argc;j+=2){
        int g=std::stoi(argv[j]), k=std::stoi(argv[j+1]), count=0;
        v.counts={};
        bool pass=v.verify_cell(g,k-v.data.first,std::cerr);
        auto c=v.counts;
        std::cout<<v.mode<<' '<<g<<' '<<k<<' '<<pass<<' '<<c.rows<<' '<<c.vertices<<' '<<c.endpoint_tests<<' '<<c.pair_tests<<' '<<c.unions<<'\\n';
    }
}
'''
Path(sys.argv[2]).write_text(s)
