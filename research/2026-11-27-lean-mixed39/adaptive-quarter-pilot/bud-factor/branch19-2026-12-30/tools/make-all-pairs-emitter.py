#!/usr/bin/env python3
"""Untrusted alternative traversal: visit each viable pair of finite
arms once, rather than require one width-based construction order.
The independent native checker is unchanged."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parents[2]/'branch19-2026-12-27/tools/hybrid-long-emitter.cpp'
s=p.read_text()
a='    Pieces need;\n    // For upper=true'
b='    Pieces need;\n    std::set<std::pair<int,int>> visited;\n    // For upper=true'
assert s.count(a)==1
s=s.replace(a,b)
a='    void visit(int u,int v) {\n        if (need.empty()) return;'
b='    void visit(int u,int v) {\n        if (need.empty() || !visited.insert({u,v}).second) return;'
assert s.count(a)==1;s=s.replace(a,b)
a='''        if (last<W*F && (!v || Wide(Q)*x0.width().hi <
                        Wide(low)*tree[j][y.prev].segments[box.y.a].width().hi)) {'''
b='''        if (last<W*F) {'''
assert s.count(a)==1;s=s.replace(a,b)
a='''        if (first>=-W*F && (!u || Wide(low)*y0.width().hi <=
                           Wide(Q)*tree[i][x.prev].segments[box.x.a].width().hi)) {'''
b='''        if (first>=-W*F) {'''
assert s.count(a)==1;s=s.replace(a,b)
Path(sys.argv[1]).write_text(s)
