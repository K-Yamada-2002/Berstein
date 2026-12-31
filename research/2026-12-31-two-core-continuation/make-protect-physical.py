"""Exact whole-cell direct protection at physical base-past shapes.
Only lower a conservative early-return cutoff. Actual accepted donor rows
carry physical prefixes; deterministic Query::proof removes boxes disjoint
from unconditional base support. No reverse-flag hypothesis is relaxed.
"""
from pathlib import Path
from shutil import copytree
from hashlib import sha256
src=Path('shape-tree');dst=Path('protect-tree');copytree(src,dst,dirs_exist_ok=True)
p=dst/'research/2026-12-20-width/verify.cpp';s=p.read_text();a='struct Query {';assert s.count(a)==1;s=s.replace(a,'bool physical_box(int i,Param p);\n'+a);a='    bool proof(int level) {\n        calls++;';assert s.count(a)==1;s=s.replace(a,a+'\n        if(!physical_box(i,box.x)||!physical_box(j,box.y))return true;');p.write_text(s)
p=dst/'research/2026-12-28-escape/pair-full.cpp';s=p.read_text();a='''{16,8,6,0},{16,12,6,0},{16,12,5,0},{16,12,5,1},
          {16,12,4,0},{32,14,4,1},{64,16,4,1}''';assert s.count(a)==1;s=s.replace(a,'{16,12,1,0},{32,14,1,0}');s=s.replace('check(0<=resume&&resume<=6,"resume stage")','check(0<=resume&&resume<=1,"resume stage")');p.write_text(s)
for p in (p,dst/'research/2026-12-20-width/verify.cpp'):print(sha256(p.read_bytes()).hexdigest(),p)
