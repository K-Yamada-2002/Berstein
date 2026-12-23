from pathlib import Path
import json
D=Path('seven-prep')
data=list(json.loads((D/'guards.json').read_text())['profiles'].values())
t=(Path('r43-delivery')/'R43Profile.lean').read_text()
import re
def L(w):return '['+','.join(w)+']'
bs='['+','.join(L(w) for w in data[0]['bans'])+']'
P='''import DirectionalGuard
import GuardedFamilyReceipt
namespace Berstein.SevenGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
'''
P+=f'def p0 : Profile := ⟨[], [], {bs}, {data[0]["cap"]}⟩\n'
P+='def p1 : Profile := p0\n'
P+='def p (low : Bool) (l r : List Nat) : Profile := { (if low then p1 else p0) with leftRoot := l, rightRoot := r }\n'
P+=t[t.index('theorem checked_none_congr'):t.index('theorem bulk_plus')]
P+=f'def bulk : String := "{data[0]["bulk"]}"\n'
P+='theorem bulk0 : checked p0 12 none bulk = true := by decide +kernel\n'
P+='theorem bulk_plus (l r : List Nat) : checked (p false l r) 12 none bulk = true := (checked_none_congr (p false l r) p0 12 bulk rfl rfl).trans bulk0\n'
P+='theorem bulk_minus (l r : List Nat) : checked (reversed (p false l r)) 12 none bulk = true := (checked_none_congr (reversed (p false l r)) p0 12 bulk rfl rfl).trans bulk0\n'
P=P.replace(' 12 ',f' {data[0]["radius"]} ')
Path('SevenProfile.lean').write_text(P+'end Berstein.SevenGuard\n')
for idx,z in enumerate(data):
 l,r=z['root'].split('/'); n=z['radius'];lo='false'
 mod=f'SevenCase{idx}'
 lines=['import SevenProfile',f'namespace Berstein.SevenGuard.C{idx}',
   'open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard',
   'set_option maxRecDepth 8000','set_option maxHeartbeats 0',
   f'def profile : Profile := p {lo} {L(l)} {L(r)}']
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
   f'  apply Berstein.DirectionalGuard.noncentral profile {n} _ bulk bulk (bulk_plus _ _) (bulk_minus _ _)',
   '    (fun k a b c => near_cases k (by simpa using a) (by simpa using b) c) s hs fixed bans k hk',
   '  norm_num [profile,p,p0,p1]','#print axioms noncentral',f'end Berstein.SevenGuard.C{idx}']
 Path(mod+'.lean').write_text('\n'.join(lines)+'\n')
