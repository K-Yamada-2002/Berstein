"""Probe whether the standard width verifier missed a finite donor."""
from pathlib import Path
s=Path('research/2026-12-20-width/verify.cpp').read_text()
q='        if (last<W*F && (!v || Wide(Q)*x0.width().hi <'
beg=s.index(q)
end=s.index('\n    }',beg)
base=s[beg:end]
s=s[:beg]+'''        if(tactic==0) {
'''+base+'''
        }else {
            // Enumerate every pair exactly once: finish the left prefix
            // before beginning the right. Width eligibility is enforced
            // only at donation, not arbitrarily during descent.
            if(!v) for(int a=x.first;a<x.end;a++) visit(a,v);
            for(int b=y.first;b<y.end;b++) visit(u,b);
        }
'''+s[end:]
q='struct Query {'
s=s.replace(q,'int tactic=0;\n'+q)
Path('trace/alternate.hpp').write_text(s)
