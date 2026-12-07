from pathlib import Path
from fractions import Fraction as F
from functools import cache
P=Path(__file__).resolve().parent.parent
bans=('31313','13131','31213'); rev=tuple(b[::-1] for b in bans)
cap=F(451,100)
a,b='1212','1311'
digits='123'
@cache
def cf(w):
    l,h=F(1,4),F(4,5)
    for d in reversed(w): l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
def generate(R):
    lex={-i:d for i,d in enumerate(a,1)}|{0:'3'}|{i:d for i,d in enumerate(b,1)}
    @cache
    def gen(l,r,k,reverse):
        w=l[::-1]+'3'+r
        bs=rev if reverse else bans
        if k is None:
            if any(x in w for x in bs): return '.'
        else:
            i=k-len(l); j=-i
            if any(lex.get(i+n,w[n])!=w[n] for n in range(len(w))):return '.'
            if j<0:
                if any(x in w for x in bans):return '.'
            elif j>=len(w):
                if any(x in w for x in rev):return '.'
            elif any(x in w[:j] for x in rev) or any(x in w[j+1:] for x in bans):
                return '.'
        x,y=cf(l);u,v=cf(r)
        if 3+y+v<=cap:return '.'
        if 3+x+u>cap or len(l)==len(r)==R:raise ValueError((l,r,k,R,3+x+u,3+y+v))
        left=len(r)==R or len(l)<R and y-x>=v-u
        return ('L' if left else 'R')+''.join(gen(l+c,r,k,reverse) if left else gen(l,r+c,k,reverse) for c in digits)
    return {k:gen('','',k,False) for k in range(-R,R+1) if k},gen('','',None,False),gen('','',None,True)
for R in range(5,13):
    try:
        near,plus,minus=generate(R);break
    except ValueError as e:
        print('radius',R,'failed at',e.args[0][:3])
else: raise SystemExit('no guard')
print(R,len(plus),len(minus),max(map(len,near.values())))
hdr='''namespace Berstein.TernaryAnnulus.Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
'''
end='end Berstein.TernaryAnnulus.Guard\n'
p=P/'TernaryAnnulusGuardBase.lean'
p.write_text('import DirectionalGuard\n'+hdr+'def profile : Profile := ⟨[1,2,1,2],[1,3,1,1],[[3,1,3,1,3],[1,3,1,3,1],[3,1,2,1,3]],451/100⟩\n'+end)
mods=[]
def addr(k):return ('m' if k<0 else 'p')+str(abs(k))
def guard(name):
    p=P/(name+'.lean')
    return p
all=list(near.items())
for i,j in enumerate(range(0,len(all),4)):
    name='TernaryAnnulusGuardPart'+str(i)
    s='import TernaryAnnulusGuardBase\n'+hdr
    for k,v in all[j:j+4]:
        addrk=addr(k)
        s+=f'def tree_{addrk} : String := "{v}"\n'
        s+=f'theorem checked_{addrk} : checked profile {R} (some ({k})) tree_{addrk} = true := by decide +kernel\n'
    guard(name).write_text(s+end);mods.append(name)
name='TernaryAnnulusGuardBulk'
s='import TernaryAnnulusGuardBase\n'+hdr
s+=f'def plus : String := "{plus}"\ndef minus : String := "{minus}"\n'
s+=f'theorem plus_ok : checked profile {R} none plus = true := by decide +kernel\n'
s+=f'theorem minus_ok : checked (reversed profile) {R} none minus = true := by decide +kernel\n'
guard(name).write_text(s+end);mods.append(name)
s=''.join('import '+name+'\n' for name in mods)+hdr
s+=f'theorem near (k : Int) (hlo : -{R} ≤ k) (hhi : k ≤ {R}) (hz : k ≠ 0) :\n    ∃ enc, checked profile {R} (some k) enc = true := by\n'
for k,v in all:
    addrk=addr(k)
    s+=f'  by_cases h : k = ({k} : Int)\n  · subst k; exact ⟨tree_{addrk},checked_{addrk}⟩\n'
s+='  omega\n'
s+=f'''theorem all_other_positions (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (legal : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ 451/100 := by
  have capLow : (18/5 : ℝ) ≤ (profile.cap : ℝ) := by norm_num [profile]
  have hbound := DirectionalGuard.noncentral profile {R} capLow plus minus plus_ok minus_ok
    (fun z l h n => near z (by simpa using l) (by simpa using h) n) s hs fixed legal k hk
  simpa [profile] using hbound
#print axioms all_other_positions
'''
guard('TernaryAnnulusGuard').write_text(s+end)
(P/'annulus-prep'/'guard-modules.txt').write_text('\n'.join(['TernaryAnnulusGuardBase',*mods,'TernaryAnnulusGuard'])+'\n')
