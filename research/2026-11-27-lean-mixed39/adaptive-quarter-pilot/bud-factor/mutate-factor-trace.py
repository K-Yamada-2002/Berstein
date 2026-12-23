"""Small deterministic failures of the fixed trace, not new searches."""
from pathlib import Path
import subprocess,sys,tempfile,json
p=Path(sys.argv[1]); lines=p.read_text().splitlines()
first=next(i for i,v in enumerate(lines) if v.startswith('D '))
# first split is followed by first child box. Corrupt partition by shrinking
# the child's box; this may fail at a donor or at the partition itself.
split=lines.index('S')
changes={}
x=lines[first].split(); x[1]='0';changes['illegal_digit']=(first,' '.join(x))
x=lines[first].split(); x[-2]='0';changes['false_projection']=(first,' '.join(x))
x=lines[first].split();x[5]='-16';x[6]='-16';changes['false_ratio']=(first,' '.join(x))
x=lines[split+1].split(); x[4]=x[5];changes['invalid_box']=(split+1,' '.join(x))
# Change the initial coverage rather than the donor data.
x=lines[1].split();x[-2]=str(int(x[-2])+1);changes['bad_root_need']=(1,' '.join(x))
result={}
with tempfile.TemporaryDirectory() as tmp:
 for name,(n,replacement) in changes.items():
  copy=lines[:];copy[n]=replacement
  path=Path(tmp)/'trace';path.write_text('\n'.join(copy)+'\n')
  command = [sys.executable,'-B',str(Path(__file__).with_name('replay-factor-trace.py')),str(path)]
  if len(sys.argv)>2: command=[sys.argv[2],'--run','AdaptiveBudTraceCheck.lean','rows','chart',str(path)]
  r=subprocess.run(command,text=True,capture_output=True)
  assert r.returncode==2,(name,r.stdout,r.stderr)
  result[name]=r.stderr.strip()
print(json.dumps(result,sort_keys=True,indent=2))
