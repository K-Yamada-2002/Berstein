from pathlib import Path
s=Path('conditional.cpp').read_text();p=Path('probe_conditional.cpp').read_text()
a=s.index('        // Give each pair a unique order of construction');b=s.index('\n    }\n    bool proof',a)
Path('exhaustive.cpp').write_text(s[:a]+'''        // Enumerate all left words first, then all right words. No pruning
        // just because an intermediate width ratio is outside the chart.
        if (!v) for (int a=x.first;a<x.end;a++) visit(a,v);
        for (int b=y.first;b<y.end;b++) visit(u,b);'''+s[b:]);Path('probe_allpairs.cpp').write_text(p.replace('#include "conditional.cpp"','#include "exhaustive.cpp"'))
s=s.replace('Int skipped=0;','Int skipped=0;\nvector<Int> witness;');needle='else return false;\n        Query l{i,j,sign,left';assert s.count(needle)==1;s=s.replace(needle,'''else {
            check(!need.empty(),"missing residual");
            witness={shape(sides[i],box.x.a)+shape(sides[i],box.x.b),shape(sides[j],box.y.a)+shape(sides[j],box.y.b),low+high,need[0].lo+need[0].hi};
            return false;
        }
        Query l{i,j,sign,left''');Path('trace.cpp').write_text(s);Path('probe_witness.cpp').write_text(p.replace('#include "conditional.cpp"','#include "trace.cpp"').replace('calls=skipped=0;', 'calls=skipped=0;witness.clear();').replace('<<skipped<<endl;', '<<skipped;for(auto x:witness)cout<<" "<<x;cout<<endl;'))
