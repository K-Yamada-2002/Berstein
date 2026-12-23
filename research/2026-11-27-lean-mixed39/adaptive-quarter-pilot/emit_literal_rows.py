"""Generate explicit proof terms and an indexed byte receipt from the fixed rows."""
import sys
from pathlib import Path
from literals import *
from collections import OrderedDict
from functools import lru_cache
assert __debug__
D=10**13
def num(z):
    return f"({z}/{D})"
def rr(v):
    return floor(v[0]*D),ceil(v[1]*D)
def word(s):
    return '['+','.join(s)+']'
def quote(per):
    return '⟨'+','.join(map(word,per))+'⟩'
def bound(name,w,t):
    a,b=rr(box(w,t))
    if w:
      print(f'  have {name} := periodBracket_sound (p := {tname[t]}.prepend {wname[w]}) (l := {num(a)}) (h := {num(b)}) (by decide +kernel)')
      print(f'  rw [periodValue_prepend (by decide : ∀ j ∈ {wname[w]}, 1 ≤ j ∧ j ≤ 3)] at {name}')
    else:
      print(f'  have {name} := periodBracket_sound (p := {tname[t]}) (l := {num(a)}) (h := {num(b)}) (by decide +kernel)')
    return a,b
def ratio(name,tag,l,r,s,t,lbin,hbin):
    Le=ends(l,s)[0];Re=ends(r,t)[0]
    print(f'''theorem {name} : literalRatio {tag} ∈ Set.Icc (rho ^ ({4*lbin} : ℤ)) (rho ^ ({4*(hbin+1)} : ℤ)) := by''')
    a,b=bound('ha','',Le); c,d=bound('hb','',Re)
    _,_,lc,ld=matrix(l); _,_,rc,rd=matrix(r)
    m=f'({lc}*x+{ld})'; n=f'({rc}*y+{rd})'
    print(f'''  let x := periodValue {tname[Le]}
  let y := periodValue {tname[Re]}
  change (⟨{num(a)},{num(b)}⟩ : QBounds).mem x at ha
  change (⟨{num(c)},{num(d)}⟩ : QBounds).mem y at hb
  norm_num [QBounds.mem] at ha hb
  change (rho ^ ({4*lbin} : ℤ) ≤ ({m}/{n})^2 ∧
    ({m}/{n})^2 ≤ rho ^ ({4*(hbin+1)} : ℤ))
  have hd : 0 < {n} := by linarith [hb.1]
''')
    q0=floor(Q(lc*a+ld*D,rc*d+rd*D)*D)-1
    q1=ceil(Q(lc*b+ld*D,rc*c+rd*D)*D)+1
    print(f'''  have hl : {num(q0)} ≤ {m}/{n} := (le_div_iff₀ hd).2 (by linarith [ha.1,hb.2])
  have hh : {m}/{n} ≤ {num(q1)} := (div_le_iff₀ hd).2 (by linarith [ha.2,hb.1])
  have lo := cut_upper ({4*lbin}) ({num(q0)}^2) (by decide +kernel) (by decide +kernel)
  have hi := cut_lower ({4*(hbin+1)}) ({num(q1)}^2) (by decide +kernel)
  push_cast at lo hi
  exact ⟨lo.trans (pow_le_pow_left₀ (by norm_num) hl 2),
    (pow_le_pow_left₀ ((by norm_num : (0:ℝ) ≤ {num(q0)}).trans hl) hh 2).trans hi⟩
''')
def height_proof(g,atoms):
    print(f'theorem literal{g}_knots :')
    for i,(x,a,y,b) in enumerate(atoms):
        print(f'    literalHeight {x} {a} '+(' < ' if i==0 or (g==175 and i>=4) else ' ≤ ')+f'literalHeight {y} {b}'+(' ∧' if i<len(atoms)-1 else ' := by'))
    print('  unfold literalHeight bandHeight')
    for tag in spec:
        if not tag.startswith(f'box{g}_'): continue
        l,r,s,t=spec[tag]
        print(f'  unfold {tag}')
    print('  dsimp only')
    vs=OrderedDict()
    for tag,(l,r,s,t) in spec.items():
        if not tag.startswith(f'box{g}_'):continue
        for w,j in ((l,s),(r,t)):
            for t0 in ends(w,j): 
                key=w,t0
                if key not in vs:
                    nm=f'h{len(vs)}'
                    bound(nm,w,t0)
                    vs[key]=nm
    print('  norm_num [QBounds.mem] at '+ ' '.join(vs.values())+' ⊢')
    print('  refine ⟨'+', '.join('?_ ' for _ in atoms)+'⟩')
    # linarith uses named inequalities b/c membership has two sides.
    print('  all_goals linarith ['+', '.join(f'{nm}.{i}' for nm in vs.values() for i in (1,2))+']')
def offset(l,r,k):
    if k>=0:l,r,k=r,l,-1-k
    return 8*((l*56+r)*155+155+k)

lits={int(g):(l,r) for g,l,r,*_ in (line.split() for line in Path('literal.log').read_text().splitlines())}
spec=OrderedDict(); moves=OrderedDict(); bytes_=OrderedDict(); atoms={}; sig={}
mask=Path('rows').read_bytes()
for g,k,i,hs in ROWS:
    l,r=lits[g]; s,t=divmod(g,56)
    assert examine(g,k,i,hs,l,r)
    tag=f'box{g}_0'; spec[tag]=l,r,s,t
    atoms[g]=[(tag,i,tag,i+1)]
    prev=(tag,i)
    sig[tag]=(k,k,i,i+1)
    o=offset(s,t,k)
    w=mask[o:o+8]; assert int.from_bytes(w,'little')>>i&1
    bytes_[o]=w
    for j,(u,v,x,y,b0,b1,j0,j1) in enumerate(hs,1):
        lu,rv=meta['ext'][u],meta['ext'][v]
        new=f'box{g}_{j}'; spec[new]=l+lu,r+rv,x,y; moves[new]=tag,lu,rv
        atoms[g].append((new,j0,*prev))
        sig[new]=(b0,b1,j0,j1);prev=(new,j1)
        for kb in range(b0,b1+1):
            o=offset(x,y,kb);w=mask[o:o+8]; assert (int.from_bytes(w,'little')>>j0)&((1<<(j1-j0))-1)==(1<<(j1-j0))-1
            bytes_[o]=w
    atoms[g].append((tag,i+1,*prev))
    if g==175:
        atoms[g].extend([('box175_1',61,tag,i+1),(tag,i,'box175_2',33)])
wname={};tname={}
for l,r,s,t in spec.values():
    for w,i in ((l,s),(r,t)):
        wname.setdefault(w,f'lrWord{len(wname)}')
        for a in ends(w,i): tname.setdefault(a,f'lrTail{len(tname)}')

print('''import AdaptiveMoreRows

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 16000000

structure LiteralBox where
  l : List Nat
  r : List Nat
  sl : Nat
  sr : Nat
  lmin : PeriodDigits
  lmax : PeriodDigits
  rmin : PeriodDigits
  rmax : PeriodDigits

noncomputable def literalHeight (b : LiteralBox) (j : Nat) : ℝ :=
  bandHeight b.l b.r (periodValue b.lmin) (periodValue b.lmax)
    (periodValue b.rmin) (periodValue b.rmax) j

noncomputable def literalRatio (b : LiteralBox) : ℝ :=
  (anchorDen b.l (periodValue b.lmin) / anchorDen b.r (periodValue b.rmin))^2

def literalExtremaCheck (b : LiteralBox) : Bool :=
  match chartLabels[b.sl]?, chartLabels[b.sr]? with
  | some a, some c =>
      loopCheck b.lmin b.sl (!a.odd) && loopCheck b.lmax b.sl a.odd &&
      loopCheck b.rmin b.sr (!c.odd) && loopCheck b.rmax b.sr c.odd
  | _,_ => false

def wordLabelCheck (w : List Nat) (s : Nat) : Bool :=
  match chartLabels[s]? with
  | some lab => decide (nextContext w = lab.context ∧ ((w.length % 2 == 1) = lab.odd) ∧
      w.drop (w.length-2) = lab.recent)
  | none => false

def literalBindingCheck (b : LiteralBox) : Bool :=
  wordLabelCheck b.l b.sl && wordLabelCheck b.r b.sr &&
  avoidsCheck b.l && avoidsCheck b.r &&
  decide (chartFollow 1 (b.l.drop 5) = some b.sl) &&
  decide (chartFollow 1 (b.r.drop 5) = some b.sr) &&
  decide (b.l.take 5 = literalState0Seed) && decide (b.r.take 5 = literalState0Seed)

def exactStepCheck (b c : LiteralBox) (l r : List Nat) : Bool :=
  decide (b.l ++ l = c.l ∧ b.r ++ r = c.r ∧ 0 < l.length + r.length) &&
  decide (chartFollow b.sl l = some c.sl) && decide (chartFollow b.sr r = some c.sr)

def bytesAdmit (input : Nat → Option (List Nat)) (b : LiteralBox) (k : Int) (a z : Nat) : Bool :=
  (readMask input b.sl b.sr k).any fun m =>
    (List.range (z-a)).all fun i => m.testBit (a+i)
''')
for w,id in wname.items(): print(f'def {id} : List Nat := {word(w)}')
for t,id in tname.items(): print(f'def {id} : PeriodDigits := {quote(t)}')
for tag,(l,r,s,t) in spec.items():
    la,lb=ends(l,s);ra,rb=ends(r,t)
    print(f'def {tag} : LiteralBox := ⟨{wname[l]},{wname[r]},{s},{t},{tname[la]},{tname[lb]},{tname[ra]},{tname[rb]}⟩')
print('def literalBytes (o : Nat) : Option (List Nat) :=\n  match o with')
for pos,b in bytes_.items():
    print(f'  | {pos} => some [{",".join(map(str,b))}]')
print('  | _ => none')
for g,k,i,hs in ROWS:
    terms=[]
    for tag in spec:
        if not tag.startswith(f'box{g}_'):continue
        l,r,s,t=spec[tag]; b0,b1,j0,j1=sig[tag]
        terms +=[f'literalExtremaCheck {tag} = true',f'literalBindingCheck {tag} = true']
        for j in range(b0,b1+1): terms += [f'bytesAdmit literalBytes {tag} ({j}) {j0} {j1} = true']
        if tag in moves:
            par,lu,rv=moves[tag]; terms +=[f'exactStepCheck {par} {tag} {word(lu)} {word(rv)} = true']
        ratio(f'ratio{tag}',tag,l,r,s,t,b0,b1)
    print(f'theorem literal{g}_data : '+ ' ∧\n    '.join(terms)+' := by decide +kernel\n')
    height_proof(g,atoms[g])
    for n in [f'literal{g}_data',f'literal{g}_knots']+[f'ratio{x}' for x in spec if x.startswith(f'box{g}_')]:
        print(f'#print axioms {n}')
print('end Berstein.AdaptiveQuarter')
