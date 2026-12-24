"""Reduce captured dependencies; leave all geometric donor tests unchanged."""
from pathlib import Path
v=Path('tiered_verify.cpp').read_text()
# Split separate requested pieces in an ordinary shared-bin donor.
start=v.index('                Int pmin=h,pmax=l;')
end=v.index('\n            }\n            erase_part(need,l,h);',start)
v=v[:start]+'''                auto Plo=[&](int n){return project(knot(x1,n,true),knot(y1,n,true),true);};
                auto Phi=[&](int n){return project(knot(x0,n,false),knot(y0,n,false),false);};
                for(auto z:need) if(z.lo<h&&l<z.hi){
                    Int pmin=max(l,z.lo),pmax=min(h,z.hi);
                    int al=a,ah=b,bl=a,bh=b;
                    while(al+1<ah){int m=(al+ah)/2;if(Plo(m)<=pmin)al=m;else ah=m;}
                    while(bl+1<bh){int m=(bl+bh)/2;if(Phi(m)>=pmax)bh=m;else bl=m;}
                    check(a<=al&&al<bh&&bh<=b&&Plo(al)<=pmin&&pmax<=Phi(bh),"unsound split narrowing");
                    for(int k=first;k<=last;k++){
                        int id=lookup(k);bool rev=flip(k);
                        used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh});
                    }
                }'''+v[end:]
# Conditioned bins have their own union of projected intervals. Record
# those projections separately, then greedily choose a covering chain
# for each required connected piece in each possible bin.
old='struct Proj { int id,a,b;bool flip;Int pl,ph,lo,hi; };\n        vector<Proj> projection;'
new='''struct Proj { int id,a,b;bool flip;Int pl,ph,lo,hi; };
        vector<vector<Proj>> projection;'''
assert old in v;v=v.replace(old,new)
old='''            some=true;
            int ab=k<0'''
new='''            some=true;
            if(capture)projection.emplace_back();
            int ab=k<0'''
assert old in v;v=v.replace(old,new)
old='if(capture)projection.push_back({id,a,b,flip,left,right,lo,hi});'
new='if(capture)projection.back().push_back({id,a,b,flip,left,right,lo,hi});'
assert old in v;v=v.replace(old,new)
start=v.index('                if(capture)for(auto z:projection) {')
end=v.index('\n            }\n            conditioned_bands++;',start)
v=v[:start]+'''                if(capture)for(auto required:need){
                    Int lo=max(p.lo,required.lo),hi=min(p.hi,required.hi);
                    if(lo>=hi)continue;
                    for(const auto& bin:projection){
                        Int cursor=lo;
                        while(cursor<hi){
                            const Proj* best=nullptr;
                            for(auto& z:bin){
                                if(z.pl<=cursor&&cursor<z.ph&&(!best||best->ph<z.ph||
                                    (best->ph==z.ph&&z.b-z.a<best->b-best->a)))best=&z;
                            }
                            check(best!=nullptr,"missing conditioned chain");
                            auto z=*best;
                            Int pmin=cursor,pmax=min(hi,z.ph);
                            auto Plo=[&](int n){return project_on(knot(x1,n,true),knot(y1,n,true),z.lo,z.hi,true);};
                            auto Phi=[&](int n){return project_on(knot(x0,n,false),knot(y0,n,false),z.lo,z.hi,false);};
                            int al=z.a,ah=z.b,bl=z.a,bh=z.b;
                            while(al+1<ah){int m=(al+ah)/2;if(Plo(m)<=pmin)al=m;else ah=m;}
                            while(bl+1<bh){int m=(bl+bh)/2;if(Phi(m)>=pmax)bh=m;else bl=m;}
                            check(z.a<=al&&al<bh&&bh<=z.b&&Plo(al)<=pmin&&pmax<=Phi(bh),"conditioned minimal narrowing");
                            used_rows.push_back({z.id,z.flip?D-bh:al,z.flip?D-al:bh});
                            cursor=pmax;
                        }
                    }
                }'''+v[end:]
Path('mincapture_verify.cpp').write_text(v)
s=Path('tiered.cpp').read_text().replace('#include "tiered_verify.cpp"','#include "mincapture_verify.cpp"')
Path('mincapture.cpp').write_text(s)
