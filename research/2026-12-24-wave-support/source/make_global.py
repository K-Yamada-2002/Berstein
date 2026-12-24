"""Prioritize existing proofs globally before proposing new donor atoms.
Two passes per closed parameter box: scan all legal landings in the
current wanted mask (trying the already locally proved subset first if
requested), then use unrestricted remaining candidate only on residual.
The proof checker and donor capture geometry are unchanged.
"""
from pathlib import Path
h=Path('hint_verify.hpp').read_text();s=Path('filtered.cpp').read_text()
h=h.replace('vector<Row> certified;','''vector<Row> certified, proved_rows;
int global_priority=0, donor_phase=0;
bool prefer_proven=false;
long long reuse_boxes=0,reuse_complete=0,reuse_proven=0;''')
a='for (auto [l,h]:(prefer_certified?certified[id]:table[id])) {'
assert h.count(a)==1
h=h.replace(a,'for (auto [l,h]:(prefer_proven?proved_rows[id]:((prefer_certified||donor_phase==1)?certified[id]:table[id]))) {')
a='        if (prefer_hybrid && !prefer_certified) {'
assert h.count(a)==1
h=h.replace(a,'''        if(donor_phase==1 && global_priority>=2){
            bool possible=true;
            for(int k=first;k<=last;k++)if(proved_rows[lookup(k)].empty()){possible=false;break;}
            if(possible){
                prefer_proven=true;
                intersect_rows(intersect_rows,first,0,D);
                prefer_proven=false;
                if(need.empty()){reuse_proven++;return;}
            }
        }
        if (donor_phase==0 && prefer_hybrid && !prefer_certified) {''')
a='''        visit(0,0);
        if (need.empty()) return true;
        // The order'''
assert h.count(a)==1
h=h.replace(a,'''        if(global_priority){
            donor_phase=1;reuse_boxes++;visit(0,0);
            if(need.empty()){donor_phase=0;reuse_complete++;return true;}
            donor_phase=2;visit(0,0);donor_phase=0;
        }else visit(0,0);
        if (need.empty()) return true;
        // The order''')
s=s.replace('#include "hint_verify.hpp"','#include "global_verify.hpp"')
a='void refresh(int id){certified[id]=bits_row(wanted,id,false);}'
assert s.count(a)==1
s=s.replace(a,'''void refresh_proven(int id){if(global_priority>=2)proved_rows[id]=bits_row(proven,id,false);}
void refresh(int id){certified[id]=bits_row(wanted,id,false);refresh_proven(id);}''')
a='setbit(proven,row,a);proved_atoms++;}'
assert s.count(a)==1
s=s.replace(a,a+'\n refresh_proven(row);')
a='clearbit(proven,b.row,a);proved_atoms--;}\n  enqueue(b.row);'
assert s.count(a)==1
s=s.replace(a,'clearbit(proven,b.row,a);proved_atoms--;}\n  refresh_proven(b.row);\n  enqueue(b.row);')
a=' queued.resize(table.size());reverse_deps.resize(table.size());certified.resize(table.size());prefer_hybrid=true;'
assert s.count(a)==1
s=s.replace(a,a+'''
 if(const char*p=getenv("BERSTEIN_PRIORITY"))global_priority=stoi(p);
 check(0<=global_priority&&global_priority<=2,"global priority");
 if(global_priority>=2)proved_rows.resize(table.size());
''')
a=' while(!pending.empty()&&elapsed()<seconds){'
assert s.count(a)==1
s=s.replace(a,''' long long popcap=getenv("BERSTEIN_MAX_POPS")?stoll(getenv("BERSTEIN_MAX_POPS")):0;
 while(!pending.empty()&&elapsed()<seconds&&(!popcap||pops<restored_pops+popcap)){''')
a='  if(pops%4096==0)cout<<"hybrid "'
assert s.count(a)==1
s=s.replace(a,'''  if(pops%4096==0&&global_priority)cout<<"reuse "<<reuse_boxes<<" "<<reuse_complete<<" "<<reuse_proven<<endl;
'''+a)
Path('global_verify.hpp').write_text(h);Path('global.cpp').write_text(s)
