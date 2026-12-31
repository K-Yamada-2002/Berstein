from pathlib import Path as P
import sys
oldS,newS=map(int,sys.argv[1:3]);assert newS%oldS==0
old=P(f'graft-r6-{oldS}.local.trace').read_text().splitlines()
new=P(f'graft-r6-{newS}.new.trace').read_text().splitlines()
factor=newS//oldS;seen=set();lines=[]
for l in old:
    if l.startswith('G '):key=int(l.split()[1]);assert key not in seen;seen.add(key)
    elif l.startswith('B '):
        a=l.split()
        for i in range(4,8):a[i]=str(int(a[i])*factor)
        l=' '.join(a)
    lines.append(l)
for l in new:
    if l.startswith('G '):key=int(l.split()[1]);assert key not in seen;seen.add(key)
    lines.append(l)
P(f'graft-r6-{newS}.local.trace').write_text('\n'.join(lines)+'\n')
print('accepted grafts',len(seen))
