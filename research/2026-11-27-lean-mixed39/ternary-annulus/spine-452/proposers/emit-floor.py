"""Propose charts without changing the archived row addresses or bans."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from runpy import run_path
c=Path(sys.argv[1]); ns='Berstein.Floor'+c.name.title()
a=c.name=='atomic'; target=Q('4.47197' if a else '4.468395306'),Q('4.47214' if a else '4.47197')
sys.path.insert(0,str(c)); from direct_cert import source,interp
X=run_path(str(c/'emit-lean.py')); box,chart=X['box'],X['chart']
n,lo,_,_,_,calc,data,bits=source(c)
chains=json.loads((c/'chain.json').read_text())['chain']; G=json.loads((c/'trees.json').read_text())
q=lambda x: '['+','.join(x)+']'
p0='true' if a else 'false'
S=['import FixedFloorGuard','import TernaryAnnulusWide','',
   f'namespace {ns}', 'open Berstein.FixedFloorGuard Berstein.GuardTree Berstein.DirectChart',
   'open Berstein.TernaryAnnulus.WideRoot',
   'set_option maxHeartbeats 0','set_option maxRecDepth 8000',
   f'def choose : Bool := {p0}',
   'def guards : List GuardCase := [']
for k,v in G['near'].items():
    l,r=k.split(':')
    S.append(f'  ⟨{q(l)},{q(r)},'+json.dumps(list(v.values()))+'⟩,')
S[-1]=S[-1].rstrip(',')
S += [']', 'def far : String := '+json.dumps(G['far']), 'def span : QBounds := '+box(target)]
O=[]
for i,(P,Q1,l,r,g,k,t,byte,*T) in enumerate(chains):
    kn=k-lo
    tb=T[0] if T else t
    ch=data(l,r,g,kn,t,tb)
    A,U,R,ks,_=calc(l,r,g)
    assert kn in ks and all(bits(g,kn)[t:tb+1]) and (g*281+kn)*32+t==byte,(l,r,g,k,t)
    P1=max(Q(P),interp(A[1],U[1],Q(t,32)),target[0])
    Q2=min(Q(Q1),interp(A[0],U[0],Q(tb+1,32)),target[1])
    assert P1<=Q2,(c,i)
    num=list(G['near']).index(l+':'+r)
    S.extend([f'def chart{i} : Chart :=\n'+chart(ch),f'def row{i} : Item :=\n  ⟨⟨⟨chart{i}, {box((P1,Q2))}⟩, {list(range(t,tb+1))}⟩,{num}⟩'])
    O.append((P1,Q2))
last=target[0]
for p,r in sorted(O):
    assert p<=last,(c, float(p-last));last=max(last,r)
assert last==target[1]
S += ['def rows : List Item := ['+','.join(f'row{i}' for i in range(len(chains)))+']',
      'theorem guardChecks : guards.all (guardCaseOK choose far) = true := by decide +kernel',
      '#print axioms guardChecks',f'end {ns}','']
(c.parent/('Floor'+c.name.title()+'.lean')).write_text('\n'.join(S))
print(c.name,'grafts',len(O),'guard cases',len(G['near']))
