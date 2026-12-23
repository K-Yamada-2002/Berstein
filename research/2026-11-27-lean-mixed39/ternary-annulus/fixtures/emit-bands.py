from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import json
H=Path(__file__).resolve().parent
J=json.loads((H/'seeds.json').read_text())
C=lambda x:(Q(x),Q(x))
def A(u,v): return (u[0]+v[0],u[1]+v[1])
def N(u): return (-u[1],-u[0])
def S(u,v): return A(u,N(v))
def M(u,v): return (min(w:=[x*y for x,y in product(u,v)]),max(w))
def D(u,v):
    assert v[0]>0
    return M(u,(1/v[1],1/v[0]))
K=10**45; b=isqrt(13*K*K)
sr=(Q(b,K),Q(b+1,K)); p=M(S(sr,C(3)),C(Q(1,2))); q=M(N(A(sr,C(3))),C(Q(1,2)))
diff=S(p,q); ev=M(A(C(11),M(C(3),sr)), C(Q(1,2)))
rho=D(C(1),M(ev,ev))
bans=['31313','13131','31213']
ps=sorted({w[:i] for w in bans for i in range(len(w))},key=lambda w:(-len(w),w))
def suffix(w): return next(s for s in ps if w.endswith(s))
def legal(w): return not any(b in w for b in bans)
def mat(w):
    a,b,c,d=1,0,0,1
    for z in map(int,w): a,b,c,d=b,a+z*b,d,c+z*d
    return a,b,c,d
def point(m,x):
    a,b,c,d=m
    return (a*x+b)/(c*x+d)
def run(m,u): return tuple(sorted(point(m,x) for x in u))
def arm(w):
    assert legal(w)
    a,b,c,d=mat(w[:4]); sm=mat(w[4:])
    ca=A(M(C(c),p),C(d)); z=S(D(M(C(c),diff),ca),C(1))
    out=[]
    for orient in range(2):
        minimize=(orient==len(w)%2)
        st=suffix(w); g=''
        for j in range(56):
            digits=[x for x in '123' if legal(st+x)]
            digit=digits[-1] if minimize==(j%2==0) else digits[0]
            g+=digit;st=suffix(st+digit)
        u=run(mat(g),(Q(0),Q(1))); x=run(sm,u); k=D(S(x,p),S(x,q))
        den=M(M(ca,A(M(C(sm[2]),u),C(sm[3]))),D(S(x,q),diff))
        out.append(dict(v=D(M(diff,k),M(ca,ca)),zk=M(z,k),den=den,u=u,greedy=g))
    return out
# Modest outward rounding keeps the Lean arithmetic small. These are
# proposals; downstream Lean soundness must still connect to actual real values.
def round_out(I, n=10**30):
    a,b=I
    return (Q(a*n//1,n),Q(-(-b*n//1),n))
def rat(x):
    x=Q(x)
    return f'({x.numerator} / {x.denominator})'
def bx(I):return f'⟨{rat(I[0])}, {rat(I[1])}⟩'
rows=J['left']+J['right']; lengths=[len(J['left']),len(J['right'])]
U=[]
for l,r,*_ in rows: U.append((arm(l),arm(r)))
coeffs=[round_out(rho)]
for ar in U:
    for side in ar:
        for v in side:
            coeffs.extend(round_out(v[k]) for k in ['v','zk','den'])

lines=['import TernaryAnnulusExpr','namespace Berstein.TernaryAnnulus.Bands',
 'open ScaleExpr','set_option maxHeartbeats 0','set_option maxRecDepth 12000',
 'def raw : Array QBounds := #[', ',\n'.join(bx(x) for x in coeffs),']',
 'def boxes (i : Nat) : QBounds := raw[i]?.getD ⟨0,0⟩',
 'def rowVal (row knot : Nat) (t : ScaleExpr) : ScaleExpr :=','  let p (a : Nat) := .div (.coeff (1+12*row+3*a))',
 '    (.add (.rat 1) (.mul (.coeff (2+12*row+3*a)) t))','  let low := .add (p 0) (p 2)','  let high := .add (p 1) (p 3)',
 '  .add (.mul (.rat ((32 - (knot : ℚ))/32)) low) (.mul (.rat ((knot : ℚ)/32)) high)',
 'def atLevel (row knot : Nat) (advance : Bool) : ScaleExpr :=',
 '  if advance then .mul (.coeff 0) (rowVal row knot (.mul (.coeff 0) .time)) else rowVal row knot .time',
 'def comp (a k b l : Nat) (advanceA advanceB : Bool) : ScaleExpr :=',
 '  .sub (atLevel a k advanceA) (atLevel b l advanceB)',
 'def unitBox : QBounds := ⟨0,1⟩']
def knots(t): return (0,32) if t==0 else (t-1,t+1)
lc=[knots(x[4]) for x in rows]
checks=[]
def check(a,ka,b,kb,x=False,y=False):
    checks.append(f'comp {a} {ka} {b} {kb} {str(x).lower()} {str(y).lower()}')
for chain in [range(lengths[0]),range(lengths[0],sum(lengths))]:
    for a,b in zip(chain,list(chain)[1:]):
        if not(rows[a][0:2]==rows[b][0:2] and lc[a][1]==lc[b][0]):
            check(a,lc[a][1],b,lc[b][0])
        check(b,lc[b][1],a,lc[a][0])
l0=0; le=lengths[0]-1; r0=le+1; re=len(rows)-1
check(le,lc[le][1],l0,lc[l0][0],False,True)
check(le,lc[le][1],l0,lc[l0][0],True,False)
check(re,lc[re][1],r0,lc[r0][0],True,False)
check(re,lc[re][1],r0,lc[r0][0],False,True)
checks.extend([f'.sub (.rat 0) (atLevel {le} {lc[le][1]} false)', f'atLevel {r0} {lc[r0][0]} false'])
lines+=['def checks : List ScaleExpr := [',',\n'.join(checks),']',
 'def checkAll : Bool := checks.all (fun e => e.positive boxes unitBox 17)',
 'theorem checkAll_true : checkAll = true := by decide +kernel',
 'theorem checked_comparisons {v : Nat → ℝ} {t : ℝ}',
 '    (h : ∀ i, (boxes i).mem (v i)) (ht : unitBox.mem t) {e : ScaleExpr} (he : e ∈ checks) :',
 '    0 < e.value v t := by',
 '  have good := List.all_eq_true.mp checkAll_true e he',
 '  exact e.positive_sound h ht 17 good',
 '#print axioms checked_comparisons','end Berstein.TernaryAnnulus.Bands','']
(H.parent/'TernaryAnnulusBands.lean').write_text('\n'.join(lines))
print(f'{len(rows)} seeds; {len(checks)} strict normalized comparisons, including four cross-scale comparisons')
(H/'raw-greedy.json').write_text(json.dumps([[[v['greedy'] for v in side] for side in pair] for pair in U],indent=2))
# Give the interval checker a separate route from root/suffix matrices and
# the raw u boxes to the normalized v/zk/den coefficient enclosures.
def whole(x): return f'.rat {rat(x)}'
def addition(a,b):return f'.add ({a}) ({b})'
def subtract(a,b):return f'.sub ({a}) ({b})'
def mult(a,b):return f'.mul ({a}) ({b})'
def divide(a,b):return f'.div ({a}) ({b})'
sqrtE='.coeff 0'; pE=mult(subtract(sqrtE,whole(3)),whole(Q(1,2)))
qE=mult(subtract(whole(0),addition(sqrtE,whole(3))),whole(Q(1,2)))
diffE=subtract(pE,qE); evE=mult(addition(whole(11),mult(whole(3),sqrtE)),whole(Q(1,2)))
expr=[divide(whole(1),mult(evE,evE))]
starting=[sr]
for (l,r,*_),pa in zip(rows,U):
    for w,side in zip([l,r],pa):
        _,_,c,d=mat(w[:4]); sa,sb,sc,sd=mat(w[4:])
        ca=addition(mult(whole(c),pE),whole(d))
        z=subtract(divide(mult(whole(c),diffE),ca),whole(1))
        for term in side:
            u=f'.coeff {len(starting)}'
            starting.append(term['u'])
            suffixDen=addition(mult(whole(sc),u),whole(sd))
            x=divide(addition(mult(whole(sa),u),whole(sb)),suffixDen)
            k=divide(subtract(x,pE),subtract(x,qE))
            v=divide(mult(diffE,k),mult(ca,ca))
            zk=mult(z,k)
            den=mult(mult(ca,suffixDen),divide(subtract(x,qE),diffE))
            expr.extend([v,zk,den])
assert len(expr)==len(coeffs)==229 and len(starting)==77
s=['import TernaryAnnulusRatio','namespace Berstein.TernaryAnnulus.Bands','open ScaleExpr',
   'set_option maxRecDepth 10000','set_option maxHeartbeats 0',
   'def rawInput : Array QBounds := #[',',\n'.join(bx(x) for x in starting),']',
   'def rawInputBox (i : Nat) : QBounds := rawInput[i]?.getD ⟨0,0⟩',
   'def formula : Array ScaleExpr := #[',',\n'.join(expr),']']
(H.parent/'TernaryAnnulusCoeffs.lean').write_text('\n'.join(s)+'\n')
