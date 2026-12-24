from pathlib import Path
import sys
B=Path(__file__).resolve().parent/'baseline'
h=(B/'worklist_verify.hpp').read_text()
s=(B/'incremental_split.cpp').read_text()
def replace(src,a,b):
 assert src.count(a)==1,(a,src.count(a))
 return src.replace(a,b)
# Each demand may use only preferred demanded atoms for its first traversal,
# then unrestricted candidate atoms for remaining holes.
h=replace(h,'bool prefer_certified=false;','bool prefer_certified=false;\nbool prefer_hybrid=false;\nlong long hybrid_full=0,hybrid_partial=0,hybrid_miss=0;')
h=replace(h,'        visit(0,0);\n        if (need.empty()) return true;','''        if (prefer_hybrid) {
            auto before=need;
            prefer_certified=true;
            visit(0,0);
            prefer_certified=false;
            if (need.empty()) {hybrid_full++;return true;}
            // Keep the exact portion already covered by demanded bands.
            // If unchanged, the restricted pass was only an unsuccessful probe.
            bool changed=before.size()!=need.size();
            if(!changed)for(size_t i=0;i<need.size();i++)
                if(need[i].lo!=before[i].lo||need[i].hi!=before[i].hi){changed=true;break;}
            if(changed)hybrid_partial++;else hybrid_miss++;
        }
        visit(0,0);
        if (need.empty()) return true;''')
# Use only relative include from experimental private directory.
s=replace(s,'#include "../2026-12-22-batched-closure/worklist_verify.hpp"','#include "hybrid_verify.hpp"')
s=replace(s,'void remove_atom(int row,int a){','''void refresh(int id){certified[id]=bits_row(wanted,id,false);}
void remove_atom(int row,int a){''')
s=replace(s,' table[row]=move(out);',' table[row]=move(out);if(!certified.empty())refresh(row);')
s=replace(s,'  if(change)enqueue(z.row);}','  if(change){refresh(z.row);enqueue(z.row);}}')
s=replace(s,' queued.resize(table.size());reverse_deps.resize(table.size());',' queued.resize(table.size());reverse_deps.resize(table.size());certified.resize(table.size());prefer_hybrid=true;')
s=replace(s,' check(!roots.empty(),"root empty");',' check(!roots.empty(),"root empty");for(auto [rr,aa]:roots)refresh(rr);')
s=s.replace(s,'<<" elapsed "<<elapsed()<<endl;','<<" elapsed "<<elapsed()<<endl;',) if False else s
# for report use a separate line every 4096 wanted rows
s=replace(s,'  if(pops%4096==0)cout<<"pops "','  if(pops%4096==0)cout<<"hybrid "<<hybrid_full<<" "<<hybrid_partial<<" "<<hybrid_miss<<"\\n";\n  if(pops%4096==0)cout<<"pops "')
Path('hybrid_verify.hpp').write_text(h)
Path('hybrid.cpp').write_text(s)
