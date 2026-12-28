// A single ordinary table, reused by independent scaled projection tests.
#include "project.hpp"
#include <fstream>
using namespace mesh;

int main(int argc, char **argv) try {
    check(argc==2,"expected graph file");
    ifstream input(argv[1]);
    Proof p;
    p.read(input);
    p.setup();
    p.solve();
    const auto roots=p.roots;
    int batches;
    cin>>batches;
    check(cin && 1<=batches && batches<=12,"batch count");
    for(int j=0;j<batches;j++) {
        int count;
        cin>>p.B>>count;
        check(cin && p.B>0 && count>0 && count<100,"band");
        // B only enters the physical area tests and the final collar.
        for(auto &v:p.level) {
            I a,b;
            cin>>a>>b;
            check(cin && a>=0 && b>=0 && b<(I(1)<<60),"area");
            v.max_area=(W(a)<<60)+b;
        }
        for(int i=0;i<count;i++) {
            I n,r,a,b,budget;
            string mask;
            cin>>n>>r>>a>>b>>budget>>mask;
            check(cin && n>=2 && 0<r && r<V && mask.size()==roots.size(),"case");
            p.roots.clear();
            for(size_t k=0;k<roots.size();k++) {
                check(mask[k]=='0' || mask[k]=='1',"mask");
                if(mask[k]=='1') p.roots.push_back(roots[k]);
            }
            check(!p.roots.empty(),"no safe entries");
            Projector q(p,r);
            bool ok=q.run(a,b,budget);
            cerr<<"part "<<j<<" n "<<n<<" advance "<<q.attempts
                <<" time "<<double(clock())/CLOCKS_PER_SEC<<"s\n";
            check(ok,"incomplete");
        }
    }
    string extra;
    check(!(cin>>extra) && cin.eof(),"trailing batch");
    return 0;
} catch(const std::exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
