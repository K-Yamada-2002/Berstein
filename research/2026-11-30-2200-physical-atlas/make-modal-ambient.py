"""Retain fixed vs guarded relaxed tail coordinates on the same short digit paths."""
from pathlib import Path
import sys
p,q=sys.argv[1:];s=Path(p).read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('sources=list(map(set,sources)); ambient=set.intersection(*sources)','sources=list(map(set,sources)); ambient=set.intersection(*sources); sources.append(ambient)')
sub('for m in (0,1) for s in sorted(live[m])','for m in (0,1,2) for s in sorted(live[m])')
sub('E=[(u,0) for u in base]+[(u,1) for u in S] # identical coordinates in both comparisons','E=[(u,0) for u in base]+[(u,j) for j in (1,2) for u in S]')
sub('d=(s+u)[-2:];new=m^other;k=ix.get((new,d,(p+len(u))%2))','d=(s+u)[-2:]; new=((0,1,2),(1,0,2),(2,0,1))[m][other];k=ix.get((new,d,(p+len(u))%2))')
sub('if (other and not switch) or k is None or not good(sources[m],s+u):','if (not switch and (m==2 or new==2)) or k is None or not good(sources[m],s+u):')
# Remove guarded identity switches in disabled ambient coordinates only:
# identity still exists on ambient rows so input shape is valid and its atoms can be zeroed.
sub('(not switch and (m==2 or new==2))','(not switch and m!=new and (m==2 or new==2))')
sub('trans+=1;sw+=other','trans+=1;sw+=int(other!=0)')
Path(q).write_text(s)
