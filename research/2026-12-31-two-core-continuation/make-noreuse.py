from pathlib import Path
from hashlib import sha256
s=Path('pair-supplement.cpp').read_text()
a='      if(!q.need.empty()){\n          int prev=depth;depth=8;reuse_old=true;';assert s.count(a)==1;s=s.replace(a,'      if(false && !q.need.empty()){\n          int prev=depth;depth=8;reuse_old=true;')
p=Path('pair-supp-noreuse.cpp');p.write_text(s);print(sha256(p.read_bytes()).hexdigest(),p)
