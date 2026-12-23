"""Negative controls against the exact Lean span checker."""
from pathlib import Path
import subprocess
import sys

lean = sys.argv[1]
lines = Path("entry-manifest.txt").read_text().splitlines()

def mutation(name, idx, f, expected):
    a = lines.copy()
    a[idx] = f(a[idx])
    path = Path("mut-"+name+".txt")
    path.write_text("\n".join(a)+"\n")
    source = Path("MutSpan.lean")
    source.write_text(f'import AdaptiveBudSpan\n#eval runBudSpan ["rows", "{path}"]\n')
    p = subprocess.run([lean, str(source)], text=True, capture_output=True)
    assert p.returncode != 0 and expected in p.stdout+p.stderr, (name, p.stdout, p.stderr)
    print(name+": "+expected)

mutation("guard",1,lambda s:s+".","guard failed 1549")
mutation("row",0,lambda s:" ".join([*s.split()[:3],str(int(s.split()[3])+1),*s.split()[4:]]),"row failed 1549")
mutation("gap",42,lambda s:" ".join([*s.split()[:5],str(int(s.split()[5])+10),s.split()[6]]),"chain failed 1664")
mutation("geometry",0,lambda s:" ".join([str(int(s.split()[0])+1),*s.split()[1:]]),"geometry failed 1550")
mutation("height",0,lambda s:" ".join([*s.split()[:6],str(int(s.split()[6])+100000)]),"height failed 1549")
mutation("size",0,lambda s:s+" 0","entry header")
