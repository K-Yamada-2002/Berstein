"""Remap old chart/rows with optional unions, produce broad (outer-hull)
new bridge rows. Preserve existing masks exactly unless explicitly unioning
a prior wanted/extra mask. Any old deletion remap is separate.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse,json
P=argparse.ArgumentParser();P.add_argument('bridge',type=Path);P.add_argument('old_chart',type=Path);P.add_argument('old_rows',type=Path);P.add_argument('out',type=Path);P.add_argument('--extra',action='append',default=[],type=Path);P.add_argument('--new-full',action='store_true');a=P.parse_args();a.out.mkdir(exist_ok=True)
b=a.bridge
old=list(map(int,a.old_chart.read_text().split()));v=list(map(int,(b/'chart').read_text().split()))
N,W,D,T,Q=old[:5];NN,w,d,t,q=v[:5];assert N in (53,57) and NN in (57,58) and N<NN and (W,w,T,t,Q,q)==(419,419,64,64,1<<40,1<<40)
# Verify D-only scaling of original chart; old rows identical in shape and
# endpoint fields and all old transitions except missing state35 digit1.
for i in range(N):
 r=old[5+9*i:5+9*(i+1)];s=v[5+9*i:5+9*(i+1)]
 assert r[3:]==s[3:]
 assert r[:3]==s[:3]or (i==35 and r[0]==-1 and s[0]==53 and r[1:3]==s[1:3]) or (i==18 and r[2]==-1 and s[2]==57 and r[:2]==s[:2])
cuts=old[5+9*N:5+9*N+W*T+1];assert cuts==v[5+9*NN:5+9*NN+W*T+1] and old[-N:]==v[-NN:-NN+N]
v[2]=D
with (a.out/'chart').open('w')as f:
 print(*v[:5],file=f)
 for i in range(NN):print(*v[5+9*i:5+9*(i+1)],file=f)
 print(*cuts,file=f);print(*v[-NN:],file=f)
for name in ('geometry.mask','shape.mask','state-map.json','changed-shapes.json'):
 (a.out/name).write_bytes((b/name).read_bytes())
rows=[v[5+9*i:5+9*(i+1)]for i in range(NN)]
# Compute exact rational outer tail extrema for newly inserted bridge
# states, using old endpoint enclosures at all return states.
hull=[(F(r[5],Q),F(r[8],Q))for r in rows[:N]]
for i in range(N,NN):hull.append(None)
for i in reversed(range(N,NN)):
 vals=[(1/(d+hull[j][1]),1/(d+hull[j][0]))for d,j in enumerate(rows[i][:3],1)if j>=0]
 hull[i]=(min(x[0]for x in vals),max(x[1]for x in vals))
def norm(x,m,M,r):return (x-m)/(M-m)*(1+r*M)/(1+r*x)
axis=[(0,Q)for _ in range(N)]
for i in range(N,NN):
 r=rows[i];m0,m1,M0,M1=[F(x,Q)for x in r[5:]]
 a0,a1=hull[i]
 lo=max(F(0),norm(a0,m1,M1,F(r[3],Q)));hi=min(F(1),norm(a1,m0,M0,F(r[4],Q)))
 assert lo<hi
 axis.append((lo.numerator*Q//lo.denominator,-(-hi.numerator*Q//hi.denominator)))
def new_row(i,j,sg,k):
 if a.new_full:return f'0 {D}\n',D
 x,X=axis[i];y,Y=axis[j]
 if sg:y,Y=Q-Y,Q-y
 r0,r1=cuts[k*T],cuts[(k+1)*T]
 l=min((Q*x+r*y)//(Q+r)for r in(r0,r1));h=max(-(-(Q*X+r*Y)//(Q+r))for r in(r0,r1))
 lo=-(-l*D//Q);hi=h*D//Q
 return (f'{lo} {hi}\n',hi-lo)if lo<hi else ('\n',0)
def runs(line):
 x=list(map(int,line.split()));assert len(x)%2==0
 return list(zip(x[::2],x[1::2]))
def union(rs):
 z=[]
 for a,b in sorted(rs):
  assert 0<=a<b<=D
  if z and a<=z[-1][1]:z[-1]=(z[-1][0],max(z[-1][1],b))
  else:z.append((a,b))
 return ''.join(f'{a} {b} 'for a,b in z)+'\n',sum(b-a for a,b in z)
f=a.old_rows.open();extras=[p.open()for p in a.extra];oldAtoms=newAtoms=oldRows=newRows=0
with (a.out/'rows').open('w')as g:
 for i in range(NN):
  for j in range(NN):
   for sg in (0,1):
    for k in range(W):
     if i<N and j<N:
      line=next(f);rs=runs(line)
      if extras:
       for x in extras:rs+=runs(next(x))
       line,n=union(rs)
      else:n=sum(y-x for x,y in rs)
      oldRows+=1;oldAtoms+=n;g.write(line)
     else:
      line,n=new_row(i,j,sg,k);newRows+=1;newAtoms+=n;g.write(line)
assert f.read()==''and all(x.read()==''for x in extras)
print(json.dumps(dict(D=D,old_rows=oldRows,new_extra_rows=newRows,old_atoms=oldAtoms,new_extra_atoms=newAtoms,bridge_axis=axis[N:])))
