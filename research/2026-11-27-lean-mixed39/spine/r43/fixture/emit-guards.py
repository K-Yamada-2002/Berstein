"""Generate kernel-checkable rational guards for seven coarse #43 roots."""
from pathlib import Path
import json
d=Path(__file__).parent
j=json.loads((d/'coarse-guards.json').read_text())
def L(w): return '['+','.join(w)+']'
bans='['+','.join(L(w) for w in ('1313','3131','21312','311131213','312131113'))+']'
a=['import DirectionalGuard','namespace Berstein.R43Guard',
   'open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard',
   'set_option maxRecDepth 4000','set_option maxHeartbeats 0',
   f'def p0 : Profile := ⟨[], [], {bans}, {j["rational_cap"]}⟩',
   'def p (l r : List Nat) : Profile := { p0 with leftRoot := l, rightRoot := r }',
   'def bulk : String := "'+j['bulk'][0]+'"',
   'theorem bulk0plus : checked p0 8 none bulk = true := by decide +kernel',
   'theorem bulk0minus : checked (reversed p0) 8 none bulk = true := by decide +kernel',
   'theorem checked_none_congr (u v : Profile) (n : Nat) (x : String)',
   '    (h : reject u none = reject v none) (c : u.cap = v.cap) :',
   '    checked u n none x = checked v n none x := by',
   '  unfold checked',
   '  rw [h,c]',
   '',
   'theorem bulk_plus (l r : List Nat) : checked (p l r) 8 none bulk = true :=',
   '  (checked_none_congr (p l r) p0 8 bulk rfl rfl).trans bulk0plus',
   '',
   'theorem bulk_minus (l r : List Nat) : checked (reversed (p l r)) 8 none bulk = true :=',
   '  (checked_none_congr (reversed (p l r)) (reversed p0) 8 bulk rfl rfl).trans bulk0minus',
   '',
   '#print axioms bulk_plus','#print axioms bulk_minus']
(d/'R43Profile.lean').write_text('\n'.join(a+['end Berstein.R43Guard','']))
for i,(key,cs) in enumerate(j['guards'].items()):
 ns=f'Berstein.R43Guard.C{i}'
 l,r=key.split('/')
 a=['import R43Profile',f'namespace {ns}',
    'open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R43Guard',
    'set_option maxRecDepth 4000','set_option maxHeartbeats 0',
    f'def profile := p {L(l)} {L(r)}']
 for k in range(-8,9):
    if k==0: continue
    n=f'm{-k}' if k<0 else f'p{k}'
    a+=[f'def tree_{n} : String := "{cs[str(k)]}"',
        f'theorem case_{n} : checked profile 8 (some ({k})) tree_{n} = true := by decide +kernel']
 a+=['theorem near_cases (k : Int) (hn : -8 ≤ k) (hp : k ≤ 8) (hz : k ≠ 0) :',
     '    ∃ enc, checked profile 8 (some k) enc = true := by']
 for k in range(-8,9):
    if k==0: continue
    n=f'm{-k}' if k<0 else f'p{k}'
    a+=[f'  by_cases h : k = ({k} : Int)',
        f'  · subst k; exact ⟨tree_{n},case_{n}⟩']
 a+=['  omega',
    'theorem noncentral (s : ℤ → PartialQuotient)',
    '    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)',
    '    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :',
    '    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤',
    '      (profile.cap : ℝ) := by',
    '  apply Berstein.DirectionalGuard.noncentral profile 8 _ bulk bulk (bulk_plus _ _) (bulk_minus _ _)',
    "    (fun k a b c => near_cases k (by simpa using a) (by simpa using b) c) s hs fixed bans k hk",
    '  norm_num [profile,p,p0]','#print axioms noncentral',f'end {ns}','']
 (d/f'R43C{i}.lean').write_text('\n'.join(a))
