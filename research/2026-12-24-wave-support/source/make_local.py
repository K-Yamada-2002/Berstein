from pathlib import Path
h=Path('hybrid_verify.hpp').read_text()
s=Path('hybrid.cpp').read_text()
assert h.count('        intersect_rows(intersect_rows,first,0,D);')==1
h=h.replace('        intersect_rows(intersect_rows,first,0,D);','''        if (prefer_hybrid && !prefer_certified) {
            bool possible=true;
            for(int k=first;k<=last;k++)if(certified[lookup(k)].empty()){possible=false;break;}
            if(possible) {
                prefer_certified=true;
                intersect_rows(intersect_rows,first,0,D);
                prefer_certified=false;
                if(need.empty()){hybrid_full++;return;}
            }else hybrid_miss++;
        }
        intersect_rows(intersect_rows,first,0,D);''')
start=h.index('        if (prefer_hybrid) {\n            auto before=need;')
end=h.index('        visit(0,0);\n        if (need.empty()) return true;',start)
h=h[:start]+h[end:]
s=s.replace('#include "hybrid_verify.hpp"','#include "local_verify.hpp"')
Path('local_verify.hpp').write_text(h);Path('local.cpp').write_text(s)
