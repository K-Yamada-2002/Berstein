"""Make a diagnostic copy of the pinned exact width verifier."""
from pathlib import Path
import sys
p=Path('research/2026-12-20-width/verify.cpp')
s=p.read_text()
q='struct Query {'
assert s.count(q)==1
s=s.replace(q,'''struct Capture { int row, lo, hi; };
std::vector<Capture> used_rows;
bool capture = false;
struct Query {''')
q='            erase_part(need,l,h);'
assert s.count(q)==1
s=s.replace(q,'''            if (capture && l<h && any_of(need.begin(),need.end(),
                  [&](Range r){return r.lo<h && l<r.hi;})) {
                for (int k=first; k<=last; ++k) {
                    int id=lookup(k);
                    bool rev=flip(k);
                    used_rows.push_back({id,rev?D-b:a,rev?D-a:b});
                }
            }
            erase_part(need,l,h);''')
Path(sys.argv[1] if len(sys.argv)>1 else 'wave_verify_trace.hpp').write_text(s)
