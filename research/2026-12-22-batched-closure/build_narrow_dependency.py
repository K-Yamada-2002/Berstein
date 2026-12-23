"""Make a diagnostic copy of the pinned exact width verifier."""
from pathlib import Path
import sys
p=Path('research/2026-12-20-width/verify.cpp')
s=p.read_text()
q='struct Query {'
assert s.count(q)==1
s=s.replace(q,'''struct Capture { int row, lo, hi; };
std::vector<Capture> used_rows;
bool capture = false;
struct Query {''')
q='            erase_part(need,l,h);'
assert s.count(q)==1
s=s.replace(q,'''            if (capture && l<h && any_of(need.begin(),need.end(),
                  [&](Range r){return r.lo<h && l<r.hi;})) {
                Int pmin=h,pmax=l;
                for(auto z:need) if(z.lo<h && l<z.hi) {
                    pmin=min(pmin,max(l,z.lo));
                    pmax=max(pmax,min(h,z.hi));
                }
                auto Plo=[&](int n){return project(knot(x1,n,true),knot(y1,n,true),true);};
                auto Phi=[&](int n){return project(knot(x0,n,false),knot(y0,n,false),false);};
                int al=a,ah=b,bl=a,bh=b;
                while(al+1<ah) {int m=(al+ah)/2; if(Plo(m)<=pmin)al=m; else ah=m;}
                while(bl+1<bh) {int m=(bl+bh)/2; if(Phi(m)>=pmax)bh=m; else bl=m;}
                check(a<=al && al<bh && bh<=b && Plo(al)<=pmin && pmax<=Phi(bh),
                    "unsound narrowing");
                for (int k=first; k<=last; ++k) {
                    int id=lookup(k);
                    bool rev=flip(k);
                    used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh});
                }
            }
            erase_part(need,l,h);''')
Path(sys.argv[1] if len(sys.argv)>1 else 'wave_verify_narrow.hpp').write_text(s)

