"""Make subcell-aware candidate masks for the transported-parameter pilot."""
from pathlib import Path
s=Path('local/kernel.hpp').read_text()
def replace(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
replace('struct Capture { int row, lo, hi, xs, ys, rr; };','''#include <unordered_set>
#include <unordered_map>
using U=uint64_t;
U cellid(int id,int x,int y,int r){return ((U(id)*G+x)*G+y)*R+r;}
unordered_map<U,Row> modified;
bool frozen_only=false;
const Row empty_row;
const Row& available(int id,int x,int y,int r){
    auto it=modified.find(cellid(id,x,y,r));
    return it==modified.end()?(frozen_only?empty_row:table[id]):it->second;
}
bool erase_atom(int id,int x,int y,int b,int a) {
    U key=cellid(id,x,y,b);
    const auto& rr=available(id,x,y,b);
    for(size_t k=0;k<rr.size();k++) {
        auto h=rr[k];
        if(h.a>a||h.b<=a)continue;
        auto it=modified.try_emplace(key,rr).first;
        auto& copy=it->second;
        if(h.a==a && h.b==a+1)copy.erase(copy.begin()+k);
        else if(h.a==a)copy[k].a++;
        else if(h.b==a+1)copy[k].b--;
        else {copy[k].b=a;copy.insert(copy.begin()+k+1,{a+1,h.b});}
        return true;
    }
    return false;
}
struct Capture { int row, lo, hi, xs, ys, rr; };''')
lo=s.index('        auto intersect_rows=')
hi=s.index('        intersect_rows(intersect_rows,first,0,D);',lo)+len('        intersect_rows(intersect_rows,first,0,D);')
s=s[:lo]+'''        vector<std::pair<const Row*,bool>> needed;
        for(int k=first;k<=last;k++) {
            int row=lookup(k);
            bool rev=flip(k);
            int rr=canonical_slot(k)%R;
            for(int xa:px)for(int ya:py){
                const Row* cell=&available(row,k<0?xa:ya,k<0?ya:xa,rr);
                std::pair<const Row*,bool> key{cell,rev};
                if(find(needed.begin(),needed.end(),key)==needed.end())needed.push_back(key);
            }
        }
        auto intersect_rows=[&](auto&& self,int k,int a,int b)->void {
            if(need.empty())return;
            if(k==int(needed.size())){donor(a,b);return;}
            const auto [row,rev]=needed[k];
            for(auto [l,h]:*row) {
                if(rev){int t=l;l=D-h;h=D-t;}
                int start=max(l,a),end=min(h,b);
                if(start<end)self(self,k+1,start,end);
            }
        };
        intersect_rows(intersect_rows,0,0,D);'''+s[hi:]
Path('local/mutable.hpp').write_text(s)
