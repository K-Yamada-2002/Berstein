"""Compare width-verifier traversal with a sparse-greedy donor order."""
from pathlib import Path
s=Path('local/mutable.hpp').read_text()
s=s.replace('#include <algorithm>','#include <algorithm>\n#include <functional>')
q='    Pieces need;\n    // For upper'
assert q in s
s=s.replace(q,'''    Pieces need;
    struct Offer {
        Int lo,hi;
        int state_parts;
        std::function<void()> accept;
    };
    bool collecting=false;
    vector<Offer> offers;
    // For upper''')
lo=s.index('        auto donor=[&](int a,int b){')
hi=s.index('            if (capture && l<h)',lo)
stub=s[lo:hi]
s=s[:lo]+'''        auto accept=[this, first,last, x0,x1,y0,y1, xs=x.state,ys=y.state,
                     parity, xl=x.length,px,py](int a,int b,Int l,Int h){
            auto lookup=[&](int k) {
                int ab=k<0?xs*N+ys:ys*N+xs;
                return owner[(2*ab+parity+1)*W+(canonical_slot(k)/R-W)];
            };
            auto flip=[&](int k){return bool((xl&1)^(parity&&k>=0));};
'''+s[hi:]
q='        vector<std::pair<const Row*,bool>> needed;'
assert q in s
s=s.replace(q,'''        auto donor=[&](int a,int b){
            Int l=project(knot(x1,a,true),knot(y1,a,true),true);
            Int h=project(knot(x0,b,false),knot(y0,b,false),false);
            if(l>=h || none_of(need.begin(),need.end(),[&](auto p){return p.lo<h&&l<p.hi;}))return;
            if(!collecting){accept(a,b,l,h);return;}
            int cost=int(px.size()*py.size())*(last-first+1);
            offers.push_back({l,h,cost,[accept,a,b,l,h](){accept(a,b,l,h);}});
        };
'''+q)
q='        if (need.empty()) return true;\n        // The order of bisection'
assert q in s
s=s.replace(q,'''        if (need.empty()) return true;
        // Rescue only the part not already handled by the existing order.
        // Search the same legal donors and choose an inexpensive wide one.
        if (level<3) {
            collecting=true; offers.clear();
            visit(0,0);
            collecting=false;
            while(!need.empty()&&!offers.empty()){
                int pick=-1;
                Int gain=0,cost=1;
                for(int k=0;k<int(offers.size());k++){
                    const auto& t=offers[k];
                    Int v=0;
                    for(auto p:need)v+=max(Int(0),min(p.hi,t.hi)-max(p.lo,t.lo));
                    if(Wide(v)*cost>Wide(gain)*t.state_parts) {
                        pick=k;gain=v;cost=t.state_parts;
                    }
                }
                if(pick<0)break;
                auto f=std::move(offers[pick].accept);
                offers[pick]=std::move(offers.back());offers.pop_back();
                f();
            }
            offers.clear();
        }
        if (need.empty()) return true;
        // The order of bisection''')
Path('greedy/mutable.hpp').write_text(s)
