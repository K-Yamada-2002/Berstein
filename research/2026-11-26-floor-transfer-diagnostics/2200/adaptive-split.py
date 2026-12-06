from pathlib import Path
s=Path("union-search.cpp").read_text()
s=s.replace('  next=alive;int removed=0;vector<int> changed;',
            '  next=alive;int removed=0;std::atomic<int> admitted{0};vector<int> changed;')
s=s.replace('#include <algorithm>','#include <algorithm>\n#include <atomic>')
p=s.index('   int g=cell/B,a=g/S,b=g%S,k=cell%B;vector<Vertex> vertices;')
q=s.index('   auto ge=[&]',p)
s=s[:p]+'''   int g=cell/B,a=g/S,b=g%S,k=cell%B;
   auto pass=[&](I scale,const vector<int>& requested,bool refine){
    vector<Vertex> vertices;
'''+s[q:]
needle='''   for(const auto&rect:rects[cell]){
    int lev=lg[rect.hi-rect.lo+1];'''
alter='''   for(auto rect:rects[cell]){
    if(refine){
      const auto &x=ext[a][rect.u], &y=ext[b][rect.w];
      if(!x.constant||x.constant!=y.constant) {
         I f=divi(y.scale,x.scale);I m=mul(scale,f);
         if(m.l<powers.front().h||m.h>powers.back().l)continue;
         rect.lo=upper_bound(powers.begin()+1,powers.begin()+B,m.l,[](Z x,I r){return x<r.h;})-(powers.begin()+1);
         rect.hi=lower_bound(powers.begin()+1,powers.begin()+B,m.h,[](I r,Z x){return r.l<x;})-(powers.begin()+1);
      }
    }
    int lev=lg[rect.hi-rect.lo+1];'''
assert needle in s
s=s.replace(needle,alter)
p=s.index('   bool did=false;')
q=s.index('\n  };',p)
s=s[:p]+'''    vector<int> missing;
    for(int t:requested){
     bool covered=false;for(const auto&c:components)if(c.left<=band_indices[t].first&&band_indices[t].second<=c.right){covered=true;break;}
     if(!covered)missing.push_back(t);
    }
    return missing;
   };
   vector<int> requested;
   for(int t=0;t<T;t++)if(alive[cell*T+t])requested.push_back(t);
   I scale{powers[k].l,powers[k+1].h};
   auto missing=pass(scale,requested,false);
   if(!missing.empty()){
     Z mid=scale.l+(scale.h-scale.l)/2;
     auto A=pass({scale.l,mid},missing,true), B=pass({mid,scale.h},missing,true), bad=vector<int>{};
     set_union(A.begin(),A.end(),B.begin(),B.end(),back_inserter(bad));
     admitted+=missing.size()-bad.size();
     missing.swap(bad);
   }
   for(int t:missing){next[cell*T+t]=0;removed++;}
   if(!missing.empty())changed.push_back(cell);
'''+s[q:]
s=s.replace('<<",\\"removed\\":"<<removed','<<",\\"removed\\":"<<removed<<",\\"rescued_in_both_halves\\":"<<admitted')
Path("split-search.cpp").write_text(s)
