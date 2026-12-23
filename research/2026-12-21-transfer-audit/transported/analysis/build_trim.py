"""Generate a dependency observer, leaving the verifier's erasures untouched."""
from pathlib import Path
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
s=s.replace(q,'''            if (capture && l<h) {
                auto left = [&](int z) {
                    return project(knot(x1,z,true),knot(y1,z,true),true);
                };
                auto right = [&](int z) {
                    return project(knot(x0,z,false),knot(y0,z,false),false);
                };
                for (Range p:need) {
                    Int lo=max(l,p.lo), hi=min(h,p.hi);
                    if (lo>=hi) continue;
                    int A=a, B=b;
                    // Last knot with inner left <= requested start.
                    while (A+1<B) {
                        int z=A+(B-A)/2;
                        if (left(z)<=lo) A=z; else B=z;
                    }
                    int C=A, E=b;
                    // First knot after A with inner right >= requested end.
                    while (C+1<E) {
                        int z=C+(E-C)/2;
                        if (right(z)>=hi) E=z; else C=z;
                    }
                    check(left(A)<=lo && hi<=right(E),"clipping lost cover");
                    for (int k=first; k<=last; ++k) {
                        int id=lookup(k);
                        bool rev=flip(k);
                        used_rows.push_back({id,rev?D-E:A,rev?D-A:E});
                    }
                }
            }
            erase_part(need,l,h);''')
Path('analysis/wave_verify_trace.hpp').write_text(s)
