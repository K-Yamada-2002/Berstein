from pathlib import Path
import json
D=Path('r39-prep')
data=json.loads((D/'guards.json').read_text())
t=(Path('r43-delivery')/'R43Profile.lean').read_text()
import re
def L(w):return '['+','.join(w)+']'
bs='['+','.join(L(w) for w in data[0]['bans'])+']'
P='''import DirectionalGuard
import GuardedFamilyReceipt
namespace Berstein.R39Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
'''
P+=f'def p0 : Profile := ⟨[], [], {bs}, {data[0]["cap"]}⟩\n'
P+=f'def p1 : Profile := {{ p0 with cap := {data[3]["cap"]} }}\n'
P+='def p (low : Bool) (l r : List Nat) : Profile := { (if low then p1 else p0) with leftRoot := l, rightRoot := r }\n'
P+=t[t.index('theorem checked_none_congr'):t.index('theorem bulk_plus')]
Path('R39Profile.lean').write_text(P+'end Berstein.R39Guard\n')
for idx,z in enumerate(data):
 l,r=z['root'].split('/'); n=z['radius'];lo='true' if z['which']==42 else 'false'
 mod=f'R39Case{idx}'
 lines=['import R39Profile',f'namespace Berstein.R39Guard.C{idx}',
   'open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard',
   'set_option maxRecDepth 8000','set_option maxHeartbeats 0',
   f'def profile : Profile := p {lo} {L(l)} {L(r)}']
 for i,sgn in enumerate(['plus','minus']):
   profile='profile' if i==0 else '(reversed profile)'
   enc=z['bulk'][i]
   lines.extend([f'def tree_{sgn} : String := "{enc}"',
      f'theorem case_{sgn} : checked {profile} {n} none tree_{sgn} = true := by decide +kernel'])
 for k,enc in z['near'].items():
   ku=int(k);tag=('m' if ku<0 else 'p')+str(abs(ku))
   lines.extend([f'def tree_{tag} : String := "{enc}"',
      f'theorem case_{tag} : checked profile {n} (some ({ku})) tree_{tag} = true := by decide +kernel'])
 lines += [f'theorem near_cases (k : Int) (hn : -{n} ≤ k) (hp : k ≤ {n}) (hz : k ≠ 0) :',
            f'    ∃ enc, checked profile {n} (some k) enc = true := by']
 for k in z['near']:
   ku=int(k);tag=('m' if ku<0 else 'p')+str(abs(ku))
   lines.extend([f'  by_cases h_{tag} : k = ({ku} : Int)',f'  · subst k; exact ⟨tree_{tag},case_{tag}⟩'])
 lines += ['  omega',
   'theorem noncentral (s : ℤ → PartialQuotient)',
   '    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)',
   '    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :',
   '    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (profile.cap : ℝ) := by',
   f'  apply Berstein.DirectionalGuard.noncentral profile {n} _ tree_plus tree_minus case_plus case_minus',
   '    (fun k a b c => near_cases k (by simpa using a) (by simpa using b) c) s hs fixed bans k hk',
   '  norm_num [profile,p,p0,p1]','#print axioms noncentral',f'end Berstein.R39Guard.C{idx}']
 Path(mod+'.lean').write_text('\n'.join(lines)+'\n')
