"""Failure-directed refinement of candidate height bands.
Capture the exact uncovered residual at the first terminal failed box.
Test its intersecting height atoms individually before deleting; re-try
the rest as a grouped query. No failed query is a spectral exclusion.
"""
from pathlib import Path
h=Path('local_verify.hpp').read_text();s=Path('local.cpp').read_text()
assert h.count('bool prefer_hybrid=false;')==1
h=h.replace('bool prefer_hybrid=false;','bool prefer_hybrid=false;\nPieces failed_leaf;')
assert h.count('        else return false;\n        Query l{i,j,sign,left,0,0,need}')==1
h=h.replace('        else return false;\n        Query l{i,j,sign,left,0,0,need}','        else { failed_leaf=need; return false; }\n        Query l{i,j,sign,left,0,0,need}')
s=s.replace('#include "local_verify.hpp"','#include "hint_verify.hpp"')
assert s.count('prefer_certified=false;used_rows.clear();checks++;')==1
s=s.replace('prefer_certified=false;used_rows.clear();checks++;','prefer_certified=false;used_rows.clear();failed_leaf.clear();checks++;')
assert s.count('long long checks=0,invalidations=0,removed=0,proved_atoms=0;')==1
s=s.replace('long long checks=0,invalidations=0,removed=0,proved_atoms=0;','long long checks=0,invalidations=0,removed=0,proved_atoms=0,hinted=0,hint_pass=0,hint_fail=0;')
# In the failure recursion, use leaf hints to isolate only relevant atoms.
start=s.index('   if(atoms.size()==1){')
end=s.index('  };\n  repair(need);',start)
s=s[:start]+'''   auto erase_failed=[&](int i){
    remove_atom(id,i);invalidate(id,i);removed++;log<<id<<" "<<i<<"\\n";
    for(auto [r,u]:roots)if(r==id&&u==i)root_removed=true;
   };
   if(atoms.size()==1){erase_failed(atoms.front());log.flush();return;}
   // Exact uncovered intervals at the first terminal parameter box.
   // Confirm every suggested failed atom in a separate ordinary query.
   auto residual=failed_leaf;vector<int> hits;
   for(int i:atoms)if(any_of(residual.begin(),residual.end(),[&](Range z){
       return z.lo<Int(i+1)*Q && Int(i)*Q<z.hi;}))hits.push_back(i);
   if(hits.empty())hits.push_back(atoms[atoms.size()/2]);
   hinted+=hits.size();
   for(int i:hits)if(present(table[id],i)&&!bit(proven,id,i)){
    Row single{{i,i+1}};
    if(prove(id,single)){register_block(id,single);hint_pass++;}
    else{erase_failed(i);hint_fail++;}
    if(root_removed)break;
   }
   log.flush();
   // Retain all non-hinted atoms for a new grouped check. Requeue instead
   // of recursively descending through many successful half-blocks.
   if(!root_removed)enqueue(id);
''' +s[end:]
s=s.replace('<<"hybrid "<<hybrid_full<<" "<<hybrid_partial<<" "<<hybrid_miss<<"\\n";','<<"hybrid "<<hybrid_full<<" "<<hybrid_partial<<" "<<hybrid_miss<<" hint "<<hinted<<" "<<hint_pass<<" "<<hint_fail<<"\\n";')
Path('hint_verify.hpp').write_text(h);Path('hint.cpp').write_text(s)
