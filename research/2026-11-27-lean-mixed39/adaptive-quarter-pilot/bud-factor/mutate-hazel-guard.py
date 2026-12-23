"""Negative controls for the executable Lean Hazel guard verifier."""
from pathlib import Path
import subprocess,sys
from tempfile import TemporaryDirectory

source=Path(sys.argv[1]).read_text().splitlines()
lean=sys.argv[2]
module=sys.argv[3]

def edit(index, field, value):
    lines=source.copy()
    tokens=lines[index*42].split()
    tokens[field]=str(value)
    lines[index*42]=" ".join(tokens)
    return lines

cases={}
lines=source.copy();lines[1]=lines[1][:-1]; cases['truncated-tree']=lines
lines=source.copy();lines[1]+='.'; cases['extra-tree-symbol']=lines
lines=source.copy();lines[1]='.'; cases['fake-leaf']=lines
cases['lowered-cap']=edit(0,5,36000000000000)
cases['altered-root']=edit(0,1,'1')
high0=int(source[0].split()[6])
cases['broken-overlap']=edit(1,5,high0+1)
cases['shortened-final']=edit(809,6,45199999999999)
cases['missing-entry']=source[:-42]
with TemporaryDirectory() as d:
    p=Path(d)/'mutated.txt'
    for label,lines in cases.items():
        p.write_text('\n'.join(lines)+'\n')
        result=subprocess.run([lean,'--run',module,str(p)],capture_output=True,text=True)
        if result.returncode==0: raise RuntimeError(f"unexpected acceptance: {label}")
        msg=(result.stdout+result.stderr).strip().splitlines()[-1]
        print(label, 'rejected:', msg)
