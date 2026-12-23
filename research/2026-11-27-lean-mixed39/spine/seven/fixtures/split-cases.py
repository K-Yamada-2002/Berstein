from pathlib import Path
import re
names=[]
for j in range(8):
 name=f'SevenCase{j}';p=Path(name+'.lean');s=p.read_text()
 stop=s.index('def tree_'); after=s.index('theorem near_cases')
 before=s[:stop];hdr=before.split('\n',1)[1].rsplit('def profile',1)[0]
 base=f'SevenC{j}Base'
 Path(base+'.lean').write_text(before+f'end Berstein.SevenGuard.C{j}\n')
 pairs=re.findall(r'^def tree_.*\n^theorem case_.*\n',s[stop:after],re.M)
 assert len(pairs) in (16,20,24)
 imports=[]
 for i,at in enumerate(range(0,len(pairs),4)):
  mod=f'SevenC{j}Part{i}'
  Path(mod+'.lean').write_text('import '+base+'\n'+hdr+''.join(pairs[at:at+4])+f'end Berstein.SevenGuard.C{j}\n')
  imports.append(mod)
 p.write_text(''.join('import '+n+'\n' for n in imports)+hdr+s[after:])
 names+=[base]+imports+[name]
Path('seven-prep/modules-split.txt').write_text('\n'.join(names)+'\n')
