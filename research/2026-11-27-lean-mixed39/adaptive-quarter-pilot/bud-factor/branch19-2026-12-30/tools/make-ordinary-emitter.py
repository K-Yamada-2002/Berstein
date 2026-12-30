#!/usr/bin/env python3
"""Adapt the untrusted prior hybrid emitter for whole ordinary rows.
Its output needs the ordinary long-hybrid Lean checker; not a proof itself."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parents[2]/'branch19-2026-12-27/tools/hybrid-long-emitter.cpp'
s=p.read_text()
old='loadFirst(argv[6]);'
new='''check(rank_level==19,"ordinary level");
    target.resize(table.size());
    for(int id:wanted) {
        int g=id/W;
        check(!digit(g/2/N)&&!digit(g/2%N),"ordinary parent must be unmonitored");
        target[id]=table[id];
    }'''
assert s.count(old)==1
Path(sys.argv[1]).write_text(s.replace(old,new))
