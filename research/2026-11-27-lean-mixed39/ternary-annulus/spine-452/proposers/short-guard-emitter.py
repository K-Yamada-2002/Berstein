import sys,json
from pathlib import Path
f=Path(sys.argv[1]);V=json.loads(f.read_text())
assert V['radius']==10 and V['cap']==[4472137,1000000]
D=f.parent.parent
def w(x):return '['+','.join(x)+']'
table=list(V['near'].items())
lst=['import Short313Guard','import Short313Roots','',
  'namespace Berstein.Short313Release','open Berstein.Short313Guard Berstein.GuardCases Berstein.OutwardGuard Berstein.GuardTree',
  'set_option maxHeartbeats 0','set_option maxRecDepth 8000',
  'structure GuardCase where', '  left : List Nat','  right : List Nat','  near : List String','  deriving Inhabited',
  'def guardCases : List GuardCase := [']
for k,trees in table:
    l,r=k.split(':')
    assert list(map(int,trees))==[k for k in range(-10,11) if k]
    lst.append(f'  ⟨{w(l)},{w(r)},'+json.dumps(list(trees.values()))+'⟩,')
lst[-1]=lst[-1].rstrip(',')
lst.extend([']', 'def far : String := '+json.dumps(V['far']),'''
def guardCaseOK (c : GuardCase) : Bool :=
  decide (c.left.length ≤ 20 ∧ c.right.length ≤ 20) &&
  nearCheck c.left c.right c.near &&
  checked (profile c.left c.right) 10 none far &&
  checked (reversed (profile c.left c.right)) 10 none far

theorem allGuardCasesOK : guardCases.all guardCaseOK = true := by decide +kernel

theorem guardReady (c : GuardCase) (mem : c ∈ guardCases) :
    Berstein.GuardedFamily.Ready (profile c.left c.right) := by
  have h := List.all_eq_true.mp allGuardCasesOK c mem
  simp only [guardCaseOK,Bool.and_eq_true,decide_eq_true_eq] at h
  exact readyOf h.1.1.1.1 h.1.1.1.2 h.1.1.2 h.1.2 h.2

structure Item where
  graft : Berstein.TernaryAnnulus.WideRoot.WideGraft
  caseIndex : Nat

def items : List Item := ['''])
for i,(l,r) in reversed(list(enumerate(V['orientation_order']))):
    n=next(j for j,(k,_) in enumerate(table) if k==l+':'+r)
    lst.append(f'  ⟨Berstein.Short313Roots.wide{i},{n}⟩,')
lst[-1]=lst[-1].rstrip(',')
lst += [']','#print axioms guardReady','end Berstein.Short313Release']
(D/'Short313GuardData.lean').write_text('\n'.join(lst)+'\n')
