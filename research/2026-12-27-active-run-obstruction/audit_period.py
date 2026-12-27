"""Independent audit of literal periodic cycle and exact quadratic max.
No import from witness generator, no rank verifier executed."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from hashlib import sha256
import json,sys
p,chart,layers,hazel=map(Path,sys.argv[1:])
j=json.loads(p.read_text());P=j['period'];n=len(P)
assert sha256(chart.read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
L=chart.read_text().splitlines();N,W,D,T,Q=map(int,L[0].split());assert (N,W,D,T,Q)==(42,419,208,64,1<<40)
states=[list(map(int,l.split()))for l in L[1:1+N]]
adj=[x[:3]for x in states];m={int(i):v for i,v in json.loads(layers.read_text())['active'].items()}
literal=json.loads(hazel.read_text())['bans'];PP=P+P
assert all(w not in PP for w in literal)
i=16;active=[];ss=[]
for d in map(int,P):
 assert 0<=i<34;ss.append(i);active.append(bool(m.get(i,0)&(1<<d)));i=adj[i][d-1]
assert i==16
# cyclic, not merely one pass
maxrun=run=0;pat=set()
for k,a in enumerate(active+active):
 run=run+1 if a else 0;maxrun=max(maxrun,run)
 if run==10:pat.add((ss[(k-9)%n],''.join(P[(k-9+u)%n]for u in range(10))))
assert maxrun==10
assert sorted(pat)==sorted(tuple(v)for v in j['active10_patterns'])
old_words=[(17,'11213112313'),(17,'11312112313'),(32,'32113121123'),(32,'321121311231')]
for o,w in old_words:
 assert not any(ss[i]==o and PP[i:i+len(w)]==w for i in range(n))
def periodic(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w): a,b,c,d=b,a+b*x,d,c+d*x
 delta=(a+d)**2-4*(a*d-b*c);assert delta>0 and c>0
 return F(a-d,2*c),F(1,2*c),delta
def sign(a,b,D):
 if not a:return (b>0)-(b<0)
 if not b:return (a>0)-(a<0)
 if a>0 and b>0:return 1
 if a<0 and b<0:return -1
 if a>0:return (a*a>b*b*D)-(a*a<b*b*D)
 return (b*b*D>a*a)-(b*b*D<a*a)
values=[]
for k,digit in enumerate(map(int,P)):
 r=P[k+1:]+P[:k+1]
 l=(P[:k][::-1]+P[k:][::-1])
 a,b,E=periodic(r);c,d,F0=periodic(l);assert E==F0
 values.append((digit+a+c,b+d,E))
best=values[0];where=[0]
for i,(a,b,D) in enumerate(values[1:],1):
 assert best[2]==D
 s=sign(a-best[0],b-best[1],D)
 if s>0:best=(a,b,D);where=[i]
 elif s==0:where.append(i)
# Decimal-independent outward rational enclosures.
def bracket(a,b,D,scale):
 q=isqrt(D*scale*scale)
 if b>=0:return a+b*F(q,scale),a+b*F(q+1,scale)
 return a+b*F(q+1,scale),a+b*F(q,scale)
# The exact coefficient cancellation requires a scale exceeding the size of
# coefficients.  10^120 is more than sufficient even with long periods.
scale=10**120
lo,hi=bracket(*best,scale)
center_lo,center_hi=bracket(*values[j['center']],scale)
B_lo,B_hi=bracket(F(8311159988035657,1927537420105401),F(-339714260,1927537420105401),10,scale)
assert center_lo>F(j['center_lower'])
assert lo>B_hi-F(1,10**17)
assert hi<B_lo
assert B_lo-hi>0
def dec(v,n,up=False):
 q=v*10**n;n0=-(-q.numerator//q.denominator)if up else q.numerator//q.denominator
 return str(n0//10**n)+'.'+str(n0%10**n).zfill(n)
out=dict(period_len=n,cyclic_state_closes=True,literal_bans_checked=len(literal),old_state_aware_bans_checked=len(old_words),max_active_run=maxrun,active10_patterns=sorted(pat),periodic_centers_checked=len(values),max_center_indices=where,reported_center=j['center'],center_lower=dec(center_lo,44),center_upper=dec(center_hi,44,True),max_lower=dec(lo,44),max_upper=dec(hi,44,True),difference_Bstar_upper=dec(B_hi-lo,44,True),difference_Bstar_lower=dec(B_lo-hi,44),exact_coefficients=[str(x)for x in best],scope='Relaxed ordinary Hazel background, any further restriction specified solely by all-active words of length at least 11; not a spectral gap, not rank-realizability.')
print(json.dumps(out,indent=2))
