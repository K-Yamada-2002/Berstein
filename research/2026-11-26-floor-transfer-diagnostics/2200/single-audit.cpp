#include "shape-hybrid.inc"
int main(int argc,char**argv) {
    try {
        audit::require(argc==7,"input mask geometry bin type depth");
        audit::Verifier a(argv[1],argv[2]);
        const int g=std::stoi(argv[3]), k=std::stoi(argv[4])-a.data.first,t=std::stoi(argv[5]),dep=std::stoi(argv[6]);
        audit::require(0<=k&&k<a.data.bins()&&0<=g&&g<a.data.states*a.data.states&&0<=t&&t<a.data.types&&0<=dep&&dep<=12,"invalid input");
        audit::require(a.alive[a.index(g,k,t)]!=0,"requested type not set");
        std::vector<int> q{t};a.subset=&q;
        const auto& l=a.data.sides[g/a.data.states];
        const auto& r=a.data.sides[g%a.data.states];
        bool x=a.test_box(g,k,l,r,{a.data.grid[k].lower,a.data.grid[k+1].upper},dep,std::cerr);
        std::cout<<g<<" "<<k+a.data.first<<" "<<t<<" "<<dep<<" "<<(x?"passes locally":"unclosed locally")<<" boxes: "<<a.counts.cells<<std::endl;
        return x?0:1;
    } catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 2;}
}
