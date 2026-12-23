import sys,json
from pathlib import Path
D=Path(sys.argv[1]); G=json.loads((D/'b19/trees.json').read_text())
R=G['radius']; A=G['near']['11133:12132']; assert R==22
W='1313,3131,21312,311131213,312131113,131212131,3121213,13111312121213,31113121212131113121212,1312121213111312121'.split(',')
q=lambda w:'['+','.join(w)+']'
head='''namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
'''
defs='def profile : Profile := ⟨[1,1,1,3,3],[1,2,1,3,2],['+','.join(map(q,W))+'],4373473241263/1000000000000⟩'
bulk=f'''
def far : String := {json.dumps(G["far"])}
def farRev : String := {json.dumps(G["far_rev"])}
theorem farOK : checked profile 22 none far = true := by decide +kernel
theorem farRevOK : checked (reversed profile) 22 none farRev = true := by decide +kernel
'''
(D/'B19GuardBase.lean').write_text('import DirectionalGuard\n'+head+defs+'\n'+bulk+'end Berstein.B19Guard\n')
M=[];values=list(A.items())
def tag(k):
 k=int(k);return ('m' if k<0 else 'p')+str(abs(k))
for i,j in enumerate(range(0,len(values),4)):
 name=f'B19GuardPart{i:02}';M.append(name)
 s='import B19GuardBase\n'+head
 for k,v in values[j:j+4]:
  z=tag(k);s+=f'def tree{z} : String := {json.dumps(v)}\n'
  s+=f'theorem ok{z} : checked profile 22 (some ({k} : ℤ)) tree{z} = true := by decide +kernel\n'
 (D/(name+'.lean')).write_text(s+'end Berstein.B19Guard\n')
s=''.join(f'import {m}\n' for m in M)+head+'''open HallRay.ContinuedFraction
theorem near (k : ℤ) (lo : -22 ≤ k) (hi : k ≤ 22) (nz : k ≠ 0) :
    ∃ t, checked profile 22 (some k) t = true := by
'''
for k,v in values:
 s+=f'  by_cases e : k = ({k} : ℤ)\n  · subst k; exact ⟨tree{tag(k)},ok{tag(k)}⟩\n'
s+='''  omega

theorem all_other_positions (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (legal : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
    (4373473241263/1000000000000 : ℝ) := by
  have low : (18/5 : ℝ) ≤ (profile.cap : ℝ) := by norm_num [profile]
  simpa [profile] using DirectionalGuard.noncentral profile 22 low far farRev farOK farRevOK
    near s hs fixed legal k hk

#print axioms all_other_positions
end Berstein.B19Guard
'''
(D/'B19Guard.lean').write_text(s)
