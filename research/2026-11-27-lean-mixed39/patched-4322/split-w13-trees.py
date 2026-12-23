"""Propose small independent proof chunks for the exact frozen W13 near trees.
The parser identity and each subtree, not this generator, are checked by Lean."""
from pathlib import Path
import hashlib,json,re
d=Path(__file__).resolve().parent
out=d/'split-r46'
src=d.parent/'lean_guard_20261205'/'FiniteGuardTree.lean'
v=src.read_text().split('def w13Cases',1)[1].split('\n]',1)[0]
enc={int(k):s for k,s in re.findall(r'\(some \((-?\d+)\),\s*"([LR.]+)"\)',v)}
assert len(enc)==40
common='''namespace Berstein.GuardCases
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.FastGuard
set_option maxRecDepth 9000
set_option maxHeartbeats 0
'''
(out/'W13CheckParse.lean').write_text('''import FastGuardBase
import GuardEncoding
namespace Berstein.FastGuard
open HallRay.ContinuedFraction Berstein.GuardTree
theorem combineLeftCheck (n : Nat) (f : Word → Word → Bool) (v c : ℚ)
    (l r : Word) (a b d : Tree) (len : l.length < n)
    (ha : checkFast n f v c (l++[one]) r a = true)
    (hb : checkFast n f v c (l++[two]) r b = true)
    (hd : checkFast n f v c (l++[three]) r d = true) :
    checkFast n f v c l r (.left a b d) = true := by
  simp only [checkFast,decide_eq_true len,ha,hb,hd,Bool.and_true]
theorem combineRightCheck (n : Nat) (f : Word → Word → Bool) (v c : ℚ)
    (l r : Word) (a b d : Tree) (len : r.length < n)
    (ha : checkFast n f v c l (r++[one]) a = true)
    (hb : checkFast n f v c l (r++[two]) b = true)
    (hd : checkFast n f v c l (r++[three]) d = true) :
    checkFast n f v c l r (.right a b d) = true := by
  simp only [checkFast,decide_eq_true len,ha,hb,hd,Bool.and_true]
end Berstein.FastGuard
''')
record=[]
for f in sorted(out.glob('W13GuardKernel[0-4]Case[0-9][0-9].lean')):
 # A rerun follows split-r7-w13.py, which recreates the original proposition wrappers.
 s=f.read_text()
 m=re.search(r'theorem (w13_kernel_\w+) : replay w13 \(some \((-?\d+)\)\) \(fixtureLookup w13Cases \(some \((-?\d+)\)\)\) = true := by',s)
 assert m and m[2]==m[3],f
 if len(enc[int(m[2])])<175:continue
 theorem,k=m[1],int(m[2]); text=enc[k]
 pos=0
 def parse():
  global pos
  q=text[pos];pos+=1
  if q=='.':return (q,(),1)
  a,b,c=(parse() for _ in range(3))
  return (q,(a,b,c),1+a[2]+b[2]+c[2])
 t=parse();assert pos==len(text)
 def tree(x):
  q,children,_=x
  if q=='.':return '(.leaf)'
  return '(.left '*(q=='L')+'(.right '*(q=='R')+' '.join(map(tree,children))+')'
 def word(x):return '['+','.join(x)+']'
 hdr=f'checkFast 20 (impossible w13 (some ({k}))) 3 w13.cap'
 base=theorem.replace('w13_kernel_','w13_chunk_')
 index=0; splitnames=[]; chain=[]; leaves=[]
 def step(x,l,r):
  global index
  q,sub,size=x
  col=f'{base}_{index}';index+=1
  verdict=f'theorem {col}_pass : {hdr} {word(l)} {word(r)} {col}_tree = true := by\n'
  if size<=92:
   body=f'def {col}_tree : Tree := '+tree(x)+'\n'+verdict+'  decide +kernel\n'
   leaves.append((size,body))
  else:
   kids=[step(y,l+[a] if q=='L' else l,r+[a] if q=='R' else r) for a,y in zip(('one','two','three'),sub)]
   tag='.left' if q=='L' else '.right'
   helper='combineLeftCheck' if q=='L' else 'combineRightCheck'
   chain.append(f'def {col}_tree : Tree := {tag} '+' '.join(a+'_tree' for a in kids)+'\n'+verdict+
      f'  exact {helper} 20 (impossible w13 (some ({k}))) 3 w13.cap _ _ _ _ _ (by decide) '+ ' '.join(a+'_pass' for a in kids)+'\n')
  return col
 root=step(t,[],[])
 group=[]; sizes=0
 def flush():
  if not group:return
  n=f.stem+f'Pack{len(splitnames):02d}'
  (out/(n+'.lean')).write_text('import FastGuardBase\n'+common+''.join(group)+'end Berstein.GuardCases\n')
  splitnames.append(n)
 for size,leaf in leaves:
  if sizes+size>92:
   flush();group=[];sizes=0
  group.append(leaf);sizes+=size
 flush()
 content=('import W13CheckParse\n'+''.join('import '+n+'\n' for n in splitnames)+common+'open Berstein.Splice20\n'+''.join(chain)+
   f'theorem {theorem}_encode : encode {root}_tree = (fixtureLookup w13Cases (some ({k}))).toList := by\n  decide +kernel\n'
   +f'theorem {theorem}_decode : decode (fixtureLookup w13Cases (some ({k}))) = some {root}_tree := by\n'
   +f'  have h := decode_encoded {root}_tree (by decide +kernel)\n  rw [{theorem}_encode, String.ofList_toList] at h\n  exact h\n'
   +m[0]+'\n  rw [← replayFast_eq]\n  unfold replayFast\n  rw ['+theorem+'_decode]\n  exact '+root+'_pass\n'
   +f'#print axioms {theorem}\nend Berstein.GuardCases\n')
 f.write_text(content)
 record.append(dict(center=k,tree_sha256=hashlib.sha256(text.encode()).hexdigest(),nodes=len(text),scopes=len(splitnames),max_check_scope_nodes=92,exact_verified_parse=True))
(d/'w13-tree-chunks.json').write_text(json.dumps(record,indent=2)+'\n')
print('subdivided cases',len(record),'leaf modules',sum(x['scopes'] for x in record))
