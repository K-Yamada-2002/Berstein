from pathlib import Path
import re
p=Path('R39Case5.lean');s=p.read_text()
stop=s.index('def tree_plus')
after=s.index('theorem near_cases')
base=s[:stop]
d=Path('R39C5Base.lean')
d.write_text(base+'end Berstein.R39Guard.C5\n')
pairs=re.findall(r'^def tree_.*\n^theorem case_.*\n',s[stop:after],re.M)
assert len(pairs)==34
names=[]
for i,at in enumerate(range(0,len(pairs),4)):
 n=f'R39C5Part{i}'
 Path(n+'.lean').write_text('import R39C5Base\n'+base.split('\n',1)[1].rsplit('def profile',1)[0]+''.join(pairs[at:at+4])+'end Berstein.R39Guard.C5\n')
 names.append(n)
p.write_text(''.join('import '+n+'\n' for n in names)+base.split('\n',1)[1].rsplit('def profile',1)[0]+s[after:])
