"""Log certified handoffs without changing coverage or adoption."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
needle='''            for (int q=h.first_bin;q<=h.last_bin;++q)
                adopt(c,x.state*c.n+y.state,q,h.begin,h.end);'''
assert s.count(needle)==1
print(s.replace(needle,'''            for (int q=h.first_bin;q<=h.last_bin;++q){
                cerr << g << ' ' << k << ' ' << start << ' ' << stop
                  << ' ' << a << ' ' << b << ' ' << p.left << ' ' << p.right
                  << ' ' << x.state*c.n+y.state << ' ' << q
                  << ' ' << h.begin << ' ' << h.end << '\\n';
                adopt(c,x.state*c.n+y.state,q,h.begin,h.end);
            }'''),end='')
