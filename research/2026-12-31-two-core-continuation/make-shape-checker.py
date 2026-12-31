"""Independent alternative to the ordinary full mesh checker: omit source
shape boxes disjoint from unconditional base-language physical support.
Same rank, guard, inputs and coverage predicate on every retained box.
"""
from pathlib import Path
from shutil import copytree
from hashlib import sha256
import json
src=Path('full-tree');dst=Path('shape-tree');copytree(src,dst,dirs_exist_ok=True)
x=json.load(open('base-shape-masks.json'))['masks']
code=['// Each mask bit records closed intersection with both independent outward supports.','long long empty_physical=0;','bool physical_box(int i,Param p){','check(0<=i&&i<42&&0<=p.a&&p.a<p.b&&p.b<=S,"physical box");','static const uint64_t mask[3][42]={']
for S in (16,32,64):code.append('{'+','.join(str(v)+'ULL'for v in x[str(S)]['intersection'])+'},')
code+=['};','int r=S==16?0:S==32?1:S==64?2:-1;check(r>=0,"physical mesh");','uint64_t lo=p.a==0?0:((uint64_t(1)<<p.a)-1);','uint64_t hi=p.b==64?~uint64_t(0):((uint64_t(1)<<p.b)-1);','return (mask[r][i]&(hi^lo))!=0;','}']
p=dst/'research/2026-12-25-revisable/reroute/replace.hpp';s=p.read_text();a='struct Test {';assert s.count(a)==1;s=s.replace(a,'\n'.join(code)+'\n'+a);a='      ++boxes;';assert s.count(a)==1;s=s.replace(a,a+'\n      if(!physical_box(q.i,q.box.x)||!physical_box(q.j,q.box.y)){++empty_physical;return true;}');p.write_text(s)
p=dst/'research/2026-12-28-escape/pair-full.cpp';s=p.read_text();a='    cerr<<"pair complete "<<evictions<<" memo evictions\\n";';assert s.count(a)==1;s=s.replace(a,'    cerr<<"physical excluded "<<empty_physical<<"\\n";\n'+a);p.write_text(s)
for p in (p,dst/'research/2026-12-25-revisable/reroute/replace.hpp'):print(sha256(p.read_bytes()).hexdigest(),p)
