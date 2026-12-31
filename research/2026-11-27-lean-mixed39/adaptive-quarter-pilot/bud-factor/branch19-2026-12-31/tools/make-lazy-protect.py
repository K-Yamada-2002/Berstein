"""Only changes untrusted search scheduling and parameter mesh; every
accepted tree must pass the independent Lean recursive checker."""
from pathlib import Path
import hashlib
src=Path('data19/protect-phase-long.cpp')
s=src.read_text()
a='void inittrack() {\n    P.resize(N);\n    for(int i=0;i<N;i++) {'
b='void inittrack_one(int i) {\n    {'
assert s.count(a)==1;s=s.replace(a,b)
a='if(!digit(i)) continue;';b='if(!digit(i)) return;'
assert s.count(a)==1;s=s.replace(a,b)
a='struct Flag {int z,side,s,i;string text;};'
b='''void ensure_tree(int i) {
 if(!tree[i].empty()) return;
 int saved=depth;depth=8;make_tree(i);inittrack_one(i);depth=saved;
}
'''+a
assert s.count(a)==1;s=s.replace(a,b)
a='isrc=ri;jsrc=rj;rank_level=rank;duty=job;'
b='ensure_tree(ri);ensure_tree(rj);\n '+a
assert s.count(a)==1;s=s.replace(a,b)
a='''check(argc==9,"usage chart rows first19 full-flags jobs cert limit cutoff");
 S=16;depth=8;load(argv[1],argv[2]);tree.resize(N);
 for(int i=0;i<N;i++)make_tree(i);
 inittrack();load_ranks(argv[3]);load_flags(argv[4]);depth=stoi(argv[7]);cutoff=stoi(argv[8]);'''
b='''check(argc==10,"usage chart rows first19 full-flags jobs cert limit cutoff shape_parts");
 S=stoi(argv[9]);check(1<=S&&S<=128,"mesh");depth=8;
 load(argv[1],argv[2]);tree.resize(N);P.resize(N);
 load_ranks(argv[3]);load_flags(argv[4]);depth=stoi(argv[7]);cutoff=stoi(argv[8]);'''
assert s.count(a)==1;s=s.replace(a,b)
out=Path('lean-current/repair/lazy-protect.cpp');out.write_text(s)
for p in (src,out):print(hashlib.sha256(p.read_bytes()).hexdigest(),p)
