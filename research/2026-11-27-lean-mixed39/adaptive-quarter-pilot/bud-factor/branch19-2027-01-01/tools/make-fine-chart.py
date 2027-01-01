from pathlib import Path
import re, fractions, math, hashlib
F=fractions.Fraction
base=Path('rank127/state/chart')
lean=Path('leanrepo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelChart.lean')
old=base.read_text().splitlines()
n,w,d,t,q=map(int,old[0].split())
Q=2**48
sc=Q//q
assert q*sc==Q and n==42
lines=[f'{n} {w} {d} {t} {Q}']
rows=[l for l in lean.read_text().splitlines() if l.startswith('  ⟨[')]
assert len(rows)==n
for i,row in enumerate(rows):
    a=list(map(int,old[i+1].split()))
    quads=re.findall(r'⟨\(([^()]*)\), \(([^()]*)\), (\d+), \(([^()]*)\), \(([^()]*)\)⟩',row)
    assert len(quads)==2
    ends=[]
    for aa,bb,rr,ll,hh in quads:
        aa,bb,ll,hh=map(F,(aa,bb,ll,hh));rr=int(rr)
        assert 0<=ll<=hh and ll*ll<=rr<=hh*hh
        lo,hi=sorted([aa+bb*ll,aa+bb*hh])
        ends.extend([math.floor(lo*Q),math.ceil(hi*Q)])
    assert 0<ends[0]<=ends[1]<ends[2]<=ends[3]<Q
    assert all(a[5+2*j]*sc<=ends[2*j]<=ends[2*j+1]<=a[6+2*j]*sc for j in range(2))
    lines.append(' '.join(map(str,a[:3]+[x*sc for x in a[3:5]]+ends)))
# Cuts may occupy one or multiple lines; scale exactly first W*T+1 tokens, leave restriction indices.
tokens=' '.join(old[n+1:]).split()
m=w*t+1
assert len(tokens)==m+n or len(tokens)==m+2*n
lines.append(' '.join(str(int(x)*sc) for x in tokens[:m]))
lines.append(' '.join(tokens[m:]))
Path('jan1-fine/chart48').write_text('\n'.join(lines)+'\n')
print('chart',hashlib.sha256(Path('jan1-fine/chart48').read_bytes()).hexdigest())
