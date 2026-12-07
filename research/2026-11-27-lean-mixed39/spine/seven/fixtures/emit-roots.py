from pathlib import Path
import runpy,sys,json
from fractions import Fraction as Q
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d/'fixtures'))
from direct_cert import source,interp
old=runpy.run_path(str(d/'fixtures'/'emit-lean.py'))
chart,box=old['chart'],old['box']
n,lo,pairs,ext,sides,calc,data,bits=source(d.parent/'seven-data')
gg=json.loads((d/'guards.json').read_text())
profiles=list(gg['profiles'])
e=json.loads((d/'original-chain.json').read_text())
floor=Q('4.44537')
upper=Q(e['upper'])
idx=[]
L=['import SevenReady','namespace Berstein.SevenGuard',
   'open Berstein.RootBridge Berstein.DirectChart Berstein.GuardTree Berstein.GuardedFamily',
   'set_option maxRecDepth 8000','set_option maxHeartbeats 0']
for i in reversed(range(len(e['chain']))):
 a,b,l,r,g,bin,x,offset,y=e['chain'][i]
 if Q(b)<floor: continue
 p=max(Q(a),floor);q=min(Q(b),upper)
 key=gg['assignment'][str(i)]
 j=profiles.index(key)
 assert offset==(g*281+bin-lo)*32+x
 details=data(l,r,g,bin-lo,x,y)
 X,Y,_,bins,_=calc(l,r,g)
 sym=l==r and g//n==g%n and details['cut'][0]<=1<=details['cut'][1]
 A,Z=interp(X[1],Y[1],Q(x,32)),interp(X[0],Y[0],Q(y+1,32))
 if p<A or q>Z: print('dyadic rounding correction', i,float(A-p),float(q-Z))
 p=max(p,A);q=min(q,Z)
 assert (bin-lo in bins or sym) and p<=q,(i,l,r,bin,bins)
 assert all(bits(g,bin-lo)[x:y+1])
 L += [f'def chart{i} : Chart :=\n{chart(details)}',
       f'def root{i} : RootBand := ⟨chart{i}, {box((p,q))}⟩',
       f'def graft{i} : Graft := ⟨profileOf .c{j}, root{i}⟩','']
 idx.append((i,j))
L += [f'def span : QBounds := {box((floor,upper))}',
      'def roots : List Graft := ['+', '.join(f'graft{i}' for i,_ in idx)+']',
      'theorem proofs (b : Graft) (hb : b ∈ roots) : Ready b.profile := by',
      '  simp [roots] at hb',
      '  rcases hb with '+ ' | '.join('rfl' for _ in idx)]
for _,j in idx:L.append(f'  · exact readyOf .c{j}')
L.append('end Berstein.SevenGuard')
Path('SevenRoots.lean').write_text('\n'.join(L)+'\n')
