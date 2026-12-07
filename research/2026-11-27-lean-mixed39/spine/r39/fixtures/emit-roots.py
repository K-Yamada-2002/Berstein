from pathlib import Path
import runpy,sys,json
from fractions import Fraction as Q
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d/'fixtures'))
from direct_cert import source,interp
old=runpy.run_path(str(d/'fixtures'/'emit-lean.py'))
chart,box=old['chart'],old['box']
n,lo,pairs,ext,sides,calc,data,bits=source(d.parent/'r39-data')
cases=json.loads((d/'guards.json').read_text())
L=['import R39Ready','namespace Berstein.R39Guard',
   'open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree Berstein.GuardedFamily',
   'set_option maxRecDepth 9000','set_option maxHeartbeats 0']
for fi,k in [('original-chain.json',39),('graft-chain.json',42)]:
 e=json.loads((d/fi).read_text())
 floor=Q(next(x['cap'] for x in cases if x['which']==k))
 upper=Q(e['upper'])
 idx=[]
 for i,(a,b,l,r,g,bin,x,offset,y) in enumerate(reversed(e['chain'])):
  if Q(b)<floor:continue
  p=max(Q(a),floor);q=Q(b)
  lookup=[j for j,v in enumerate(cases) if v['which']==k and l.startswith(v['root'].split('/')[0]) and r.startswith(v['root'].split('/')[1])]
  assert lookup,(l,r,k)
  j=lookup[0]
  assert offset==(g*281+bin-lo)*32+x,(g,bin,x,offset)
  details=data(l,r,g,bin-lo,x,y)
  X,Y,_,bins,_=calc(l,r,g)
  symmetric = not (bin-lo in bins) and l==r and g//n==g%n and details['cut'][0]<=1<=details['cut'][1]
  if symmetric:
   print('symmetric entry',k,i,l,bin)
  if not ((symmetric or bin-lo in bins) and interp(X[1],Y[1],Q(x,32))<=p<=q<=interp(X[0],Y[0],Q(y+1,32))):
   print('rounding',k,i,l,r,bin,bins,x,y,float(p-interp(X[1],Y[1],Q(x,32))),float(interp(X[0],Y[0],Q(y+1,32))-q))
   p=max(p,interp(X[1],Y[1],Q(x,32)))
   q=min(q,interp(X[0],Y[0],Q(y+1,32)))
   assert (symmetric or bin-lo in bins) and p<=q,(k,i)
  assert all(bits(g,bin-lo)[x:y+1])
  ident=f'{k}_{i}'
  L.extend([f'def chart{ident} : Chart :=\n{chart(details)}',
            f'def root{ident} : RootBand := ⟨chart{ident}, {box((p,q))}⟩',
            f'def graft{ident} : Graft := ⟨profileOf .c{j}, root{ident}⟩',''])
  idx.append((ident,j))
 L.extend([f'def span{k} : QBounds := {box((floor,upper))}',
             f'def roots{k} : List Graft := [{", ".join("graft"+p for p,j in idx)}]',
             f'theorem proof{k} (b : Graft) (hb : b ∈ roots{k}) : Ready b.profile := by',
             f'  simp [roots{k}] at hb',
             '  rcases hb with '+ ' | '.join('rfl' for _ in idx)])
 for _,j in idx:L.append(f'  · exact readyOf .c{j}')
L.append('end Berstein.R39Guard')
Path('R39Roots.lean').write_text('\n'.join(L)+'\n')
