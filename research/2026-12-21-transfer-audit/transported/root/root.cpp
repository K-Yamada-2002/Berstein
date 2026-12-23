#define WIDTH_AS_LIBRARY
#include "kernel.hpp"
#include <set>

int main(int argc,char** argv) try {
    check(argc==8,"root chart rows min-depth max-depth root-state mode min-negative-bin");
    F=1; S=16;
    load(argv[1],argv[2]);
    int u=stoi(argv[5]), mode=stoi(argv[6]), width=stoi(argv[7]);
    const Range r=sides[u].shape;
    if(mode) {
        // Exact enclosures around sqrt(2)-1. Width 16,000/Q on each side.
        constexpr Int x=455432628211LL, pad=16000;
        check(r.lo<=x-pad && x+pad<=r.hi,"root shape outside original chart");
        check((Wide(Q)+x-pad)*(Wide(Q)+x-pad)<Wide(2)*Q*Q &&
              (Wide(Q)+x+pad)*(Wide(Q)+x+pad)>Wide(2)*Q*Q,"not around all-2");
        sides[u].shape={x-pad,x+pad};
    }
    int sel=0;
    // One-sided ratio, all-2 root with parity 0 is symmetric under exchange.
    const Int lk=mode?Q-width:cut(-T);
    cout<<"depth,min_digits,atom,accept,boxes,nodes,obligations,nonprogress,residual\n";
    for (depth=stoi(argv[3]);depth<=stoi(argv[4]);depth++){
        tree.clear();tree.resize(N);make_tree(u);
        for(int md:{0,1,2}) for(int h=45;h<49;h++){
            min_digits=md;
            used_rows.clear(); calls=tested=offered=0;
            Query q{u,u,sel,{{0,S},{0,S},{-T,0}},lk,Q,{{h*Q,(h+1)*Q}}};
            capture=true;
            q.visit(0,0);
            Int left=0;
            for(auto p:q.need)left+=p.hi-p.lo;
            set<pair<int,int>> k;
            for(auto a:used_rows)for(int z=a.lo;z<a.hi;z++)k.insert({a.row,z});
            std::ostringstream text;
            if (mode) for(auto [id,z]:k)text<<id<<':'<<z<<' ';
            cout<<depth<<','<<min_digits<<','<<h<<','<<q.need.empty()<<','<<calls<<','<<tested<<','<<k.size()<<','<<left<<','<<text.str()<<"\n";
        }
    }
    return 0;
} catch (const std::exception& e){std::cerr<<e.what()<<endl;return 1;}
