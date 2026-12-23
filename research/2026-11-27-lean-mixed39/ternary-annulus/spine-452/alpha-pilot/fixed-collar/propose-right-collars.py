"""Decode only archived graft address and suffix fields, not actual interval proofs."""
import sys,re,json,hashlib
from pathlib import Path
f,g,m=map(Path,sys.argv[1:])
pins={
'fixed-prefix-bridge.mjs':'314dda6432aa141b3b0744302b775930e2fb033916dc346d6d378cbca23c95e3',
'exact-annulus.mjs':'994ba43fc330fd5e64354c4b3ff241c2e07b8d5099972d83bf482f445fbfa86c',
'geometry.meta.json':'a95fb166338bf5e16679f1baeaf968ca199dad21a83e5441139b8f9b3c0ea102'}
for p in (f,g,m):
    if pins[p.name]:assert hashlib.sha256(p.read_bytes()).hexdigest()==pins[p.name]
def rows(p,count):
    obj=json.loads(re.search(r'const inputs=(\[.*?\]);',p.read_text(),re.S)[1])
    assert len(obj)==count
    return obj
M=json.loads(m.read_text())
rows=rows(f,36)+rows(g,57)
bans=[''.join(map(str,z)) for z in M['forbidden']]
prefs={b[:k] for b in bans for k in range(len(b))}
assert all(len(b)==5 for b in bans) and len(M['keys'])==30
def mk(w):return max((x for x in prefs if w.endswith(x)),key=len)
def expr(w):return '['+','.join(w)+']'
cases=[]
for l,r,gid,_,_,_ in rows:
    for w,i in [(l,gid//30),(r,gid%30)]:
        n,par,last=M['keys'][i]
        c=''.join(map(str,M['prototypes'][i]))[-max(2,n):]
        assert len(w)>=4
        assert (len(mk(w)),len(w)%2,list(map(int,w[-2:])))==(n,par,last)
        assert c==w[-max(2,n):] and c.endswith(mk(w))
        cases.append((w[:-4],w[-4:],c,i,any(b in w for b in bans)))
print('''import FixedExceptionSuffix

namespace Berstein.RightGraftCollars
open Berstein.GuardCases Berstein.SuffixTransport Berstein.FixedExceptionSuffix
set_option maxHeartbeats 0
set_option maxRecDepth 9000

def profile : Profile := ⟨[],[],[[3,1,3,1,3],[1,3,1,3,1],[3,1,2,1,3]],4⟩
structure RootCollar where
  frozen : List Nat
  collar : List Nat
  context : List Nat
  side : Nat

def check (r : RootCollar) : Bool :=
  decide (r.collar.length = 4) && checkSummary profile r.context r.collar

theorem of_check (r : RootCollar) (h : check r = true) :
    LegalCut profile r.frozen r.collar [] r.context := by
  obtain ⟨four,s⟩ := Bool.and_eq_true_iff.mp h
  exact start_five
    (by intro b hb; simp [profile] at hb; rcases hb with rfl | rfl | rfl <;> decide) (of_decide_eq_true four) (checkSummary_sound _ _ _ s)
''')
for start in range(0,len(cases),24):
    out=cases[start:start+24]
    i=start//24
    print(f'def cases{i} : List RootCollar := [')
    print(',\n'.join(f'  ⟨{expr(f)},{expr(s)},{expr(c)},{i}⟩' for f,s,c,i,_ in out))
    print(']')
    print(f'theorem allOK{i} : cases{i}.all check = true := by decide +kernel')
defs=[f'cases{i}' for i in range(8)]
print('def archived := '+' ++ '.join(defs))
print('theorem archive_count : archived.length = 186 := by decide +kernel')
print('theorem archive_legal (r : RootCollar) (h : r ∈ archived) :\n'
      '    LegalCut profile r.frozen r.collar [] r.context := by\n'
      '  have H : archived.all check = true := by\n'
      '    simp [archived, List.all_append, '+ ', '.join(f'allOK{i}' for i in range(8))+']\n'
      '  exact of_check r (List.all_eq_true.mp H r h)')
for f,s,c,i,exc in cases:
    for d in '123':
        if any((s+d).endswith(b) for b in bans):
            a=mk(s+d)
            print(f'theorem crossing_rejected : checkStep profile {expr(c)} [{d}] {expr(a)} = false := by decide +kernel')
            print(f'-- Archived state {i}, collar {s}; appending {d} would create a new ban.')
            break
    else:continue
    break
print('#print axioms archive_legal\n#print axioms crossing_rejected\nend Berstein.RightGraftCollars')
print(f'{sum(x[-1] for x in cases)} of {len(cases)} arms contain an existing exception',file=sys.stderr)
