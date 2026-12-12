from pathlib import Path
import sys
p,q=map(Path,sys.argv[1:]);s=p.read_text()
site='   if 2*y<=3*x:expected.add((i,j,0))'
assert s.count(site)==1
s=s.replace(site,'   if y<=F(m["balance"]["ratio"])*x:expected.add((i,j,0))')
q.write_text(s)
