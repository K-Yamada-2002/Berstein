"""Create exact one-step first-return probes with narrow root parameter boxes."""
from pathlib import Path
s=Path('analysis/wave_verify_trace.hpp').read_text()
q='        int parity=sign^((x.length+y.length)&1);'
assert s.count(q)==1
s=s.replace(q,'''        if (min_digits>x.length+y.length) return;
'''+q)
q='struct Query {'
s=s.replace(q,'int min_digits=0;\n'+q)
Path('root/kernel.hpp').write_text(s)
