"""A bounded exploratory chart centered at the legal all-2 past."""
from pathlib import Path
import json
import subprocess
import sys
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart, UNIT
here=Path(__file__).resolve().parent
base=Path('research/2026-12-20-width')
mode= int(sys.argv[1])
out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=False)
b=json.loads((here/'dim-short.json').read_text())['short13']['bans']
m,s={0:(1,()),1:(1,('1','2','21','22')),2:(2,())}[mode]
c=Chart(tuple(b),24,96,'1.5',memory=m,split=s,group='23+12')
c.write(out/'chart',40)
with (out/'sample').open('w') as f:
    print(c.n,UNIT,file=f)
    for i,(a,b,d) in enumerate(zip(c.edges,c.shapes,c.ends)):
        word=''.join(map(str,c.reps[i])) if i<len(c.reps) else '-'
        print(*a,*b,*d,word,c.partial[i],file=f)
    print(*c.second,file=f)
src=base/'search/discover.cpp'
subprocess.run(['c++','-O3','-std=c++20',str(src),'-o',str(out/'discover')],check=True)
subprocess.run([str(out/'discover'),str(out/'sample'),'24','1.5','96','7','16','96','240','0','6','18','1',
                str(out/'rows'),'stage','0','unused'],check=True)
i=c.index[c.key((2,)*10)]; row=2*(i*c.n+i)*24+23
a=tuple(map(int,(out/'rows').read_text().splitlines()[row].split()))
with (out/'seeds').open('w') as f:
    for l,u in zip(a[::2],a[1::2]):
        l,u=max(45,l),min(49,u)
        if l<u:print(row,0,1,l,u,file=f)
print('chart states',c.n,'hub',i,'row',row,'shape',c.shapes[i],'candidate',a)
