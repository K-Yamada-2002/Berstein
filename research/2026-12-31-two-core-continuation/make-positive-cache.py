"""Exact memoization of already certified source-height cover pieces.
All global pair flags stay in the donor predicate. Only cover pieces
actually subtracted by Query::visit are cached, for the identical full
source shape/ratio box, rank, mesh, cutoff and depth. Failures are not used.
"""
from pathlib import Path
from shutil import copytree
from hashlib import sha256
src=Path('span-tree');dst=Path('positive-tree');copytree(src,dst,dirs_exist_ok=True)
p=dst/'research/2026-12-25-revisable/reroute/replace.hpp';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('struct Test {','''extern int rank0,cutoff;
map<array<int,12>,Pieces> positive_source;
long long positive_hits=0,positive_add=0;
void merge_positive(Pieces &v, const Pieces& p){
 v.insert(v.end(),p.begin(),p.end());sort(v.begin(),v.end(),[](Range a,Range b){return tie(a.lo,a.hi)<tie(b.lo,b.hi);});
 Pieces w;for(auto r:v){if(w.empty()||w.back().hi<r.lo)w.push_back(r);else w.back().hi=max(w.back().hi,r.hi);}v.swap(w);
}
struct Test {''')
rep('      ++work;\n      q.visit(0,0);\n      if(q.need.empty())return true;','''      array<int,12> key{q.i,q.j,q.sign,q.box.x.a,q.box.x.b,q.box.y.a,q.box.y.b,q.box.k.a,q.box.k.b,rank0,S,depth};
      // Cutoff is fixed throughout an initial pass; clear cache between
      // subsequent refinement stages, and at outer test boundaries.
      auto found=positive_source.find(key);
      if(found!=positive_source.end()){
        for(auto r:found->second)erase_part(q.need,r.lo,r.hi);
        if(q.need.empty()){++positive_hits;return true;}
      }
      ++work;
      Pieces original=q.need;
      q.visit(0,0);
      Pieces covered=original;
      for(auto r:q.need)erase_part(covered,r.lo,r.hi);
      if(!covered.empty()){
        auto &v=positive_source[key];merge_positive(v,covered);++positive_add;
      }
      if(q.need.empty())return true;''')
p.write_text(s)
p=dst/'research/2026-12-28-escape/pair-full.cpp';s=p.read_text()
rep(' if(offers.size()>300000 || checked.size()>300000 || names.size()>300000){',' if(positive_source.size()>140000)positive_source.clear();\n if(offers.size()>300000 || checked.size()>300000 || names.size()>300000){')
rep('        refine(res);','        positive_source.clear();\n        refine(res);')
rep('    cerr<<"physical excluded "<<empty_physical<<"\\n";','    cerr<<"physical excluded "<<empty_physical<<"\\n";\n    cerr<<"positive source "<<positive_hits<<" "<<positive_add<<"\\n";')
p.write_text(s)
for p in (p,dst/'research/2026-12-25-revisable/reroute/replace.hpp'):print(sha256(p.read_bytes()).hexdigest(),p)
