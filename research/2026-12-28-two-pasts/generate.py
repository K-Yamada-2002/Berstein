"""Generate the dual history derivative of the pinned single-history checker."""
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-shift"


def source():
    expected = {
        "check.cpp": "23321959c79cb72eecd06ccf57c961ed2abdb9b7fc014669bbc1f4cf5020815c",
        "history.hpp": "c89d6894e4ed3704fe073233843184ecde6afa04654c0942aba4135c639dedd3",
        "history_audit.cpp": "dc1cdea47ee2062f1b31ec3911169c0c4f39b91c21bab832dd59b87317547aa9"
    }
    for f,h in expected.items():
        if sha256((BASE/f).read_bytes()).hexdigest()!=h:
            raise ValueError(f"source changed for {f}")
    text = (BASE/"check.cpp").read_text()

    def patch(a,b):
        nonlocal text
        if text.count(a)!=1:
            raise ValueError(a)
        text = text.replace(a,b)

    patch('#include "history.hpp"','#include "two.hpp"')
    patch('bool enhanced=false;', 'int enhanced=0;')
    patch('check(n<20,"limit");','check(n<=20,"limit");')
    patch('past=int(hist.prefix.size()+1)+f.count;',
          'past=hist.extended(enhanced-1,f.count);')
    patch('argc==6,"usage: check chart rows bres lowres histories < plan"',
          'argc==7,"usage: check chart rows bres lowres short long < plan"')
    patch('    {\n        ifstream file(argv[5]);',
          '    for(int j=0;j<2;j++) {\n        ifstream file(argv[5+j]);')
    patch('hist.init(start,w,r.core);','hist.init(j,start,w,r.core);')
    patch('hist.add(id,z,h,n);','n=hist.add(j,id,z,h,n);')
    patch('if(f.rule==guarded_rule) {\n                        enhanced=true;',
          'for(int j=0;f.rule==guarded_rule && j<2;j++) {\n                        enhanced=j+1;')
    patch('                enhanced=true;\n                List job;',
          '                enhanced=1;\n                List job;')
    patch('                    enhanced=false;', '                    enhanced=0;')
    return text


if __name__=="__main__":
    print(source(),end="")
