"""Reject representative malformed or false selected proof trees.
A selected trace is also rejected in full-table mode."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
lean,module,rows,chart,trace,ids=sys.argv[1:]
source=Path(trace).read_text().splitlines()
assert source[0].startswith("R ") and source[1].startswith("B ")
cases={}
x=source.copy(); x[0]="R 0"; cases["wrong-row"]=x
x=source.copy(); i=next(i for i,t in enumerate(x) if t.startswith("D "))
t=x[i].split(); t[8]="209"; x[i]=" ".join(t); cases["invalid-band"]=x
x=source.copy(); i=next(i for i,t in enumerate(x) if t.startswith("D "))
t=x[i].split(); t[9]="0"; x[i]=" ".join(t); cases["inflated-cover"]=x
cases["truncated"]=source[:-1]
cases["extra-row"]=source+source
with TemporaryDirectory() as d:
    f=Path(d)/"trace"
    for name,lines in cases.items():
        f.write_text("\n".join(lines)+"\n")
        r=subprocess.run([lean,"--run",module,rows,chart,str(f),ids,"16","selected-cached"],capture_output=True,text=True)
        if r.returncode==0: raise RuntimeError(f"unexpected acceptance: {name}")
        reason=(r.stdout+r.stderr).strip().splitlines()[-1]
        print(name,"rejected:",reason)
    r=subprocess.run([lean,"--run",module,rows,chart,trace,ids,"16","full-cached"],capture_output=True,text=True)
    if r.returncode==0: raise RuntimeError("selected rows passed full mode")
    print("selected-as-full rejected:",(r.stdout+r.stderr).strip().splitlines()[-1])
