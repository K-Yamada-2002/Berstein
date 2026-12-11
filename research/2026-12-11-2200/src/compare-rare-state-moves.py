"""Inspect the exact frozen rows near the stock-observed child failure."""
from pathlib import Path
import json,runpy,sys
read=runpy.run_path('quotient-screen.py',run_name='exact_reader')['read']
A,B,C=(read(z)for z in sys.argv[1:4])
def side(x,i):return x[2][i]
M,L,R=A[3],B[3],C[3]
assert M['ext']==L['ext']==R['ext']
E=M['ext'];left,right=divmod(5687,len(L['geometry']))
oldL,sL=L['copied_base_states'][left]
oldR,sR=L['copied_base_states'][right]
assert len(M['geometry'])==126 and sR
def dropped(a,b,i,j):
 u=side(a,i)[1];v=side(b,j)[1]
 return sorted(E[k]for k,(x,y)in enumerate(zip(u,v))if x is not None and y is None)
old=dropped(A,B,oldR,right)
N=R['additional_bans'][-1]
suffix=[N[:i]for i in range(len(N))]
new=[]
for x in ('1','2','3'):
 p=x+sR
 assert N not in p
 s=max((u for u in suffix if p.endswith(u)),key=len)
 ids=[i for i,ab in enumerate(R['copied_base_states'])if ab==[oldR,s]]
 if not ids:continue
 assert len(ids)==1
 j=ids[0];lost=set(dropped(A,C,oldR,j))
 new.append(dict(predecessor_digit=x,new_state=j,new_suffix=s,old_lost_but_legal_now=[w for w in old if w not in lost]))
print(json.dumps(dict(failing_geometry=5687,old_state=right,old_prefix=sR,
 prior_b18_state=oldR,old_dropped_labels=old,preserving_geometry_cases=new),indent=2))
