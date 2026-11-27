"""Select physical chain using independently established cap on root subsets.
Mask closure is not asserted by this script."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
src,mode=sys.argv[1:3]
lo=F({'golden':'4.235975','five':'4.46467619','five-one':'4.46467619','seven':'4.44537','seven-narrow':'4.45827'}.get(mode,'4.468395306'))
top0=top=F({'golden':'4.236318','five':'4.468395306','five-one':'4.468395306','seven':'4.468395306','seven-narrow':'4.45832'}.get(mode,'4.47197'))
X=json.loads(Path(src).read_text())
def good(row):
 if mode=='golden':return True
 a,b=row[2:4]
 if mode in ('one','five-one'):return a.startswith('1221') and b.startswith('1332') or a.startswith('1332') and b.startswith('1221')
 if mode=='capped':
  from guard import cap
  return cap(['313','312131213'],a,b,False,max(F(row[0]),lo))<=F(row[0])
 return True
E=sorted([(F(w[0]),F(w[1]),w) for w in X if good(w)])
rows=[]
while top>lo:
 r=next(((a,b,z) for a,b,z in E if a<top<=b),None)
 if r is None:break
 a,b,z=r;top=a;rows.append(z);print(float(a),float(b),*z[2:],flush=True)
print('left',float(top),'from',float(top0),'rows',len(rows),'eligible',len(E))
if len(sys.argv)>3:
 Path(sys.argv[3]).write_text(json.dumps({'upper':str(top0),'chain':rows,'guard_floor':str(top)},indent=2)+'\n')
