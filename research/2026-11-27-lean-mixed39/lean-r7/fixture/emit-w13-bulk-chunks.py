"""Split the 1207-node bulk guard into independent small kernel proofs."""
from pathlib import Path
import re,sys
src=Path(sys.argv[1]).read_text()
bulk=re.search(r'def w13Cases[^\n]*\[\s*\(none, "([LR.]+)"\)',src)[1]
def read(i):
    tag=bulk[i]
    if tag=='.':return ('.',),i+1
    a,j=read(i+1);b,j=read(j);c,j=read(j)
    return (tag,a,b,c),j
T,end=read(0);assert end==len(bulk)==1207
def sz(t):return 1+sum(sz(x) for x in t[1:])
def dz(t):return 1+max((dz(x) for x in t[1:]),default=0)
def tree(t):
    if len(t)==1:return 'GuardTree.Tree.leaf'
    return '(GuardTree.Tree.'+('left' if t[0]=='L' else 'right')+' '+' '.join(map(tree,t[1:]))+')'
q=lambda w:'['+', '.join(('one','two','three')[x-1] for x in w)+']'
common=['namespace Berstein.FastGuard',
    'open Berstein.GuardTree Berstein.GuardCases Berstein.Splice20 HallRay.ContinuedFraction',
    'set_option maxRecDepth 6000','set_option maxHeartbeats 0']
parts=[];joins=[]
def build(t,l,r,name):
    if sz(t)>22:
        tag=t[0]
        ch=[name+str(i) for i in range(1,4)]
        for i,x in enumerate(t[1:],1):
            build(x,l+(i,) if tag=='L' else l,r+(i,) if tag=='R' else r,ch[i-1])
        joins.append(f'''def {name} : GuardTree.Tree := .{'left' if tag=='L' else 'right'} {' '.join(ch)}
theorem {name}_ok : checkFast 20 (impossible w13 none) 3 w13.cap {q(l)} {q(r)} {name} = true := by
  exact combine{tag} _ _ _ _ _ (by decide) {' '.join(x+'_ok' for x in ch)}
theorem {name}_depth : depth {name} = {dz(t)} := by
  rw [{name},depth, {', '.join(c+'_depth' for c in ch)}]
  decide +kernel''')
    else:
        parts.append((sz(t),f'''def {name} : GuardTree.Tree := {tree(t)}
theorem {name}_ok : checkFast 20 (impossible w13 none) 3 w13.cap {q(l)} {q(r)} {name} = true := by decide +kernel
theorem {name}_depth : depth {name} = {dz(t)} := by decide +kernel'''))
build(T,(),(),'bulkC')
m=0
while parts:
    w=0;a=[]
    while parts and w+parts[0][0]<=90:
        n,t=parts.pop(0);w+=n;a.append(t)
    Path(f'W13Chunk{m}.lean').write_text('\n'.join(['import GuardEncoding',*common,*a,'end Berstein.FastGuard','']))
    m+=1
combine=[]
for t,arm in [('L','l'),('R','r')]:
    def child(d):
        a,b=(f'(l ++ [{d}])','r') if t=='L' else ('l',f'(r ++ [{d}])')
        return f'checkFast 20 (impossible w13 none) 3 w13.cap {a} {b}'
    combine.append(f'''private theorem combine{t} (l r : Word) (a b c : GuardTree.Tree)
  (s : {arm}.length < 20) (ha : {child("one")} a = true)
  (hb : {child("two")} b = true) (hc : {child("three")} c = true) :
  checkFast 20 (impossible w13 none) 3 w13.cap l r (.{'left' if t=='L' else 'right'} a b c) = true := by
  simp only [checkFast,decide_eq_true s,ha,hb,hc,Bool.and_true]''')
Path('W13BulkJoin.lean').write_text('\n'.join([*(f'import W13Chunk{i}' for i in range(m)),*common,*combine,*joins,
'''theorem bulkDepth : depth bulkC ≤ 41 := by rw [bulkC_depth]; decide
theorem w13_bulk_witness : ∃ enc, replay w13 none enc = true := by
  let enc := String.ofList (encode bulkC)
  refine ⟨enc,?_⟩
  rw [← replayFast_eq]
  unfold replayFast
  rw [show decode enc = some bulkC from decode_encoded _ bulkDepth]
  exact bulkC_ok
#print axioms w13_bulk_witness
end Berstein.FastGuard
''']))
print(m)
# Split the proofs so the verifier does not elaborate the full original
# arithmetic and all depth calculations in the same process.
joined=Path('W13BulkJoin.lean').read_text()
split_at=joined.index('theorem bulkDepth')
import re
pattern=r'(theorem (?:bulkC\d*)_depth[^\n]*\n  rw [^\n]+\n  decide \+kernel)'
phases=re.findall(pattern,joined)
assert len(phases)>20
Path('W13BulkCore.lean').write_text(re.sub(pattern,'',joined[:split_at])+
    '#print axioms bulkC_ok\nend Berstein.FastGuard\n')
Path('W13DepthOnly.lean').write_text('import W13BulkCore\nnamespace Berstein.FastGuard\n'
  'open Berstein.GuardCases Berstein.Splice20\nset_option maxRecDepth 4000\n'+'\n'.join(phases)+
  '\ntheorem bulkBound : depth bulkC ≤ 41 := by rw [bulkC_depth]\n'
  '#print axioms bulkBound\nend Berstein.FastGuard\n')
