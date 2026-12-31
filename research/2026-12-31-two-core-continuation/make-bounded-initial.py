"""Discovery/replay scheduling: conservative caps for new initial tests.
A budget refusal is appended to the exact deferred set, never counted as
coverage. Every actual positive still satisfies the same full predicate.
"""
from pathlib import Path
from shutil import copytree
from hashlib import sha256
src=Path('positive-tree');dst=Path('bounded-tree');copytree(src,dst,dirs_exist_ok=True)
p=dst/'research/2026-12-25-revisable/reroute/replace.hpp';s=p.read_text()
a='struct Test {';assert s.count(a)==1;s=s.replace(a,'''bool limit_initial=false;
Int init_pairs=0,init_boxes=0;
int box_budget=4000,pair_budget=10000;
long long budget_refused=0;
bool initial_budget(){return !limit_initial||(pairc-init_pairs<=pair_budget&&boxes-init_boxes<=box_budget);}
'''+a)
a='      ++boxes;';assert s.count(a)==1;s=s.replace(a,a+'\n      if(!initial_budget())return false;');p.write_text(s)
p=dst/'research/2026-12-28-escape/pair-full.cpp';s=p.read_text();a='            ++pairc;';assert s.count(a)==1;s=s.replace(a,a+'\n            if(!initial_budget())return false;')
a='            bool ok=replace_flag(f);';assert s.count(a)==1;s=s.replace(a,'''            limit_initial=true;init_pairs=pairc;init_boxes=boxes;
            bool ok=replace_flag(f);
            if(!ok&&!initial_budget())++budget_refused;
            limit_initial=false;''')
a='    cerr<<"positive source "<<positive_hits<<" "<<positive_add<<"\\n";';assert s.count(a)==1;s=s.replace(a,a+'\n    cerr<<"budget refused "<<budget_refused<<" "<<pair_budget<<" "<<box_budget<<"\\n";');p.write_text(s)
for p in (p,dst/'research/2026-12-25-revisable/reroute/replace.hpp'):print(sha256(p.read_bytes()).hexdigest(),p)
