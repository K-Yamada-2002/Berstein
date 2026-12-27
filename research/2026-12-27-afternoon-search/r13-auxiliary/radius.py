from pathlib import Path
import json,sys
a=Path(sys.argv[1]).resolve();p=Path(sys.argv[2]).resolve();m=json.load(open(p/'map.json'))['old_map'];assert len(m)==56

def read(p):
 s=Path(p).read_text().splitlines();n,w,d,t,q=map(int,s[0].split());e=[list(map(int,l.split()[:3]))for l in s[1:n+1]];z=list(map(int,s[n+2].split()));assert len(z)==n;return e,z
O,OP=read(a/'old.chart');E,P=read(p/'chart');assert len(E)==len(m)
# A direct copy of an old row can be invoked conditionally if every old
# move of total depth<=8 has corresponding new literal extension, and
# all its destination normalizations and parent shape domains match.
# This is a sufficient all-move criterion, not a proof of full closure.
base={i for i,j in enumerate(m) if j>=0};bad={}
def zero_close(ok):
 ok=set(ok)
 while True:
  rem={i for i in ok if OP[m[i]]>=0 and (P[i]<0 or m[P[i]]!=OP[m[i]] or P[i] not in ok)}
  if not rem:return ok
  ok-=rem
hist=[zero_close(base)] # terminal zero-digit restriction is allowed at full depth
for d in range(1,13):
 ok=set()
 for i in base:
  j=m[i];reason=[]
  for a,t in enumerate(O[j],1):
   if t<0:continue
   v=E[i][a-1]
   if v<0 or m[v]!=t or v not in hist[-1]:reason.append(a)
  if not reason:ok.add(i)
  else:bad[(i,d)]=reason
 # Terminal zero choices must be matched whenever the old row allows one.
 while True:
  rem={i for i in ok if OP[m[i]]>=0 and (P[i]<0 or m[P[i]]!=OP[m[i]] or P[i] not in ok)}
  if not rem:break
  ok-=rem
 hist.append(ok)
# Also a weak radius excluding zero menus, to distinguish actual digit-change from restriction alias.
hist2=[base.copy()]
for d in range(1,13):
 hist2.append({i for i in base if all(t<0 or (E[i][a]>=0 and m[E[i][a]]==t and E[i][a] in hist2[-1]) for a,t in enumerate(O[m[i]]))})
r={'matched':len(base),'strong_radius':[len(x)for x in hist],'digit_radius':[len(x)for x in hist2],'root_pair':[16,7], 'root_strong_radii':[max(d for d,x in enumerate(hist)if i in x)for i in [16,7]],'root_digit_radii':[max(d for d,x in enumerate(hist2)if i in x)for i in [16,7]], 'safe8':sorted(hist[8]),'digit8':sorted(hist2[8])}
print(json.dumps(r));(p/'radius-corrected.json').write_text(json.dumps(r,indent=2)+'\n')

(p/'safe8-corrected.txt').write_text(''.join(str(i)+'\n'for i in r['safe8']))
